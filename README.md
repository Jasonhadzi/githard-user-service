# User Service Microservice

A standalone Flask microservice for managing users and authentication. This service is part of the githard microservices architecture.

## Features

- User registration
- User authentication (login)
- User project list management
- Automatic API documentation
- Docker containerization support

## Architecture

- **Framework**: Flask
- **Database**: MongoDB (separate `UserService` database)
- **Port**: 5004
- **API Gateway**: Routes requests from `githard-frontend`

## Prerequisites

- Python 3.12+
- MongoDB (or use MongoDB container from docker-compose)

## Setup

### Local Development

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```env
MONGO_USERNAME=your_username
MONGO_PASSWORD=your_password
MONGO_HOST=your_mongodb_host
MONGO_DATABASE=UserService
PORT=5004
```

4. Run the service:
```bash
python app.py
```

## API Endpoints

### POST `/login`
Authenticate a user.

**Request Body:**
```json
{
  "userId": "user123",
  "password": "password123"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Login successful"
}
```

### POST `/add_user`
Create a new user.

**Request Body:**
```json
{
  "userId": "user123",
  "password": "password123"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "User added successfully"
}
```

### POST `/get_user_projects_list`
Get list of projects for a user.

**Request Body:**
```json
{
  "userId": "user123"
}
```

**Response:**
```json
{
  "status": "success",
  "projects": ["project1", "project2"]
}
```

## Database Schema

### Users Collection (`users`)
```json
{
  "userId": "user123",
  "password": "encrypted_password",
  "projects": ["project1", "project2"]
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MONGO_USERNAME` | MongoDB username | Required |
| `MONGO_PASSWORD` | MongoDB password | Required |
| `MONGO_HOST` | MongoDB host | Required |
| `MONGO_DATABASE` | MongoDB database name | `UserService` |
| `PORT` | Service port | `5004` |

