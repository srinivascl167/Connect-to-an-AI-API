from pathlib import Path
import json
import os

from fastapi import APIRouter, HTTPException
from groq import Groq

from .schema import TriageRequest, TriageResponse


router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

PROMPT_PATH = (
    Path(__file__).resolve().parent.parent
    / "prompts"
    / "triage_v1.txt"
)


@router.post("/triage", response_model=TriageResponse)
def triage(request: TriageRequest):
    prompt_template = PROMPT_PATH.read_text(encoding="utf-8")
    prompt = prompt_template + "\n" + request.text

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a support ticket triage assistant. "
                        "Return only valid JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )

        content = response.choices[0].message.content

        result = json.loads(content)

        return TriageResponse(**result)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI triage failed: {str(e)}"
        )