from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str

class SummaryRequest(BaseModel):
    text: str

class TranslationRequest(BaseModel):
    text: str
    language: str

class RewriteRequest(BaseModel):
    text: str