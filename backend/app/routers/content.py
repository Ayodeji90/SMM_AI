from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth, ai_agent

router = APIRouter(
    prefix="/content",
    tags=["content"]
)

@router.post("/generate", response_model=schemas.ContentGenerationResponse)
async def generate_content(
    request: schemas.ContentGenerationRequest,
    current_user: models.User = Depends(auth.get_current_user)
):
    try:
        content = ai_agent.agent.generate_post(
            topic=request.topic,
            platform=request.platform,
            tone=request.tone
        )
        return schemas.ContentGenerationResponse(
            content=content,
            platform=request.platform,
            topic=request.topic
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
