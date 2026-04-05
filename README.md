 Social Analytics Platform (FastAPI Backend)

A lightweight and scalable backend built using **FastAPI** that supports core social media functionalities such as **users, posts, and reactions**. This project demonstrates REST API design, database modeling, and CRUD operations using modern Python tools.




 User Management (Create Users)
 Post Creation and Retrieval
 Reaction System (like, etc.)
 Relational Data (User → Posts → Reactions)
 FastAPI with automatic Swagger docs
 SQLite database (easy to run locally)
 Modular code structure (routes, models, schemas, CRUD)



Techhh

Backend Framework: FastAPI
Database : SQLite
ORM: SQLAlchemy
Validation: Pydantic
Server: Uvicorn


Project Structure

```
backend/
│
├── app/
│   ├── main.py          # Entry point
│   ├── db.py            # Database connection
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── crud.py          # Database operations
│   └── routes/
│       ├── users.py
│       ├── posts.py
│       └── reactions.py
│
├── requirements.txt
├── .env
├── .gitignore
└── social_analytics.db
```



 Setup Instructions

 1. Clone the Repository

```bash
git clone https://github.com/Pragathireddy/social-analytics-platform.git
cd social-analytics-platform/backend
```

 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
```

3. Install Dependencies

```bash
pip install -r requirements.txt
```

 4. Run the Server

```bash
uvicorn app.main:app --reload --port 8001
```

---

 API Documentation

Once the server is running, open:

 http://127.0.0.1:8001/docs

You can test all APIs using Swagger UI.


 API Endpoints

 Users

* `POST /users/` → Create user
* `GET /users/` → Get all users

 Posts

* `POST /posts/` → Create post
* `GET /posts/` → Get all posts

 Reactions

* `POST /reactions/` → Add reaction
* `GET /reactions/` → Get all reactions

 
 
 Sample Request

 Create User

```json
{
  "name": "test",
  "email": "test@example.com",
  "password": "1234"
}
```


 Testing

All endpoints were tested using **Swagger UI** and return proper responses with database persistence.





This project was built as part of a backend development exercise to demonstrate:

* API design
* Database modeling
* FastAPI architecture
* Git & GitHub workflow

