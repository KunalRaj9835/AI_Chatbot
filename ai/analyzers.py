import os
import PyPDF2
import docx
from ai.llm import call_llm


def extract_text_from_pdf(path):
    text = ""
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
    return text


def extract_text_from_docx(path):
    document = docx.Document(path)
    return "\n".join(p.text for p in document.paragraphs)


def extract_text_from_txt(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def analyze_document(path, query="Summarize this document"):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        content = extract_text_from_pdf(path)
    elif ext == ".docx":
        content = extract_text_from_docx(path)
    elif ext == ".txt":
        content = extract_text_from_txt(path)
    else:
        return "Unsupported document format."

    prompt = f"""
You are an AI assistant.

DOCUMENT CONTENT:
{content[:6000]}

USER QUERY:
{query}
"""

    return call_llm([
        {"role": "user", "content": prompt}
    ])


def analyze_image(path, query="Describe this image"):
    filename = os.path.basename(path)

    return (
        f"📷 Image uploaded successfully: **{filename}**\n\n"
        "⚠️ **Image understanding is currently unavailable.**\n\n"
        "The AI model powering this application does not support visual inputs "
        "(image analysis). Because of this, the system cannot see or interpret "
        "image content.\n\n"
        "### What you *can* do right now:\n"
        "• Upload **PDF, DOCX, or TXT** files for full analysis\n"
        "• Ask questions based on document content\n\n"
        "### Planned enhancement:\n"
        "Image analysis will be enabled using a vision-capable model in a future update."
    )

