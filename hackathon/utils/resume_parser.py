import PyPDF2
import docx

def extract_text(uploaded_file):
    """Extracts text from PDF or DOCX file."""
    try:
        if uploaded_file.name.endswith('.pdf'):
            return _read_pdf(uploaded_file)
        elif uploaded_file.name.endswith('.docx'):
            return _read_docx(uploaded_file)
        else:
            return "Unsupported file format."
    except Exception as e:
        return f"Error extracting text: {str(e)}"

def _read_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    return text

def _read_docx(file):
    doc = docx.Document(file)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text
