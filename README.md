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

Test Case 2: Title contains leading and trailing spaces
Input: title=" Meeting ", content="Notes"
Expected: 201 Created, title trimmed to "Meeting"

Test Case 3: Content contains leading and trailing spaces
Input: title="Meeting", content=" Notes "
Expected: 201 Created, content trimmed

Test Case 4: Missing title field
Input: content="Notes"
Expected: 400 Bad Request

Test Case 5: Missing content field
Input: title="Meeting"
Expected: 400 Bad Request

Test Case 6: Empty title string
Input: title="", content="Notes"
Expected: 400 Bad Request

Test Case 7: Empty content string
Input: title="Meeting", content=""
Expected: 400 Bad Request

Test Case 8: Title only contains spaces
Input: title=" ", content="Notes"
Expected: 400 Bad Request

Test Case 9: Content only contains spaces
Input: title="Meeting", content=" "
Expected: 400 Bad Request

Test Case 10: Rate limit exceeded
Action: Send more than 5 POST requests within 1 minute
Expected: 429 Too Many Requests

#### B. Get All Notes – GET /notes

Test Case 11: Get notes when notes exist
Expected: 200 OK, list of notes returned

Test Case 12: Get notes when no notes exist
Expected: 200 OK, empty list returned

Test Case 13: Notes are sorted by last updated time
Action: Update an older note
Expected: Updated note appears first

#### C. Update Note – PUT /notes/{id}

Test Case 14: Update both title and content
Input: new title and new content
Expected: 200 OK, updated note returned

Test Case 15: Update only title
Input: title="Updated Title"
Expected: 200 OK, content unchanged

Test Case 16: Update only content
Input: content="Updated Content"
Expected: 200 OK, title unchanged

Test Case 17: Update with same data (no changes)
Input: same title and content
Expected: 200 OK, message "No changes detected"

Test Case 18: Update non-existent note ID
Input: valid JSON, invalid ID
Expected: 404 Not Found

Test Case 19: Update with empty title
Input: title=""
Expected: 400 Bad Request

Test Case 20: Update with empty content
Input: content=""
Expected: 400 Bad Request

Test Case 21: Update with title containing only spaces
Input: title=" "
Expected: 400 Bad Request

#### D. Search Notes – GET /notes/search?q=

Test Case 22: Search with full title match
Query: "Meeting"
Expected: Matching notes returned

Test Case 23: Search with partial match
Query: "Meet"
Expected: Matching notes returned

Test Case 24: Search is case-insensitive
Query: "meeting"
Expected: Matching notes returned

Test Case 25: Search matches content
Query: word inside content
Expected: Matching notes returned

Test Case 26: Search with no matching results
Query: "randomtext"
Expected: 200 OK, empty list

Test Case 27: Search with empty query parameter
Query: ""
Expected: 400 Bad Request

#### E. General / Validation

Test Case 28: Invalid JSON format
Input: malformed JSON
Expected: 400 Bad Request

Test Case 29: Extra unknown fields in request body
Input: title, content, extraField
Expected: Extra fields ignored or rejected (document behavior)
