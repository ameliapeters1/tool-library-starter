# server/classify_request.py
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError

from llm import send_message

import json

from llm_errors import MalformedReplyError


# The allowed values. strict=True means nothing gets converted on the way
# in: a value must already be exactly one of these strings.
class Classification(BaseModel):
    model_config = ConfigDict(strict=True)

    category: Literal["borrow_request", "return_notice", "damage_report", "membership_question", "other"]
    urgency: Literal["low", "medium", "high"]
    next_action: Literal["approve_loan", "schedule_pickup", "escalate_to_staff", "send_info_packet", "no_action_needed"]


SCHEMA_PROMPT = """
You are the Neighbourhood Tool Library's assistant. 
You need to classify incoming member messages. 
Return ONLY valid JSON in exactly the following format : 
{"category":"borrow_request"| "return_notice"| "damage_report"| "membership_question"| "other",
"urgency":"low"|"medium"|"high",
"next_action":"approve_loan"|"schedule_pickup"|"escalate_to_staff"|"send_info_packet"|"no_action_needed"}.
All three fields are required and no extra fields.
No markdown code fences, no commentary

"""

SETTINGS = {"temperature": 0, "top_p": 0.1}

def parse_and_check(text):
    parsed = json.loads(text) #could fail here if not turnable into object

    item = Classification.model_validate(parsed).model_dump()

    return item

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
    except ValidationError as err:
        raise MalformedReplyError()



    
    



