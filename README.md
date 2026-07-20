# 🚀 StackVision

StackVision is a full-stack web application that analyzes GitHub repositories and visualizes their technology stack through an interactive dashboard.

It allows users to add GitHub repositories, scan them for technologies, view repository details, and monitor technology usage using analytics charts.

---

## ✨ Features

- 🔐 JWT Authentication
- 📂 Add GitHub Repositories
- 🗑 Delete Repositories
- 🔍 Scan GitHub Repositories
- 🧠 Automatic Technology Detection
- 📊 Interactive Dashboard
- 📈 Technology Distribution Chart
- 📄 Repository Details Page
- ⚡ FastAPI REST API
- 💾 PostgreSQL Database

---

## 🛠 Tech Stack

### Frontend
- React
- Vite
- Tailwind CSS
- React Router
- Recharts
- Axios
- Lucide React

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- JWT Authentication
- Uvicorn

---

## 📂 Project Structure

```
StackVision/
│
├── backend/
│   ├── app/
│   ├── api/
│   ├── models/
│   ├── services/
│   ├── scanner/
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── pages/
│   ├── services/
│   └── App.jsx
│
├── README.md
└── .gitignore
```

---

## ⚙ Installation

### 1. Clone Repository

```bash
git clone https://github.com/Rohan160304/StackVision.git
```

```
cd StackVision
```

---

### 2. Backend Setup

```
cd backend
```

Create a virtual environment

```
python -m venv .venv
```

Activate

Windows

```
.venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

Run backend

```
python -m uvicorn app.main:app --reload
```

Backend runs on

```
http://127.0.0.1:8000
```

---

### 3. Frontend Setup

```
cd frontend
```

Install dependencies

```
npm install
```

Run

```
npm run dev
```

Frontend runs on

```
http://localhost:5173
```

---

## 📊 Dashboard

The dashboard provides:

- Total Repositories
- Total Scans
- Total Technologies
- Technology Distribution Chart

---

## 🔎 Repository Scanner

Each repository can be scanned to detect technologies such as:

- Python
- Java
- JavaScript
- TypeScript
- React
- Vue
- Angular
- FastAPI
- Spring Boot
- Node.js
- Docker
- PostgreSQL
- MongoDB

(Detection depends on repository contents.)

---

## 📄 Repository Details

Each repository includes:

- Repository Name
- Owner
- GitHub URL
- Latest Scan Status
- Last Scan Time
- Detected Technologies

---

## 🔒 Authentication

StackVision uses JWT authentication for secure API access.

Protected endpoints require a valid Bearer Token.

---

## 🚀 Future Improvements

- Docker Support
- GitHub OAuth Login
- Background Scan Queue
- Live Scan Progress
- Repository Search & Filters
- Scan History Timeline
- Team Workspaces
- CI/CD Pipeline
- Unit Testing
- Cloud Deployment

---

## 👨‍💻 Author

Developed by **Rohan Waghmare**

GitHub:
https://github.com/Rohan160304

---

## 📜 License

This project is developed for learning, portfolio, and educational purposes.