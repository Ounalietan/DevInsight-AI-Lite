# DevInsight AI Lite - Week 01

## Student Information

- Student Name: Oun Alietan
- GitHub Username: ounalietan

## Project Description

I developed a Python utility that reads software issue records
from JSON files, validates the data, searches for issues,
sorts them by priority, and displays summary statistics.

## Requirements

- Python 3.13.15
- No external libraries are required.

## How to Run

1. Download or clone the repository.
2. Open the project folder.
3. Run the following command in the terminal:

```bash
python Week-01/src/main.py
```

4. Select a data file:
   - 1: Valid Data
   - 2: Invalid Data

5. Select an operation from the main menu.

## Time Complexity (Big O)

### Search Operation - O(n)

The search function uses a linear search algorithm to find
issues that contain a specific keyword in their titles.

It checks each issue once. Assuming a bounded title and
keyword length, the time complexity is O(n), where n is
the number of issues.

## Week 01 Files

- [Source Code](Week-01/src/)
- [Sample Data](Week-01/sample-data/)
- [Test Results](Week-01/docs/test_results.txt)

## Week 02 - Software Engineering and System Design

During this week, I documented the system requirements,
designed the database and application architecture,
and organized the project backlog.

### Documentation

- [Software Requirements Specification](docs/SRS.md)
- [Product Backlog](docs/backlog.md)
- [Entity Relationship Diagram](docs/erd.md)
- [System Architecture and Use Cases](docs/architecture.md)
- [Individual Portfolio](docs/portfolio/Oun-Alietan.md)

### Project Management

