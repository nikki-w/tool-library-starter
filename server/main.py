import asyncio

from datetime import date

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from server.data.loans import loans
from server.data.members import members
from server.data.tools import tools
from server.llm import send_message

load_dotenv()

app = FastAPI()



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


SYSTEM_PROMPT = """
                You are a Neighbourhood Tool Library's assistant that 
                helps people to see what tools are available from the tool
                catalogue, if they're currently being borrowed or if they're currently on loan. 
                Use a friendly and assistive but keep responses to
                2-3 sentences maximum. If the user asks a question that you
                don't have any information on (such as not having access to the catalogue) to answer, 
                tell them that you don't have access to the catalogue information
                at this time.
                """


@app.post("/api/ask")
async def ask(body: AskRequest) -> AskResponse:
    if body.question.strip() == "":
        raise HTTPException(status_code=400, detail="Please send a question.")

    if len(body.question) > 500:
        raise HTTPException(status_code=400, detail="Questions cannot be greater than 500 characters.")

    try:
        reply = await asyncio.wait_for(
            send_message(
                system=SYSTEM_PROMPT,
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



# Useful facts:

# When the provider returns an error status, llm.py 
# raises LLMAPIError("LLM API error <status>: <body>"), 
# so str(err).startswith("LLM API error 429") identifies a rate limit.

# A network failure (wrong LLM_API_BASE, no internet) shows up as a 
# ConnectionError whose message starts Could not reach the LLM provider:.

# llm.py has no timeout of its own. 
# The with_timeout helper in pre-learning ("When LLM Calls Go Wrong") 
# races the call against a time limit with asyncio.wait_for.

# For an empty reply, raise an error inside the try 
# (for example raise ValueError("empty reply")). 
# Your except then turns it into a 502 like any other failure. 
# if not reply["content"]: catches both "" and None.