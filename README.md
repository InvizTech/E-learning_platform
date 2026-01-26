
# Inviztech E-Learning Platform API Documentation

This repository contains the backend API for the Inviztech E-Learning Platform.  
The backend is built using FastAPI and MongoDB and follows RESTful API principles.

---

## System Architecture

The backend is organized into domain-based modules for better scalability and maintenance.

Client (Web / Mobile)  
→ FastAPI REST API  
→ MongoDB (Motor Async Driver)

---

## Authentication Module (`/auth`)

Handles user registration, login, and bot prevention using a server-generated math puzzle.

### Endpoints

| Method | Endpoint | Description |
|------|--------|------------|
| GET | `/auth/puzzle` | Generate a math puzzle and return `puzzle_id` |
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login with credentials and puzzle answer |

### Register Request Body
```json
{
  "email": "user@example.com",
  "password": "minimum8chars",
  "name": "User Name",
  "gender": "male"
}
````

### Login Request Body

```json
{
  "email": "user@example.com",
  "password": "minimum8chars",
  "puzzle_id": "string",
  "puzzle_answer": 10
}
```

---

## User Profile Module (`/users`)

Handles logged-in user profile operations.

### Endpoints

| Method | Endpoint    | Description              | Auth |
| ------ | ----------- | ------------------------ | ---- |
| GET    | `/users/me` | Get current user profile | Yes  |

---

## MCQ & Quiz Module (`/mcqs`)

Provides quiz questions and processes quiz submissions.

### Endpoints

| Method | Endpoint       | Description         |
| ------ | -------------- | ------------------- |
| GET    | `/mcqs/`       | Fetch all MCQs      |
| POST   | `/mcqs/submit` | Submit quiz answers |

### Submit Response Example

```json
{
  "score": 8,
  "total": 10,
  "percentage": 80
}
```

---

## Performance Module (`/performance`)

Tracks and summarizes user quiz performance.

### Endpoints

| Method | Endpoint                  | Description                  |
| ------ | ------------------------- | ---------------------------- |
| GET    | `/performance/my-summary` | Get user performance summary |

### Included Metrics

* Average score
* Best score
* Last 10 quiz attempts

---

## Admin Module (`/admin`)

Restricted endpoints for administrators.

### Endpoints

| Method | Endpoint        | Description               |
| ------ | --------------- | ------------------------- |
| GET    | `/admin/stats`  | Platform statistics       |
| GET    | `/admin/status` | Admin access verification |

---

## Backend Configuration

* Framework: FastAPI
* Database: MongoDB (Motor)
* Authentication: JWT Bearer Token
* Token Expiry: 14,400 minutes (10 days)
* Logging: `logs/backend.log` (10MB rotation)

### Environment Variables

```env
MONGODB_URI=
DB_NAME=
JWT_SECRET_KEY=
```

---

## Utility Scripts

### Load MCQs

```bash
python -m backend.scripts.load_data
```

### Create Admin User

```bash
python -m backend.scripts.create_superuser
```

---

## Authentication Notes

* Login requires solving a math puzzle
* Fetch `/auth/puzzle` before login
* Include token in headers:

```http
Authorization: Bearer <token>
```

---

## License

Internal project for Inviztech. All rights reserved.