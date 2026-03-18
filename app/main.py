from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse

from .database import SessionLocal, engine, Base
from . import models, utils

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "URL Shortener is running 🚀"}
# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create short URL
@app.post("/shorten")
def create_short_url(long_url: str, db: Session = Depends(get_db)):

    # Save long URL first
    new_url = models.URL(long_url=long_url)
    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    # Generate short code from ID
    short_code = utils.encode_base62(new_url.id)
    new_url.short_code = short_code
    db.commit()

    return {"short_url": f"{short_code}"}


# Redirect to original URL
@app.get("/{short_code}")
def redirect_to_original(short_code: str, db: Session = Depends(get_db)):

    url = db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()

    if not url:
        raise HTTPException(status_code=404, detail="URL not found")

    # Increase click count
    url.click_count += 1
    db.commit()

    return RedirectResponse(url=url.long_url)