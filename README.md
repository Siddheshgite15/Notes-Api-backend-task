# Notes-Api-backend-task

Project is a minimal REST API built using Flask to manage notes with basic intelligence search.
It goes beyond simple CRUD by handling validation, trimming input, detecting no-change updates,intelligent search, and rate limiting.

## Features

Create notes with validation
Get all notes sorted by latest update
Update notes with partial updates
Detect and handle “no changes” during update
Search notes intelligently (case-insensitive, partial match)
Rate limit: max 5 note creations per minute
SQLite database (no setup required)

## Tech Stack

Python 3
Flask
Flask SQLAlchemy
Flask Limiter
SQLite

## Project Structure
notes-api/
├-- app.py
├-- requirements.txt
└-- notes.db   (auto-created)

## Setup Instructions

1. Clone or Download
-git clone https://github.com/Siddheshgite15/Notes-Api-backend-task
-cd notes-api

2. Install Dependencies
-pip install -r requirements.txt

3. Run the App
-python app.py


Server runs at: http://127.0.0.1:5000

## API Endpoints

### 1. Create a Note
POST: /notes
Body (JSON):

{
  "title": "Meeting Notes",
  "content": "Discussed hiring plan and deadlines"
}

#### Rules
-title is required
-content is required
-Extra spaces are trimmed
-Empty strings are rejected
-Rate limit: 5 requests per minute
-Success Response

{
  "id": 1,
  "title": "Meeting Notes",
  "content": "Discussed hiring plan and deadlines",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}

#### 2. Get All Notes

GET: /notes
Returns all notes sorted by most recently updated first.
Response:

[
  {
    "id": 1,
    "title": "Meeting Notes",
    "content": "Discussed hiring plan and deadlines",
    "created_at": "...",
    "updated_at": "..."
  }
]

### 3. Update a Note

PUT: /notes/{id}
Partial updates allowed
Body examples:

a. Update title only:
{
  "title": "Updated Meeting"
}

b. Update content only:
{
  "content": "Updated discussion points"
}

c. If nothing changes
{
  "message": "No changes detected"
}

### 4. Search Notes
GET: /notes/search?q=meeting
Rules:
-Case-insensitive
-Searches in title and content
-Partial match supported
(meet matches meeting)
-Empty query returns error

Response:
[
  {
    "id": 1,
    "title": "Meeting Notes",
    "content": "Discussed hiring plan and deadlines",
    "created_at": "...",
    "updated_at": "..."
  }
]

## Testing the API (Insomnia)

### Steps
-Open Insomnia or Postman
-Create a new request
-Use http://127.0.0.1:5000
-Set headers:
  Content-Type: application/json


### Test cases
#### A. Create Note – POST /notes

Test Case 1: Create note with valid data
Input: title="Meeting", content="Discussed tasks"
Expected: 201 Created, note object returned

Test Case 2: Title and Content contains leading and trailing spaces
Input: title=" Meeting ", content="  Notes  "
Expected: 201 Created, title trimmed to "Meeting" and content to "Discussed tasks"

Test Case 3: Missing title field
Input: content="Notes"
Expected: 400 Bad Request

Test Case 4: Missing content field
Input: title="Meeting"
Expected: 400 Bad Request

Test Case 5: Empty title string
Input: title="", content="Notes"
Expected: 400 Bad Request

Test Case 6: Empty content string
Input: title="Meeting", content=""
Expected: 400 Bad Request

Test Case 7: Title and content contains spaces
Input: title=" ", content=" "
Expected: 400 Bad Request

Test Case 8: Rate limit exceeded
Action: Send more than 5 POST requests within 1 minute
Expected: 429 Too Many Requests

#### B. Get All Notes – GET /notes

Test Case 9: Get notes when notes exist
Expected: 200 OK, list of notes returned

#### C. Update Note – PUT /notes/{id}

Test Case 10: Update both title and content
Input: new title and new content
Expected: 200 OK, updated note returned

Test Case 11: Update with same data (no changes)
Input: same title and content
Expected: 200 OK, message "No changes detected"

Test Case 12: Update non-existent note ID
Input: valid JSON, invalid ID
Expected: 404 Not Found

Test Case 13: Update with empty title and content
Input: title=""
Expected: 400 Bad Request

#### D. Search Notes – GET /notes/search?q=

Test Case 14: Search with full title match
Query: "Meeting"
Expected: Matching notes returned

Test Case 15: Search with partial match
Query: "Meet"
Expected: Matching notes returned

Test Case 16: Search is case-insensitive
Query: "meeting"
Expected: Matching notes returned

Test Case 17: Search matches content
Query: word inside content
Expected: Matching notes returned

Test Case 18: Search with no matching results
Query: "randomtext"
Expected: 200 OK, empty list

Test Case 19: Search with empty query parameter
Query: ""
Expected: 400 Bad Request
