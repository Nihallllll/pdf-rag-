from fastapi import FastAPI ,File, UploadFile
import shutil
from pdf_reader import read_pdf
app = FastAPI()

# @app.get("/")
# async def read_pdf():
#     return "Hule hullari hule hule hule"


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    with open(f"uploaded_{file.filename}","wb")as buffer:
        shutil.copyfileobj(file.file , buffer)
    text = read_pdf(f"uploaded_{file.filename}")
    return {"status :" "success" , "filename :" , file.filename ,"extracted text :/n" ,text}