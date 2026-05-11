import fitz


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