import os

ALLOWED_EXTENSIONS = [
    ".pdf",
    ".docx",
    ".txt"
]

MAX_FILE_SIZE_MB = 10


def validate_uploaded_file(file):

    ext = os.path.splitext(
        file.name
    )[1].lower()

    if ext not in ALLOWED_EXTENSIONS:

        return (
            False,
            "Unsupported file type"
        )

    size_mb = (
        len(file.getvalue())
        / (1024 * 1024)
    )

    if size_mb > MAX_FILE_SIZE_MB:

        return (
            False,
            "File size exceeds limit"
        )

    return (
        True,
        "Valid"
    )