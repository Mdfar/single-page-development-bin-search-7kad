from fastapi import FastAPI, HTTPException, Depends from fastapi.middleware.cors import CORSMiddleware from pydantic import BaseModel import requests from bs4 import BeautifulSoup from typing import List, Optional

app = FastAPI()

app.add_middleware( CORSMiddleware, allow_origins=[""], allow_methods=[""], allow_headers=["*"], )

Mock Database for Reviews

reviews_db = {}

class Review(BaseModel): bin_code: str stars: int comment: str

@app.get("/api/bin/{bin_code}") def get_bin_info(bin_code: str): if len(bin_code) < 6: raise HTTPException(status_code=400, detail="Invalid BIN length")

# Scraper Logic (Simplified Example)
url = f"[https://www.bincodes.com/bin-checker/](https://www.bincodes.com/bin-checker/)"
headers = {"User-Agent": "Mozilla/5.0"}

# Note: Real implementation would use POST data or specialized search URLs
# This is a conceptual structure for the integration
try:
    data = {
        "bin": bin_code,
        "bank": "Example Bank",
        "card": "VISA",
        "type": "DEBIT",
        "level": "PREPAID",
        "country": "United States",
        "reviews": reviews_db.get(bin_code, [])
    }
    return data
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/review") def add_review(review: Review): if review.bin_code not in reviews_db: reviews_db[review.bin_code] = [] reviews_db[review.bin_code].append({"stars": review.stars, "comment": review.comment}) return {"status": "success"}

if name == "main": import uvicorn uvicorn.run(app, host="0.0.0.0", port=8000)