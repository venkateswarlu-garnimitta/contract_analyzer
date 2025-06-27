import re
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter

def optimized_text_chunking(text: str, chunk_size: int = 4000, chunk_overlap: int = 400) -> List[str]:
    """
    Optimized chunking with larger, more meaningful chunks to reduce API calls.
    Uses strategic overlap to maintain context while minimizing chunk count.
    """
    # Clean the text first: replace multiple whitespaces with single space and strip
    text = re.sub(r'\s+', ' ', text).strip()

    # If the text is already smaller than or equal to the chunk size, no need to chunk
    if len(text) <= chunk_size:
        return [text]

    # Initialize RecursiveCharacterTextSplitter with specified chunk size, overlap,
    # and a list of separators to maintain sentence/paragraph integrity
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,  # Use standard Python len() for length calculation
        separators=["\n\n", "\n", ". ", "? ", "! ", "; ", ", ", " ", ""] # Prioritize splitting by logical breaks
    )

    # Split the text into chunks
    chunks = text_splitter.split_text(text)

    # Filter out very small chunks that might not be meaningful for analysis
    # This helps to avoid sending trivial chunks to the AI agent
    meaningful_chunks = [chunk for chunk in chunks if len(chunk.strip()) > 200]

    return meaningful_chunks