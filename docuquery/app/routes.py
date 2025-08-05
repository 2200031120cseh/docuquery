from fastapi import UploadFile, File
from fastapi.responses import JSONResponse
from fastapi import APIRouter
from app.services.ask_pdf import answer_question_from_pdf
from app.services.pdf_summary import summarize_pdf_text
from app.services.text_ner import extract_named_entities
from app.services.semantic_index import index_pdf_content

router = APIRouter()



@router.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    contents = await file.read()
    extracted_text = extract_text_from_pdf(contents)
    return {"filename": file.filename, "extracted_text": extracted_text}


@router.post("/summarize/")
async def summarize_text_route(file: UploadFile = File(...)):
    contents = await file.read()
    summary = summarize_pdf_text(contents.decode("utf-8"))
    return {"summary": summary}


@router.post("/ner/")
async def extract_ner_route(file: UploadFile = File(...)):
    contents = await file.read()
    result = extract_named_entities(contents.decode("utf-8"))
    return result


@router.post("/ask/")
async def ask_question_route(file: UploadFile = File(...), question: str = ""):
    contents = await file.read()
    answer = answer_question_from_pdf(contents.decode("utf-8"), question)
    return {"question": question, "answer": answer}


@router.post("/index/")
async def index_text_route(file: UploadFile = File(...)):
    contents = await file.read()
    result = index_pdf_content(contents.decode("utf-8"))
    return result

