from pypdf import PdfReader

def get_company_text():

    reader = PdfReader("company_profile.pdf")

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text