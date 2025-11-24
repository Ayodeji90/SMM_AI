from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from .. import models, schemas, database, auth

router = APIRouter(
    prefix="/social",
    tags=["social"]
)

@router.get("/connect/{provider}")
def connect_social(provider: str, current_user: models.User = Depends(auth.get_current_user)):
    if provider not in ["x", "linkedin"]:
        raise HTTPException(status_code=400, detail="Invalid provider")
    # In a real app, this would redirect to the provider's OAuth page
    return {"message": f"Redirecting to {provider} auth page...", "url": f"https://{provider}.com/oauth/authorize?client_id=..."}

@router.get("/callback/{provider}")
def social_callback(provider: str, code: str, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    # In a real app, exchange code for token
    fake_access_token = f"access_token_for_{provider}_{code}"
    
    social_account = models.SocialAccount(
        provider=provider,
        access_token=fake_access_token,
        user_id=current_user.id
    )
    db.add(social_account)
    db.commit()
    return {"message": f"Successfully connected {provider}"}
