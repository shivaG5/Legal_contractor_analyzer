import os

from docx import Document
import PyPDF2

def extract_txt(filepath):
    ext=os.path.splitext(filepath)[1].lower()
    
    try:
        if ext ==".docx":
                doc=Document(filepath)
                return "\n".join([para.text for para in doc.paragraphs])
            
            
        elif ext==".pdf":
            text=""
            with open(filepath,"rb") as file:
                reader=PyPDF2.pdfReader(file)
                for page in reader.pages:
                    text="\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
                return text
            
        else:
            raise ValueError("Unsupported file Type")
    
    
    except Exception as e:
        print(f"❌ Failed to extract text from{filepath}:{e}")
        return ""    