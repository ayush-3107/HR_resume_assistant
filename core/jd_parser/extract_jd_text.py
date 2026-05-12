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
    """
    Extracts raw text from PDF JD.
    """

    text = ""

    try:
        doc = fitz.open(pdf_path)

        for page in doc:
            text += page.get_text()

        doc.close()

    except Exception as e:
        raise Exception(f"PDF extraction failed: {str(e)}")

    return text


def extract_text_from_docx(docx_path: str) -> str:
    if Document is None:
        raise RuntimeError("python-docx is not installed")

    try:
        doc = Document(docx_path)

        return "\n".join(
            para.text for para in doc.paragraphs
        )

    except Exception as e:
        raise Exception(f"DOCX extraction failed: {str(e)}")