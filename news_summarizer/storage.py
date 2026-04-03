from pathlib import Path

def save_uploaded_pdf(file, folder):
    path = folder / file.name
    with open(path, "wb") as f:
        f.write(file.getbuffer())
    return path

def list_uploaded_pdfs(folder):
    return list(folder.glob("*.pdf"))

def delete_pdf(path):
    try:
        path.unlink()
        return True
    except:
        return False