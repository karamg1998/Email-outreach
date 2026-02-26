from sqlalchemy import text
import json
from app.Services.job_desc_analyzer import generate_email_jd
from app.Services.main_services import send_email
from app.Services.ai_services import generate_email

async def health():
     return {"success":"ok"}

async def email_adder_email_leads_bulk(db:Session,request):
     body = await request.json()
     arr = body["data"]
     
     if(len(arr) == 0):
         return {"msg":"no records"}

     else:     
         raw_sql = text("""insert into email_leads (name,email,designation,company,status) values(:name,:email,:designation,:company,:status)""")
         params = [{"name":e.get("Name"),"email":e.get("Email"),"designation":e.get("Title"),"company":e.get("Company"),"status":"pending"} for e in arr]
         res = db.execute(raw_sql,params)
         db.commit()

         return {
        "success": True,
        "inserted": res.rowcount
    }

async def email_adder_secondary_leads_bulk(db:Session,request):
     body = await request.json()
     arr = body["data"]
     if(len(arr) == 0):
         return {"msg":"no records"}

     else:     
         raw_sql = text("""insert into secondary_leads (name,email,designation,company,status) values(:name,:email,:designation,:company,:status)""")
         params = [{"name":e.get("Name"),"email":e.get("Email"),"designation":e.get("Title"),"company":e.get("Company"),"status":"pending"} for e in arr]
         res = db.execute(raw_sql,params)
         db.commit()

         return {
        "success": True,
        "inserted": res.rowcount
    }    
     
async def email_adder_email_leads(db:Session,request):
     body = await request.json()
        
     raw_sql = text("""insert into email_leads (name,email,designation,company,status) values(:name,:email,:designation,:company,:status)""")
     params = {"name":body.get("Name"),"email":body.get("Email"),"designation":body.get("Tiltle"),"company":body.get("Company"),"status":"pending"}
     res = db.execute(raw_sql,params)
     db.commit()
     return {"success":True}   

async def email_adder_secondary_leads(db:Session,request):
     body = await request.json()
        
     raw_sql = text("""insert into secondary_leads (name,email,designation,company,status) values(:name,:email,:designation,:company,:status)""")
     params = {"name":body.get("Name"),"email":body.get("Email"),"designation":body.get("Tiltle"),"company":body.get("Company"),"status":"pending"}
     res = db.execute(raw_sql,params)
     db.commit()
     return {"success":True} 

async def job_post_analyzer(db:Session,request):
     body = await request.json()
     job_description = body.get("job")
        
     raw_sql = text("""insert into job_desc (job,status) values(:job,:status)""")
     params = {"job":job_description,"status":"pending"}
     res = db.execute(raw_sql,params)
     db.commit()


     try:
        #  AI generates email
        ai_response = generate_email_jd(job_description)
        ai_data = json.loads(ai_response)

        # Send email
        send_email(
            to_email=ai_data["to"],
            subject=ai_data["subject"],
            body=ai_data["body"]
        )

        # Mark sent
        db.execute(
            text("UPDATE job_desc SET status='sent' WHERE job=:job"),
            {"job": job_description}
        )
        db.commit()
        return f"email sent to the post given"

     except Exception as e:
        db.rollback()
        db.execute(
            text("UPDATE job_desc SET status='failed' WHERE job=:job"),
            {"job": job}
        )
        db.commit()
        return str(e)

async def instant_mail_sender(db:Session,request):
     body = await request.json()
     email = body.get("email")
        
     raw_sql = text("""insert into secondary_leads (email,status) values(:email,:status)""")
     params = {"email":email,"status":"pending"}
     res = db.execute(raw_sql,params)
     db.commit()


     try:
        #  AI generates email
        ai_response = generate_email(email,"","","")
        ai_data = json.loads(ai_response)

        #  Send email
        send_email(
            to_email=ai_data["to"],
            subject=ai_data["subject"],
            body=ai_data["body"]
        )

        # Mark sent
        db.execute(
            text("UPDATE secondary_leads SET status='sent' WHERE email=:email"),
            {"email": email}
        )
        db.commit()
        return f"email sent to the email given"

     except Exception as e:
        db.rollback()
        db.execute(
            text("UPDATE secondary_leads SET status='failed' WHERE email=:email"),
            {"email": email}
        )
        db.commit()
        return str(e)