import fitz  # PyMuPDF

def extract_text(file):

    text = ""

    try:
        pdf_bytes = file.read()
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")

        for page in doc:
            text += page.get_text()

    except Exception as e:
        print("PDF extraction failed:", e)

    return text