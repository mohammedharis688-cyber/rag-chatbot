import os
import fitz
from docx import Document


# PDF EXTRACTION

def extract_pdf_pages_v2(pdf_path):

    pdf = fitz.open(pdf_path)

    filename = os.path.basename(pdf_path)

    pages = []

    for page_num, page in enumerate(pdf, start=1):

        pages.append(
            {
                "source": filename,
                "page": page_num,
                "content": page.get_text()
            }
        )

    pdf.close()

    return pages


# DOCX EXTRACTION

def extract_docx_pages_v2(docx_path):

    filename = os.path.basename(docx_path)

    doc = Document(docx_path)

    text = "\n".join(
        para.text
        for para in doc.paragraphs
    )

    return [
        {
            "source": filename,
            "page": 1,
            "content": text
        }
    ]

# DOCUMENT LOADER

def load_document(file_path):

    extension = os.path.splitext(
        file_path
    )[1].lower()

    if extension == ".pdf":

        return extract_pdf_pages_v2(
            file_path
        )

    elif extension == ".docx":

        return extract_docx_pages_v2(
            file_path
        )

    else:

        raise ValueError(
            f"Unsupported file type: {extension}"
        )