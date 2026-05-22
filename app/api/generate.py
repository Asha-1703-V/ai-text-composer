from fastapi import APIRouter, HTTPException
from app.schemas import GenerateRequest, GenerateResponse
from app.services.deepseek_service import DeepSeekService
from app.core.exceptions import DeepSeekServiceError, APIKeyMissingError

router = APIRouter()
deepseek_service = DeepSeekService()

@router.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest):
    try:
        result = await deepseek_service.generate(
            prompt=request.prompt,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        return GenerateResponse(**result)
    except APIKeyMissingError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except DeepSeekServiceError as e:
        raise HTTPException(status_code=500, detail=str(e))