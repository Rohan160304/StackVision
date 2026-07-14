# StackVision - System Architecture

## High-Level Architecture

```
                User
                  │
                  ▼
        React Frontend (UI)
                  │
             REST API (HTTP)
                  │
                  ▼
          FastAPI Backend
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
 Repository Scanner   PostgreSQL Database
        │
        ▼
Technology Detection Engine
        │
        ▼
 Scan Results & Evidence
```

---

## Components

### React Frontend

Responsible for:

- User Authentication
- Dashboard
- GitHub URL Submission
- ZIP Upload
- Viewing Scan Results
- Viewing Scan History

---

### FastAPI Backend

Responsible for:

- Authentication
- Scan Requests
- File Uploads
- Repository Processing
- Database Operations
- Returning Results

---

### Repository Scanner

Responsibilities:

- Clone GitHub repositories
- Extract ZIP uploads
- Traverse project files
- Build a file index

---

### Technology Detection Engine

Responsibilities:

- Analyze project files
- Detect technologies
- Generate confidence scores
- Collect evidence
- Categorize technologies

---

### PostgreSQL Database

Stores:

- Users
- Repositories
- Scans
- Technologies
- Detection Evidence

---

## Request Flow

User

↓

React Frontend

↓

FastAPI API

↓

Repository Scanner

↓

Detection Engine

↓

Database

↓

Results

↓

React Frontend

↓

User