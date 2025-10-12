import tiktoken

from fastapi import APIRouter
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


engine_router = APIRouter()


@engine_router.post("/engine/encode")
async def encode_text(
    request: EncodeRequest
) -> EncodeResponse:
    """
    curl -X POST "http://localhost:8000/engine/encode" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gpt-5",
        "text": "Hello, my name is Tanay Vaswani!"
    }' | jq .
    """
    encoding_engine = tiktoken.encoding_for_model(request.model)
    tokens = encoding_engine.encode(text=request.text)

    return EncodeResponse(
        model=request.model,
        original_text=request.text,
        tokens=tokens
    )


@engine_router.post("/engine/decode")
async def decode_tokens(
    request: DecodeRequest
) -> DecodeResponse:
    """
    curl -X POST "http://localhost:8000/engine/decode" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gpt-5",
        "tokens": [13225, 11, 922, 1308, 382, 30431, 356, 52444, 100777, 0]
    }' | jq .
    """
    encoding_engine = tiktoken.encoding_for_model(request.model)
    text = encoding_engine.decode(tokens=request.tokens)

    return DecodeResponse(
        decoded_text=text,
        model=request.model,
        original_tokens=request.tokens
    )

@engine_router.post("/engine/decode/tokenwise")
async def decode_tokenwise(
    request: DecodeRequest
) -> DecodeTokenwiseResponse:
    """
    curl -X POST "http://localhost:8000/engine/decode/tokenwise" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "gpt-5",
        "tokens": [13225, 11, 922, 1308, 382, 30431, 356, 52444, 100777, 0]
    }' | jq .
    """
    encoding_engine = tiktoken.encoding_for_model(request.model)
    word_list = []
    for token in request.tokens:
        word = encoding_engine.decode(tokens=[token])
        word_list.append({
            token: word
        })

    return DecodeTokenwiseResponse(
        decoded_words=word_list,
        model=request.model,
    )
