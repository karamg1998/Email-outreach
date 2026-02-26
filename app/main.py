from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()

from fastapi.middleware.cors import CORSMiddleware
from app.Routes.Routes import router
from app.DB.session import engine, SessionLocal
from app.DB.base import Base
from app.Models import email_lead, secondary_lead, job_desc
from apscheduler.schedulers.background import BackgroundScheduler
from app.Services.email_campaign_service import process_one_email_lead

app = FastAPI(title="AI Email Sender")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
Base.metadata.create_all(bind=engine)

scheduler = BackgroundScheduler()


def run_email_job():
    db = SessionLocal()
    try:
        result = process_one_email_lead(db)
        print("Job executed:", result)
    except Exception as e:
        print("Error in scheduled job:", e)
    finally:
        db.close()


@app.on_event("startup")
def start_scheduler():
    scheduler.add_job(
        run_email_job,
        trigger="interval",
        minutes=15,   # ✅ runs every 15 minutes
        jitter=300    # optional: adds up to 5 min randomness
    )
    scheduler.start()
    print("Scheduler started - running every 15 minutes")


@app.on_event("shutdown")
def shutdown_scheduler():
    scheduler.shutdown()
    print("Scheduler shut down")