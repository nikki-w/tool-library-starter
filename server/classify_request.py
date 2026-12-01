# server/classify_request.py
import json

from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError

from server.llm_errors import MalformedReplyError

from server.llm import send_message


# The allowed values. strict=True means nothing gets converted on the way
# in: a value must already be exactly one of these strings.
class Classification(BaseModel):
    model_config = ConfigDict(strict=True)

    category: Literal["borrow_request", "return_notice", "damage_report", "membership_question", "other"]
    urgency: Literal["low", "medium", "high"]
    next_action: Literal["approve_loan", "schedule_pickup", "escalate_to_staff", "send_info_packet", "no_action_needed"]



SCHEMA_PROMPT = """
                You sort incoming member messages for the Neighbourhood Tool Library.
                Read the member's message and respond with ONLY valid JSON. 
                No markdown code fences. No commentary or explanation before or after the JSON.
                Use exactly this shape:

                {
                "category": "borrow_request | return_notice | damage_report | membership_question | other",
                "urgency": "low | medium | high",
                "next_action": "approve_loan | schedule_pickup | escalate_to_staff | send_info_packet | no_action_needed"
                }
                """



SETTINGS = {"temperature": 0, "top_p": 0.1}



def parse_and_check(text):
    parsed = json.loads(text) #could fail here if not turnable into object
    return Classification.model_validate(parsed).model_dump()



async def classify_request(message):
    messages = [{"role": "user", "content": message}]

    attempt = await send_message(
        system=SCHEMA_PROMPT, 
        messages=messages, 
        **SETTINGS
    )
    try:
        return parse_and_check(attempt["content"])
    except ValueError as err:
        print(f"  bad reply ({err}), retrying once")
        second_attempt = await send_message(
            system=SCHEMA_PROMPT,
            messages=[
                *messages,
                {"role": "assistant", "content": attempt["content"]},
                {"role": "user", "content": "That was not valid JSON in the required shape. Reply again with ONLY the JSON object."},
            ],
            **SETTINGS,
        )
        try:
            return parse_and_check(second_attempt["content"])
        except (json.JSONDecodeError, ValidationError) as err:
            raise MalformedReplyError(err)