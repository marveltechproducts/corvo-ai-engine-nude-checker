"""HTTP wrapper around NudeNet for the Corvo AI Business Model engine.

This service is AGPL-3.0, like NudeNet. Anyone who can reach it over a network
may ask for its source: it is this repository. The Corvo engine only calls it over
HTTP and does not import any of this code.
"""

import hmac
import os

import cv2
import numpy as np
from fastapi import FastAPI, Header, HTTPException, Request

from nudenet import NudeDetector

MAX_BYTES = 10 * 1024 * 1024
KEY = os.environ.get("NUDE_CHECKER_KEY", "")

app = FastAPI(title="Corvo nude checker", docs_url=None, redoc_url=None)
detector = NudeDetector()


def _authorised(given: str | None) -> bool:
    return bool(KEY) and bool(given) and hmac.compare_digest(given, KEY)


@app.get("/health")
def health():
    return {"status": "ok", "source": os.environ.get("NUDE_CHECKER_SOURCE_URL")}


@app.post("/detect")
async def detect(request: Request, x_nude_checker_key: str | None = Header(None)):
    if not _authorised(x_nude_checker_key):
        raise HTTPException(status_code=401, detail="Unauthorised.")
    data = await request.body()
    if not data or len(data) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="Image missing or too large.")
    image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=422, detail="Not a readable image.")
    found = detector.detect(image)
    return {
        "detections": [
            {"class": d["class"], "score": float(d["score"]), "box": d["box"]}
            for d in found
        ]
    }
