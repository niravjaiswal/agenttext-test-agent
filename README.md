# FastAPI Message Concatenation API

A simple testing API built with FastAPI that concatenates a list of messages into a single output string.

## Features

- **POST /concatenate** - Concatenates a list of messages
- Validates that the count matches the list length
- Returns concatenated messages as a single string

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

Start the development server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Endpoints

### GET /
Health check endpoint that returns a welcome message.

**Response:**
```json
{
  "message": "FastAPI Testing API - use POST /concatenate endpoint"
}
```

### POST /concatenate
Concatenates a list of messages into a single output message.

**Request Body:**
```json
{
  "messages": ["string"],
  "count": 0
}
```

**Parameters:**
- `messages` (array of strings, required): List of messages to concatenate
- `count` (integer, required): Must equal the length of the messages list

**Response:**
```json
{
  "output_message": "string"
}
```

**Success Response (200):**
```json
{
  "output_message": "Hello World!"
}
```

**Error Response (422) - Validation Error:**
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "count"],
      "msg": "Value error, count must equal the length of messages list. Expected 4, got 5",
      "input": 5
    }
  ]
}
```

## Examples

### Example 1: Basic concatenation
```bash
curl -X POST "http://localhost:8000/concatenate" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": ["Hello", " ", "World", "!"],
    "count": 4
  }'
```

**Response:**
```json
{
  "output_message": "Hello World!"
}
```

### Example 2: Single message
```bash
curl -X POST "http://localhost:8000/concatenate" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": ["Test message"],
    "count": 1
  }'
```

**Response:**
```json
{
  "output_message": "Test message"
}
```

### Example 3: Empty list
```bash
curl -X POST "http://localhost:8000/concatenate" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [],
    "count": 0
  }'
```

**Response:**
```json
{
  "output_message": ""
}
```

### Example 4: Invalid count (will fail validation)
```bash
curl -X POST "http://localhost:8000/concatenate" \
  -H "Content-Type: application/json" \
  -d '{
    "messages": ["Hello", "World"],
    "count": 3
  }'
```

**Response (422 Error):**
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "count"],
      "msg": "Value error, count must equal the length of messages list. Expected 2, got 3",
      "input": 3
    }
  ]
}
```

## Project Structure

```
.
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Technologies Used

- **FastAPI** - Modern, fast web framework for building APIs
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI web server implementation
