from pydantic import BaseModel, Field
from typing import Optional

class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=2000)
    temperature: Optional[float] = Field(0.7, ge=0.0, le=2.0)
    max_tokens: Optional[int] = Field(500, ge=1, le=4000)

class GenerateResponse(BaseModel):
    generated_text: str
    model_used: str
    tokens_used: Optional[int] = None