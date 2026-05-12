try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz = None

try:
    from docx import Document
except ImportError:
    Document = None


def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""

    doc = fitz.open(pdf_path)

    for page in doc:
        text += page.get_text()

    return text



def extract_text_from_docx(docx_path: str) -> str:
    if Document is None:
        raise RuntimeError("python-docx is not installed")

    doc = Document(docx_path)

    text = "\n".join([
        para.text for para in doc.paragraphs
    ])

    return text