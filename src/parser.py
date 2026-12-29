from pathlib import Path
from pypdf import PdfReader
from docx import document
def extract_text(file_path:str)->str:
    path=Path(file_path)
    if path.suffix.lower()==".pdf":
        reader=PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    elif path.suffix.lower()==".docx":
        doc=document(str(path))
        return "\n".join(p.text for p in doc.paragraphs).strip()
    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")