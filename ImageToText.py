import os

import PyPDF2  # for direct text from pdf
import pytesseract  # for text from image
from pdf2image import convert_from_path  # for pdf to image

#TESSERACT DEFAULT PATH- C:\Program Files\Tesseract-OCR\tesseract.exe

pytesseract.pytesseract.tesseract_cmd=r"C:\Program Files\Tesseract-OCR\tesseract.exe"

print(pytesseract.image_to_string("C:\\Users\\goudk\\OneDrive\\Pictures\\ps.png"))
