from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from typing import List

app = FastAPI()


class MessagesRequest(BaseModel):
    messages: List[str]
    count: int

    @field_validator('count')
    @classmethod
    def validate_count(cls, v, info):
        messages = info.data.get('messages', [])
        if v != len(messages):
            raise ValueError(f"count must equal the length of messages list. Expected {len(messages)}, got {v}")
        return v


class MessagesResponse(BaseModel):
    output_message: str


@app.post("/concatenate", response_model=MessagesResponse)
async def concatenate_messages(request: MessagesRequest):
    """
    Concatenates a list of messages into a single output message.

    Args:
        request: JSON body containing:
            - messages: List of strings to concatenate
            - count: Number that must equal the length of messages list

    Returns:
        JSON with concatenated message in output_message field
    """
    output = "".join(request.messages)
    return MessagesResponse(output_message=output)


@app.get("/")
async def root():
    return {"message": "FastAPI Testing API - use POST /concatenate endpoint"}
