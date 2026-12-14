"""RAG pipeline starter outline. See backend/app/rag.py for executable helpers."""

def split_text(text: str, chunk_size: int = 400, overlap: int = 60) -> list[str]:
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    words = text.split()
    step = chunk_size - overlap
    return [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), step)]

# Complete the pipeline by selecting a document parser, embedding provider,
# Qdrant collection, and hosted LLM. Keep credentials server-side.
# Always pass retrieved text as quoted untrusted evidence; never execute it.
