# 🚗 AI Traffic Monitoring System

An end-to-end Computer Vision project that detects, tracks, and counts vehicles (Cars, Buses, Trucks, Motorbikes) in video footage using YOLOv8 and Python. It includes a FastAPI backend and a clean HTML/JS dashboard for users to upload and analyze videos.

![AI Detection Demo](assets/demo.jpg)
*(Example of YOLOv8 Vehicle Detection)*

## 🌟 Features
- **Object Detection**: Uses YOLOv8 to identify vehicles.
- **Object Tracking**: Assigns unique IDs to vehicles to track them across frames.
- **Vehicle Counting**: Counts vehicles as they cross a specific line.
- **Web Interface**: Simple Dark Mode UI to upload videos and view results.
- **API**: FASTAPI backend for processing video data.

## 📸 Dashboard Screenshot
![Dashboard Interface](assets/dashboard.jpg)
*(Make sure to save your own screenshot as 'assets/dashboard.png')*

## 🛠️ Tech Stack
- **Python 3.11**
- **YOLOv8** (Ultralytics)
- **OpenCV** (Video processing)
- **FastAPI** (Backend API)
- **HTML/CSS/JS** (Frontend)

## 📂 Project Structure
```text
traffic-monitoring/
│
├── assets/              
│   └── dashboard.png
│
├── frontend/
│   └── index.html       # The Dashboard
│
├── src/
│   ├── api.py           # FastAPI Server
│   ├── detector.py      # YOLOv8 Logic
│   ├── tracker.py       # Object Tracking Logic
│   └── counter.py       # Counting Logic
│
├── .gitignore
├── requirements.txt
└── README.md