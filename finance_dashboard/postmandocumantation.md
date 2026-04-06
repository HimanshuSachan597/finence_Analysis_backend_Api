#  Finance Dashboard API Documentation

##  Project Title

**Finance Dashboard API using Django REST Framework**

---

##  Objective

To build a secure backend system for managing financial transactions with role-based access and dashboard analytics using Django REST Framework.

---

##  Technologies Used

 Python
 Django
 Django REST Framework
 JWT Authentication (Simple JWT)
 SQLite Database
 Postman (API Testing)

---

##  User Roles

###  Admin

 Full access (Create, Read, Update, Delete)
 Can create transactions for any user
 Can view all transactions
 Can access dashboard (global analysis)

---

###  Analyst

 Can view all transactions
 Can access dashboard
 Can analyze data (own or specific user)

---

###  Viewer

 Can only view their own transactions
 Cannot create/update/delete
 No dashboard access

---

##  Authentication

### Login API

**Endpoint:**

```
POST /api/token/
```

**Request:**

```json
{
  "username": "admin1",
  "password": "1234"
}
```

**Response:**

```json
{
  "access": "jwt_token"
}
```

---

## 👤 User Registration

**Endpoint:**

```
POST /api/user/register/
```

**Request:**

```json
{
  "username": "user1",
  "password": "1234",
  "role": "viewer"
}
```

---

##  Transactions API

### Create Transaction (Admin Only)

```
POST /api/transactions/
```

**Headers:**

```
Authorization: Bearer <token>
```

**Request:**

```json
{
  "amount": 1000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-06",
  "notes": "income",
  "user": 3
}
```

---

### Get Transactions

```
GET /api/transactions/
```

**Access Rules:**

 Admin → All data
 Analyst → All data
 Viewer → Own data

---

### Update Transaction

```
PUT /api/transactions/{id}/
```

---

### Delete Transaction

```
DELETE /api/transactions/{id}/
```

---

##  Dashboard API

### Get Dashboard Data

```
GET /api/dashboard/
```

**Response:**

```json
{
  "total_income": 5000,
  "total_expense": 2000,
  "net_balance": 3000
}
```

---

### Filter by User

```
GET /api/dashboard/?user=2
```

---

## Authorization Process

 Login using `/api/token/`
 Copy access token
 Add in Postman:

```
Authorization → Bearer Token
```

---

##  Testing Procedure

 Register users (admin, analyst, viewer)
 Login and get token
 Create transactions (admin)
 Fetch transactions
 Access dashboard

---

##  Common Errors

| Error            | Reason           | Solution          |
| ---------------- | ---------------- | ----------------- |
| 401 Unauthorized | Missing token    | Add JWT token     |
| 403 Forbidden    | Role restriction | Check user role   |
| Invalid pk       | Wrong user ID    | Use valid user ID |

---

##  Project Structure

```
finance_dashboard/
│
├── users/          # User & roles
├── finance/        # Transactions
├── dashboard/      # Analytics
├── manage.py
```

---

## Conclusion

This project successfully implements:

 Role-based access control
 Secure authentication
 Transaction management
 Financial analytics dashboard

---

##  Submitted By

HIMANSHU SACHAN
