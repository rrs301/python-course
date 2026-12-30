from pypdf import PdfReader


def read_resume(file):
    text = ""
    for page in PdfReader(file).pages:
        text = text + page.extract_text() + "\n"
    return text.strip()