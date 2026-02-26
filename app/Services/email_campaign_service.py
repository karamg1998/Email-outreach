from sqlalchemy import text
import json
from app.Services.ai_services import generate_email
from app.Services.main_services import send_email


def process_one_email_lead(db:Session):
    # Get one pending email
    lead = db.execute(
        text("""
        SELECT id, email,name,designation,company FROM email_leads
        WHERE status = 'pending'
        ORDER BY id
        LIMIT 1
        """)
    ).fetchone()

    if not lead:
        return "No pending emails"
    
    id, email, name, designation, company = lead


    # Mark processing
    db.execute(
        text("UPDATE email_leads SET status='processing' WHERE id=:id"),
        {"id": id}
    )
    db.commit()

    try:
        # AI generates email
        ai_response = generate_email(email,name,company,designation)
        ai_data = json.loads(ai_response)

        # Send email
        send_email(
            to_email=email,
            subject=ai_data["subject"],
            body=ai_data["body"]
        )

        # Mark sent
        db.execute(
            text("UPDATE email_leads SET status='sent' WHERE id=:id"),
            {"id": id}
        )
        db.commit()
        return f"Sent email to {email}"

    except Exception as e:
        db.rollback()
        db.execute(
            text("UPDATE email_leads SET status='failed' WHERE id=:id"),
            {"id": id}
        )
        db.commit()
        return str(e)
    

