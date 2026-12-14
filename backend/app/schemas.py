from pydantic import BaseModel, Field
from typing import List, Optional, Literal

class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)
    session_id: str = Field(min_length=16, max_length=80)
    top_k: int = Field(default=4, ge=1, le=10)
    document_ids: Optional[List[str]] = None
    response_style: Literal['simple','detailed'] = 'simple'

class ChunkRequest(BaseModel):
    text: str = Field(min_length=1, max_length=100_000)
    chunk_size: int = Field(default=400, ge=50, le=2000)
    overlap: int = Field(default=60, ge=0, le=1000)

class ChunkResponse(BaseModel):
    chunks: list[str]

class EmbeddingCompareRequest(BaseModel):
    sentence_a: str = Field(min_length=2, max_length=2000)
    sentence_b: str = Field(min_length=2, max_length=2000)
    session_id: str = Field(min_length=16, max_length=80)

class StudyToolRequest(BaseModel):
    document_id: str = Field(min_length=16, max_length=80)
    session_id: str = Field(min_length=16, max_length=80)
    tool: Literal['summary','flashcards','quiz','study-guide']
