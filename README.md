# Employee Management REST API

A beginner-friendly backend project built using Python, Flask, and SQLite. This project demonstrates REST API development with full CRUD operations (Create, Read, Update, Delete).

## Features

* Create Employee
* Get Employee By ID
* Get All Employees
* Update Employee Salary
* Delete Employee
* SQLite Database Integration
* REST API Architecture
* JSON Request and Response Handling

## Technologies Used

* Python
* Flask
* SQLite3
* Thunder Client (API Testing)

## API Endpoints

### Home

```http
GET /
```

Response:

```json
{
    "message": "Employee API Running"
}
```

### Create Employee

```http
POST /employee
```

Request:

```json
{
    "name": "Santhosh",
    "role": "Backend Developer",
    "salary": 50000
}
```

### Get Employee By ID

```http
GET /employee/<id>
```

Example:

```http
GET /employee/1
```

### Get All Employees

```http
GET /employees
```

### Update Employee Salary

```http
PUT /employee/<id>
```

Request:

```json
{
    "salary": 60000
}
```

### Delete Employee

```http
DELETE /employee/<id>
```

## Database Schema

```sql
CREATE TABLE employees(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    role TEXT,
    salary INTEGER
);
```

## Learning Outcomes

Through this project, I learned:

* REST API Fundamentals
* CRUD Operations
* Flask Routing
* JSON Handling
* SQLite Database Integration
* SQL Queries (INSERT, SELECT, UPDATE, DELETE)
* API Testing Using Thunder Client
* Backend Development Basics

## Future Improvements

* Input Validation
* Search Employee API
* JWT Authentication
* Login System
* MySQL Integration
* Docker Deployment

## Author

Santhosh KM

BCA Student | Aspiring Backend Developer | AI & Data Science Learner
