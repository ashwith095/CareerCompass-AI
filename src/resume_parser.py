
from pypdf import PdfReader


def extract_text_from_pdf(pdf_file):
    """
    Extract readable text from an uploaded PDF resume.
    """

    try:
        pdf_file.seek(0)

        reader = PdfReader(pdf_file)

        if reader.is_encrypted:
            raise ValueError(
                "This PDF is password protected."
            )

        extracted_text = []

        for page in reader.pages:
            page_text = page.extract_text() or ""
            extracted_text.append(page_text)

        full_text = "\n".join(extracted_text).strip()

        if not full_text:
            raise ValueError(
                "No readable text found. "
                "The PDF may contain scanned images."
            )

        return full_text

    except Exception as error:
        raise ValueError(
            f"Unable to read this PDF: {error}"
        ) from error
