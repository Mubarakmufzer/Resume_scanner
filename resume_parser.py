import io
import PyPDF2
from docx import Document


def extract_text(file_storage):
    """Extract text from an uploaded PDF or DOCX file."""
    filename = file_storage.filename.lower()
    file_bytes = file_storage.read()

    if filename.endswith(".pdf"):
        return _parse_pdf(io.BytesIO(file_bytes))
    elif filename.endswith(".docx"):
        return _parse_docx(io.BytesIO(file_bytes))
    elif filename.endswith(".txt"):
        return file_bytes.decode("utf-8", errors="ignore")
    else:
        return ""


def _parse_pdf(byte_stream):
    """Parse text from a PDF byte stream."""
    text = []
    try:
        reader = PyPDF2.PdfReader(byte_stream)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
    except Exception:
        pass
    return "\n".join(text)


def _parse_docx(byte_stream):
    """Parse text from a DOCX byte stream."""
    text = []
    try:
        doc = Document(byte_stream)
        for para in doc.paragraphs:
            if para.text.strip():
                text.append(para.text)
    except Exception:
        pass
    return "\n".join(text)
