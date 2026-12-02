import asyncio
import time

from datetime import date

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from contextlib import asynccontextmanager

from server.data.loans import loans
from server.data.members import members
from server.data.tools import tools
from server.llm import send_message
from server.retrieval import build_store, store
from server.retrieval import retrieve


load_dotenv()

@asynccontextmanager
async def lifespan(app):
    started = time.perf_counter()
    build_store()
    print(f"Embedded {len(store)} tools in {round((time.perf_counter() - started) * 1000)} ms")
    yield


app = FastAPI(lifespan=lifespan)



class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str


class Tool(BaseModel):
    id: int
    name: str
    category: str
    description: str
    loan_period_days: int
    available: bool


class ToolsResponse(BaseModel):
    tools: list[Tool]


class ToolResponse(BaseModel):
    tool: Tool


class Member(BaseModel):
    id: int
    name: str
    email: str
    joined_date: str


class MembersResponse(BaseModel):
    members: list[Member]


class MemberResponse(BaseModel):
    member: Member


class Loan(BaseModel):
    id: int
    tool_id: int
    member_id: int
    borrowed_date: str
    due_date: str
    returned_date: str | None


class LoansResponse(BaseModel):
    loans: list[Loan]


# FastAPI responds 422 to an invalid request (e.g. a non-integer id) by
# default; this API uses 400 Bad Request instead.
@app.exception_handler(RequestValidationError)
def handle_validation_error(request, exc):
    return JSONResponse(status_code=400, content={"detail": "Bad request"})


@app.get("/api/tools")
def get_tools() -> ToolsResponse:
    return {"tools": tools}


@app.get("/api/tools/{id}")
def get_tool_by_id(id: int) -> ToolResponse:
    tool = next((t for t in tools if t["id"] == id), None)
    if tool is None:
        raise HTTPException(status_code=404, detail="Tool not found")
    return {"tool": tool}


@app.get("/api/members")
def get_members() -> MembersResponse:
    return {"members": members}


@app.get("/api/members/{id}")
def get_member_by_id(id: int) -> MemberResponse:
    member = next((m for m in members if m["id"] == id), None)
    if member is None:
        raise HTTPException(status_code=404, detail="Member not found")
    return {"member": member}


@app.get("/api/loans")
def get_loans() -> LoansResponse:
    return {"loans": loans}


@app.get("/api/loans/overdue")
def get_overdue_loans() -> LoansResponse:
    today = date.today().isoformat()
    overdue = [loan for loan in loans if loan["returned_date"] is None and loan["due_date"] < today]
    return {"loans": overdue}


def format_records(matches):
    lines = []

    for match in matches:
        tool = match["tool"]

        if tool["available"] == True:
            availability = "Available"
        else:
            availability = "Unavailable"

        lines.append(
            f"""
            - Tool #{tool["id"]}: {tool["name"]}. 
            {tool["description"]}. 
            Tool is in the {tool["category"]} category. 
            {availability} to borrow. 
            Can be loaned for {tool["loan_period_days"]} days."""
        )
    return "\n".join(lines)


def build_system_prompt(matches):
    return f"""
            You are a Neighbourhood Tool Library's assistant that 
            helps people to see what tools are available from the tool
            catalogue, if they're currently being borrowed or if they're currently on loan.
            Answer ONLY using the Tool Catalogue listed below. 
            Use a friendly and assistive but keep responses to
            2-3 sentences maximum. If the user asks a question that you
            don't have the data to answer DON'T make up a tool to fit their
            question and instead tell them that you are unable to help them
            with their query and they should instead contact the phone number
            for the Neighbourhood Tool Library or visit the front desk.

            Tool Catalogue:
            {format_records(matches)}
            """

RELEVANCE_THRESHOLD = 0.15 # Chosen as this seems to produce reasonable answers to paraphrased questions without getting too loose

NO_MATCH_FOUND = "Sorry, I'm unable to help with that query."


@app.post("/api/ask")
async def ask(body: AskRequest) -> AskResponse:
    if body.question.strip() == "":
        raise HTTPException(status_code=400, detail="Please send a question.")

    if len(body.question) > 500:
        raise HTTPException(status_code=400, detail="Questions cannot be greater than 500 characters.")

    try:
        matches = retrieve(body.question, 3)

        print(f"Question: {body.question}")
        for match in matches:
            print(f" - {match["tool"]["name"]}: {match["score"]:.4f}")
        if matches[0]["score"] < RELEVANCE_THRESHOLD:
            return {"answer": NO_MATCH_FOUND}

        reply = await asyncio.wait_for(
            send_message(
                system=build_system_prompt(matches),
                messages=[{"role": "user", "content": body.question}],

                # Low temperature keeps answers focused and 
                # honest while still sounding friendly
                temperature=0.3,
                top_p=0.9
            ),
            timeout=20,
        )
        if not reply["content"]:
            raise ValueError("No reply available at this time!")

        return {"answer": reply["content"]}

    except asyncio.TimeoutError as err:
        print("LLM timeout error:", err)
        raise HTTPException(
            status_code=504,
            detail="The assistant took too long to respond. Please try again.",
        )

    except Exception as err:
        print("LLM error:", err)
        if str(err).startswith("LLM API error 429"):
            raise HTTPException(
                status_code=503,
                detail="The assistant is busy right now. Please wait and try again shortly.",
            )
        raise HTTPException(
            status_code=502,
            detail="Sorry, I couldn't get an answer right now. Please try again.",
        )