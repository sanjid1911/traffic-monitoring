from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import cv2
import shutil
import os

# --- CRITICAL IMPORTS ---
# Ensure you have these files in your 'src' folder
from src.tracker import Tracker
from src.counter import VehicleCounter
from src.detector import detect_vehicles 
# (If you haven't created 'src/detector.py' yet, see the note below)

app = FastAPI()

# Enable CORS so the frontend can talk to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the classes
tracker = Tracker()
counter = VehicleCounter()

@app.post("/process")
async def process_video(file: UploadFile = File(...)):
    # 1. Save uploaded file temporarily
    temp_filename = f"temp_{file.filename}"
    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 2. Open the temporary video file
    cap = cv2.VideoCapture(temp_filename)
    
    current_counts = {} 

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # 3. Run Detection, Tracking, and Counting
        detections = detect_vehicles(frame)
        tracked = tracker.update(detections)
        current_counts = counter.count(tracked)

    cap.release()
    
    # 4. Clean up (delete temp file)
    if os.path.exists(temp_filename):
        os.remove(temp_filename)

    return {
        "status": "success",
        "filename": file.filename,
        "vehicle_counts": current_counts
    }