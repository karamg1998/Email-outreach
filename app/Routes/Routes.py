from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session
from app.DB.session import get_db
from app.Controller.Controller import health, email_adder_email_leads_bulk, email_adder_secondary_leads_bulk, email_adder_email_leads, email_adder_secondary_leads,job_post_analyzer,instant_mail_sender
from fastapi.responses import FileResponse
import os


router = APIRouter()

@router.get("/", tags=["UI"])
def serve_html():
    file_path = os.path.join(
        os.path.dirname(__file__),  # current file location
        "..",
        "HTML",
        "index.html"
    )
    return FileResponse(file_path)

@router.get("/health")
async def health_Route():
    return await health()

@router.post("/insert/email_leads")
async def email_route(request: Request,db: Session = Depends(get_db)):
    return await email_adder_email_leads_bulk(db,request)

@router.post("/insert/secondary_leads")
async def email_route(request: Request,db: Session = Depends(get_db)):
    return await email_adder_secondary_leads_bulk(db,request)

@router.post("/insert/single/email_leads")
async def email_route(request: Request,db: Session = Depends(get_db)):
    return await email_adder_email_leads(db,request)

@router.post("/insert/single/email_leads")
async def email_route(request: Request,db: Session = Depends(get_db)):
    return await email_adder_secondary_leads(db,request)

@router.post("/insert/job_post")
async def job_post(request: Request, db: Session = Depends(get_db)):
    return await job_post_analyzer(db,request)

@router.post("/instant/mail_sender")
async def job_post(request: Request, db: Session = Depends(get_db)):
    return await instant_mail_sender(db,request)