from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')
    app_env: str = 'development'
    api_key: str = ''
    openai_api_key: str = ''
    openai_base_url: Optional[str] = None
    groq_api_key: str = ''
    groq_model: str = 'openai/gpt-oss-120b'
    supabase_url: str = ''
    supabase_secret_key: str = ''
    supabase_storage_bucket: str = ''
    classroom_upload_token: str = ''
    storage_required: bool = True
    vector_backend: str = 'supabase_storage'
    embedding_provider: str = 'openai'
    local_embedding_model: str = 'BAAI/bge-small-en-v1.5'
    chat_model: str = 'gpt-4o-mini'
    embedding_model: str = 'text-embedding-3-small'
    embedding_dimensions: int = 384
    qdrant_url: str = 'http://localhost:6333'
    qdrant_api_key: str = ''
    allowed_origins: str = 'http://localhost:3000'
    max_upload_mb: int = 20
    session_ttl_hours: int = 87600
    rate_limit_per_minute: int = 20
    max_pdf_pages: int = 500
    request_timeout_seconds: int = 30
    retrieval_score_threshold: float = 0.2
    max_study_tool_chunks: int = 120

settings = Settings()
