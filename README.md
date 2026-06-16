
# Feedback Management System API

A professional RESTful API built using Flask and SQLite to collect and manage user feedback.  
Users can submit feedback, view all feedback, and delete feedback records.

---

## Features

- Add Feedback
- View All Feedback
- Delete Feedback
- SQLite Database Integration
- Input Validation
- Error Handling
- Structured JSON Responses
- REST API Design

---

##  Project Structure

```text
feedback-management-api/
│
├── app.py
├── feedback.db
├── README.md
└── requirements.txt
```

---

##  Installation

### . Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/feedback-management-api.git
```

Move into project:

```bash
cd feedback-management-api
```

---


### . Install Dependencies

```bash
pip install flask
```

---

### . Run Application

```bash
python app.py
```

Server:

```text
http://127.0.0.1:5000
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /feedback | Add Feedback |
| GET | /feedback | Get All Feedback |
| DELETE | /feedback/<id> | Delete Feedback |

---

##  Add Feedback

Request:

```http
POST /feedback
```

Request Body:

```json
{
  "name": "Maheen",
  "message": "Very good project"
}
```

Response:

```json
{
  "message": "Feedback added",
  "feedback_id": 1
}
```

Status:

```text
201 Created
```

---

## Get All Feedback

Request:

```http
GET /feedback
```

Response:

```json
[
  {
    "id": 1,
    "name": "Maheen",
    "message": "Very good project"
  }
]
```

---

## Delete Feedback

Request:

```http
DELETE /feedback/1
```

Response:

```json
{
  "message": "Feedback deleted"
}
```

Status:

```text
200 OK
```
---

## Author

**Maheen Asad**

Flask • SQLite • REST API

---

 If you found this project useful, give it a star on GitHub.
