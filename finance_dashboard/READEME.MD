#  Finance Dashboard API

A Finance Management Backend System built using Django REST Framework
with JWT Authentication and Role-Based Access Control (RBAC).

------------------------------------------------------------------------

##  Project Description

This project allows users to manage financial transactions and analyze
data through a dashboard.

### Roles:

   Admin
   Analyst
   Viewer

------------------------------------------------------------------------

##  Features

   JWT Authentication
   Role-based access control
   Transaction CRUD
   Dashboard analytics
   API-based system (Postman)

------------------------------------------------------------------------

##  Tech Stack

-   Python
-   Django
-   Django REST Framework
-   Simple JWT
-   SQLite

------------------------------------------------------------------------

##  Roles & Permissions

  Role      Permissions
  --------- --------------------------------
  Admin     Full access (CRUD + all users)
  Analyst   View + Dashboard
  Viewer    Own data only

------------------------------------------------------------------------

##  Setup

``` bash
git clone <repo>
cd finance_dashboard
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

------------------------------------------------------------------------

##  Authentication

### Login

POST /api/token/

    {
      "username": "admin",
      "password": "1234"
    }

------------------------------------------------------------------------

##  Register User

POST /api/user/register/

    {
      "username": "user1",
      "password": "1234",
      "role": "viewer"
    }

------------------------------------------------------------------------

##  Transactions

### Create (Admin only)

POST /api/transactions/

    {
      "amount": 1000,
      "type": "income",
      "category": "salary",
      "date": "2026-04-06",
      "notes": "income",
      "user": 3
    }

------------------------------------------------------------------------

### Get

GET /api/transactions/

------------------------------------------------------------------------

##  Dashboard

GET /api/dashboard/

------------------------------------------------------------------------

##  Structure

   users/
   finance/
 dashboard/

------------------------------------------------------------------------

##  Author

HIMANSHU SACHAN
