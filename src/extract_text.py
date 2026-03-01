import fitz
import os

def extract_papers(folder_path):
    papers = {}
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            doc = fitz.open(os.path.join(folder_path, file))
            text = ""
            for page in doc:
                text += page.get_text()
            papers[file] = text
    return papers
