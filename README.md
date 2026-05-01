# Microservices Project (FastAPI)

## 📌 Overview
This is a simple microservices-based project built using FastAPI.

## 🧩 Services
- User Service (Port 8001)
- Product Service (Port 8002)
- Order Service (Port 8003)

## 🚀 How to Run

### 1. Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```
pip install -r requirements.txt
```

### 3. Run Services
```
uvicorn main:app --port 8001 --reload
uvicorn main:app --port 8002 --reload
uvicorn main:app --port 8003 --reload
```

## 🔗 API Docs
- http://localhost:8001/docs
- http://localhost:8002/docs
- http://localhost:8003/docs

## 🧠 Concept
This project demonstrates:
- Microservices architecture
- Service-to-service communication
- REST API integration