- [GitHub Project Board](https://github.com/users/Ounalietan/projects/1)
- [Design Review](https://github.com/Ounalietan/DevInsight-AI-Lite/issues/5)

### Running the HTTP Experiments

Run the following commands from the project root
using Python 3.13.15.

#### HTTP and HTTPS Experiment

```bash
python experiments/raw_http.py www.python.org
```

#### Local HTTP Server

```bash
python experiments/tiny_server.py
```

Open a second PowerShell terminal and run:

```powershell
curl.exe -i http://127.0.0.1:8000/api/issues
curl.exe -i http://127.0.0.1:8000/api/nothing
```

Expected responses:

- 200 OK for the valid endpoint.
- 404 Not Found for the invalid endpoint.

Press Ctrl+C to stop the local server.


## Week 03 - Database and Backend Development

This week, I implemented the backend of DevInsight AI Lite
using FastAPI, SQLAlchemy, Pydantic and SQLite.

### Implemented Features

- Four relational database tables.
- Database constraints, relationships and indexes.
- Request and response validation.
- Issue creation, retrieval, editing and deletion.
- Filtering, searching, sorting and pagination.
- Issue status transitions and comments.
- Dashboard statistics.
- 14 REST API operations.

### Technologies

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

### Installation and Setup

Run the following commands from the project root
using Windows PowerShell.

#### 1. Create a virtual environment

```powershell
python -m venv .venv
```

#### 2. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

#### 3. Initialize the database

```powershell
.\.venv\Scripts\python.exe -m scripts.seed_demo
```

The initial demonstration data includes:

- 4 users
- 3 projects
- 60 issues

#### 4. Start the API server

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8001
```

#### 5. Open Swagger UI

Open the following address in a browser:

http://127.0.0.1:8001/docs

To stop the server, press Ctrl + C.

### Database Structure

| Table | Purpose |
|---|---|
| users | Store user information and roles |
| projects | Store project information |
| issues | Track reported problems and their status |
| comments | Store discussions related to issues |

### Project Structure

| File | Responsibility |
|---|---|
| app/main.py | Application startup and error handling |
| app/database.py | Database connection and sessions |
| app/models.py | Database tables and relationships |
| app/schemas.py | Data validation and response models |
| app/errors.py | Application exceptions |
| app/deps.py | Shared API dependencies |
| app/services/issues.py | Issue business logic |
| app/routers/issues.py | Issue API endpoints |
| scripts/seed_demo.py | Database initialization |
| data/issues_seed.csv | Demonstration issue data |


### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/projects | List projects |
| POST | /api/projects | Create a project |
| GET | /api/projects/{project_id} | Retrieve a project |
| GET | /api/users | List users |
| POST | /api/users | Create a user |
| GET | /api/issues | List and filter issues |
| POST | /api/issues | Create an issue |
| GET | /api/issues/{issue_id} | Retrieve an issue |
| PATCH | /api/issues/{issue_id} | Update an issue |
| DELETE | /api/issues/{issue_id} | Delete an issue |
| PATCH | /api/issues/{issue_id}/status | Change issue status |
| GET | /api/issues/{issue_id}/comments | List comments |
| POST | /api/issues/{issue_id}/comments | Add a comment |
| GET | /api/stats | Retrieve dashboard statistics |

### API Request and Response Examples

#### Example 1 - Create an issue

POST `/api/issues`

Request body:

```json
{
  "project_id": 1,
  "reporter_id": 1,
  "title": "Login button not working",
  "description": "The login button does not respond when clicked.",
  "category": "bug",
  "priority": "high"
}
```

Response: 201 Created (selected fields)

```json
{
  "id": 61,
  "title": "Login button not working",
  "category": "bug",
  "priority": "high",
  "status": "open"
}
```

#### Example 2 - Change issue status

PATCH `/api/issues/61/status`

Request body:

```json
{
  "status": "in_progress",
  "comment": "Started investigating the login button issue.",
  "author_id": 1
}
```

Response: 200 OK (selected fields)

```json
{
  "id": 61,
  "title": "Login button not working",
  "status": "in_progress"
}
```

#### Example 3 - Retrieve a missing issue

GET `/api/issues/99999`

Response: 404 Not Found

```json
{
  "detail": "issue 99999 does not exist"
}
```

### Manual API Testing

I tested the following operations using Swagger UI.

| Test | Expected | Actual | Result |
|---|---|---|---|
| List projects | 200 | 200 | Passed |
| Retrieve statistics | 200 | 200 | Passed |
| Create an issue | 201 | 201 | Passed |
| Change issue status | 200 | 200 | Passed |
| Retrieve comments | 200 | 200 | Passed |
| Submit a short title | 422 | 422 | Passed |
| Retrieve a missing issue | 404 | 404 | Passed |

### Initial Dashboard Statistics

Before creating additional test issues, the database
returned the following statistics.

| Metric | Count |
|---|---:|
| Total issues | 60 |
| Active issues | 39 |
| Open | 22 |
| In progress | 17 |
| Resolved | 13 |
| Closed | 8 |
## Week 04 - Web Interface

During this week, I developed a web interface for DevInsight AI Lite using FastAPI, Jinja2, Bootstrap and JavaScript.

### Technologies

- Python 3.13.15
- FastAPI
- SQLAlchemy
- SQLite
- Jinja2
- Bootstrap 5
- HTML, CSS and JavaScript
- Fetch API

### Implemented Features

- Responsive dashboard with live statistics.
- Dynamic project filtering without page reload.
- Issue searching, filtering, sorting and pagination.
- Issue creation, editing and deletion.
- Status transitions and comments.
- Project creation and duplicate key validation.
- Client-side and server-side form validation.
- Custom HTML error pages.
- Keyboard navigation and responsive design.

### Development Slices

| Slice | Description | Pull Request |
|---|---|---|
| A | Application frame and shared templates | [#39](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/39) |
| B | Dashboard and live statistics | [#41](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/41) |
| C | Issue list and detail pages | [#43](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/43) |
| D | Issue forms and project management | [#45](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/45) |

### Running the Application

Clone the repository and open the project directory.

Create a virtual environment:

```powershell
py -3.13 -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Initialize the demonstration database:

```powershell
.\.venv\Scripts\python.exe -m scripts.seed_demo
```

Start the application:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8001
```

### Application Pages

| Page | URL |
|---|---|
| Dashboard | http://127.0.0.1:8001/ |
| Issues | http://127.0.0.1:8001/issues |
| Create Issue | http://127.0.0.1:8001/issues/new |
| Issue Details | http://127.0.0.1:8001/issues/1 |
| Edit Issue | http://127.0.0.1:8001/issues/1/edit |
| Projects | http://127.0.0.1:8001/projects |
| API Documentation | http://127.0.0.1:8001/docs |

### Testing Results

| Test | Result |
|---|---|
| Dashboard statistics | Passed |
| Dynamic project filtering | Passed |
| Issue search and filtering | Passed |
| Issue creation | Passed |
| Issue editing | Passed |
| Issue deletion | Passed |
| Status transitions | Passed |
| Comment persistence | Passed |
| Form validation | Passed |
| Duplicate project rejection | Passed |
| Custom 404 page | Passed |
| Mobile dashboard at 390px | Passed |

### Clean Clone Test

I tested the application using a fresh clone and a separate virtual environment.

- Successfully installed all dependencies.
- Initialized 4 users, 3 projects and 60 issues.
- Verified all 14 template and static files.
- Verified all seven application pages returned HTTP 200.
- Created issue 61 and verified the HTTP 303 redirect.
- Confirmed 61 total issues and 40 active issues.
- Verified a clean Git working tree.

### Project Documentation

- [Individual Portfolio](docs/portfolio/Oun-Alietan.md)
- [Software Requirements Specification](docs/SRS.md)
- [System Architecture](docs/architecture.md)
- [Entity Relationship Diagram](docs/erd.md)
- [Product Backlog](docs/backlog.md)


### Week 04 - Workflow Screenshots

#### 1. Create an Issue
Successfully created a new issue using the web form.

![Create Issue](docs/screenshots/week4-create.png)

#### 2. Edit an Issue
Updated the issue title and priority successfully.

![Edit Issue](docs/screenshots/week4-edit.png)

#### 3. Filter Issues
Filtered issues by search text, status and priority sorting.

![Filter Issues](docs/screenshots/week4-filter.png)

#### 4. Change Issue Status
Changed an issue from Open to In progress during a separate test.

![Change Status](docs/screenshots/week4-status.png)