# StackVision - Database Design

## Overview

The database stores users, scanned repositories, scan results, detected technologies, and the evidence used for each detection.

---

# Entity Relationship

Users
│
├── Repositories
│
└── Scans
     │
     ├── Technologies
     │
     └── Evidence

---

# Tables

## Users

| Field | Type |
|------|------|
| id | UUID |
| name | String |
| email | String (Unique) |
| password_hash | String |
| created_at | Timestamp |

---

## Repositories

| Field | Type |
|------|------|
| id | UUID |
| user_id | UUID |
| repository_name | String |
| github_url | String |
| uploaded_zip | Boolean |
| created_at | Timestamp |

---

## Scans

| Field | Type |
|------|------|
| id | UUID |
| repository_id | UUID |
| status | String |
| started_at | Timestamp |
| completed_at | Timestamp |

Status values:

- Pending
- Running
- Completed
- Failed

---

## Technologies

| Field | Type |
|------|------|
| id | UUID |
| scan_id | UUID |
| name | String |
| category | String |
| confidence | Integer |

Example:

React

Frontend

98

---

## Evidence

| Field | Type |
|------|------|
| id | UUID |
| technology_id | UUID |
| file_path | String |
| matched_text | Text |

Example:

package.json

"react": "^19.0.0"

main.jsx

ReactDOM.createRoot()

---

# Relationships

User

↓

Repositories

↓

Scans

↓

Technologies

↓

Evidence