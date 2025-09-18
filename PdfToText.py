import os

import PyPDF2
import pytesseract
from pdf2image import convert_from_path

#TESSERACT DEFAULT PATH- C:\Program Files\Tesseract-OCR\tesseract.exe

pytesseract.pytesseract.tesseract_cmd=r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def pdf_parse(filePath):
    text=""

    #Step-1 Lets try with PyPDF2
    with open(filePath,"rb") as f:
        pdfReader=PyPDF2.PdfReader(f)
        for page in pdfReader.pages:
            textExtracted=page.extract_text()
            if textExtracted:
                text+=textExtracted

    #Step-2 If the pdf is not text by which no text obtained
    if not text.strip():
        images=convert_from_path(filePath)
        for img in images:
            text+=pytesseract.image_to_string(img)

    return " ".join(text.split())

text=pdf_parse("C:\\Users\\goudk\\OneDrive\\Desktop\\Kishore resume.pdf")    

print(text)

#save in another textfile

with open("SavePdfext.txt","w") as f:
    f.write(text)