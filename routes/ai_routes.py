from fastapi import APIRouter

from schemas.ai_schema import (
    ChatRequest,
    SummaryRequest,
    TranslationRequest,
    RewriteRequest,
)

from services.llm_services import generate
from utils.prompt_loader import load_prompt

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):
    system = load_prompt("system")

    return {
        "response": generate(
            system,
            request.message,
        )
    }


@router.post("/summarize")
def summarize(request: SummaryRequest):
    system = load_prompt("system")

    prompt = load_prompt(
        "summarize",
        text=request.text,
    )

    return {
        "summary": generate(
            system,
            prompt,
        )
    }


@router.post("/translate")
def translate(request: TranslationRequest):
    system = load_prompt("system")

    prompt = load_prompt(
        "translate",
        text=request.text,
        language=request.language,
    )

    return {
        "translation": generate(
            system,
            prompt,
        )
    }


@router.post("/rewrite")
def rewrite(request: RewriteRequest):
    system = load_prompt("system")

    prompt = load_prompt(
        "rewrite",
        text=request.text,
    )

    return {
        "rewrite": generate(
            system,
            prompt,
        )
    }


@router.get("/models")
def models():
    return {
        "models": [
            "gpt-5",
            "gpt-4.1",
            "gpt-4o-mini",
        ]
    }