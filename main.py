from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import datetime
from database import get_db

app = FastAPI(title="Day Insight API")

# Setup CORS to allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict to frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Submission(BaseModel):
    id: str
    title: str
    category: str
    description: str
    type: str
    date: str
    addedDate: str
    createdAt: int
    userSubmitted: bool

def serialize_doc(doc):
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    if "itemId" in doc:
        doc["id"] = doc.pop("itemId")
    return doc

@app.get("/today")
def get_today():
    db = get_db()
    today_date_str = datetime.datetime.now().strftime("%m-%d")
    events_cursor = db["events"].find({"date": today_date_str})
    events = [serialize_doc(doc) for doc in events_cursor]
    return events

@app.get("/category/{category}")
def get_category(category: str):
    db = get_db()
    today_date_str = datetime.datetime.now().strftime("%m-%d")
    events_cursor = db["events"].find({"date": today_date_str, "category": category})
    events = [serialize_doc(doc) for doc in events_cursor]
    return events

@app.post("/submit")
def submit_contribution(submission: Submission):
    db = get_db()
    doc = submission.dict()
    doc["status"] = "pending"
    result = db["submissions"].insert_one(doc)
    doc["_id"] = str(result.inserted_id)
    return serialize_doc(doc)

@app.get("/admin/pending")
def get_pending():
    db = get_db()
    submissions_cursor = db["submissions"].find({"status": "pending"})
    # Convert pydantic dump string _id back correctly if needed, but here they are just mongo docs
    submissions = [serialize_doc(doc) for doc in submissions_cursor]
    return submissions

@app.post("/admin/approve/{submission_id}")
def approve_submission(submission_id: str):
    from bson.objectid import ObjectId
    db = get_db()
    try:
        obj_id = ObjectId(submission_id)
    except:
        # Some submissions in the mock data might just use string IDs
        obj_id = submission_id
        
    submission = db["submissions"].find_one({"_id": obj_id})
    if not submission:
        # Also try with string id directly
        submission = db["submissions"].find_one({"_id": submission_id})
        if not submission:
            raise HTTPException(status_code=404, detail="Submission not found")
        else:
            obj_id = submission_id
        
    if submission.get("status") != "pending":
        raise HTTPException(status_code=400, detail="Submission is not pending")
        
    # Update status in submissions
    db["submissions"].update_one(
        {"_id": obj_id},
        {"$set": {"status": "approved"}}
    )
    
    # Prepare for events collection
    event_doc = dict(submission)
    del event_doc["_id"] # Let mongo assign a new one or keep the original as another field
    del event_doc["status"]
    
    # Needs a date to show up in "today". If they approve it today, it should probably show up today.
    # We will ensure it has the current MM-DD date
    event_doc["date"] = datetime.datetime.now().strftime("%m-%d")
    
    db["events"].insert_one(event_doc)
    
    return {"message": "Approved successfully"}

@app.post("/admin/event")
def create_event(submission: Submission):
    db = get_db()
    doc = submission.dict()
    # Direct insertion to events, convert date to MM-DD format if needed
    if len(doc.get("date", "")) >= 10:  # e.g. YYYY-MM-DD
        doc["date"] = doc["date"][5:10]
    
    result = db["events"].insert_one(doc)
    doc["_id"] = str(result.inserted_id)
    return serialize_doc(doc)

@app.delete("/admin/pending/{submission_id}")
def delete_pending(submission_id: str):
    from bson.objectid import ObjectId
    db = get_db()
    
    query = {"$or": [{"id": submission_id}]}
    
    try:
        obj_id = ObjectId(submission_id)
        query["$or"].append({"_id": obj_id})
    except:
        pass
        
    result = db["submissions"].delete_one(query)
        
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Submission not found")
        
    return {"message": "Deleted successfully"}
