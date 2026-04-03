import PyPDF2

def extract_text_from_pdf(path, start, end):
    reader = PyPDF2.PdfReader(path)
    text = ""
    for i in range(start-1, end):
        if reader.pages[i].extract_text():
            text += reader.pages[i].extract_text()
    return text

def get_pdf_page_count(path):
    reader = PyPDF2.PdfReader(path)
    return len(reader.pages)