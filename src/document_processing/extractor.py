import fitz  # PyMuPDF
from docx import Document

def extract_text_from_file(file_path: str, file_type: str) -> str:
    """Extract text from PDF or DOCX file with enhanced error handling."""
    try:
        if file_type == "pdf":
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                # Get text from each page and add newlines for separation
                page_text = page.get_text()
                if page_text.strip():  # Only add non-empty pages
                    text += page_text + "\n\n"
            doc.close()
            return text.strip()  # Remove leading/trailing whitespace
        elif file_type == "docx":
            doc = Document(file_path)
            text = ""
            for para in doc.paragraphs:
                # Get text from each paragraph and add newlines
                if para.text.strip():  # Only add non-empty paragraphs
                    text += para.text + "\n"
            return text.strip()  # Remove leading/trailing whitespace
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
    except Exception as e:
        # Re-raise with a more informative error message
        raise Exception(f"Failed to extract text from {file_type}: {str(e)}")