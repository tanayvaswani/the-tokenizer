from pydantic import BaseModel


class EncodeRequest(BaseModel):
    model: str
    text: str


class EncodeResponse(BaseModel):
    model: str
    original_text: str
    tokens: list[int]


class DecodeRequest(BaseModel):
    model: str
    tokens: list[int]


class DecodeResponse(BaseModel):
    decoded_text: str
    model: str
    original_tokens: list[int]

class DecodeTokenwiseResponse(BaseModel):
    decoded_words: list[dict[int, str]]
    model: str