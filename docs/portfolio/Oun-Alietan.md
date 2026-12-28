# Individual Portfolio - Week 02

## Student Information

- Name: Oun Alietan
- GitHub Username: Ounalietan
- Project: DevInsight AI Lite

## 1. My Contribution

I completed the requirements analysis and system design
for DevInsight AI Lite as an individual project.

My contributions included:

- Writing the Software Requirements Specification.
- Creating 12 user stories with acceptance criteria.
- Designing the Entity Relationship Diagram.
- Designing the system architecture and use case diagram.
- Running HTTP and HTTPS experiments.
- Organizing the GitHub project board.

## 2. Merged Pull Requests

- [Requirements Specification](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/1)
- [Product Backlog](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/2)
- [Entity Relationship Diagram](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/3)
- [System Architecture](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/4)

## 3. Design Review Finding

Finding:
The architecture did not clearly explain how invalid
issue titles would be handled.

Decision:
I documented the validation workflow using Pydantic.
Titles containing fewer than five characters are rejected
before saving the issue to the database.

[Design Review](https://github.com/Ounalietan/DevInsight-AI-Lite/issues/5)

## 4. Requirement Improvement

Requirement: NFR-2

Before:
Category suggestions must take less than 200 ms.

After:
Category predictions must take less than 200 ms of
server processing time, excluding network latency.

Reason:
This clarification makes the performance requirement
more precise, measurable and easier to test.


---

# Individual Portfolio - Week 03

## Student Information

- Name: Oun Alietan
- GitHub Username: Ounalietan
- Project: DevInsight AI Lite

## 1. My Contribution

I implemented the database and backend of DevInsight AI Lite
as an individual project.

I completed all four development slices:

- Slice A: Database tables, relationships and demonstration data.
- Slice B: Request and response schemas and validation.
- Slice C: Business logic and database services.
- Slice D: REST API endpoints and documentation.

## 2. Merged Pull Requests

- [Slice A - Database Tables](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/30)
- [Slice B - API Schemas](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/32)
- [Slice C - Services](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/34)
- [Slice D - REST API](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/36)

## 3. Files I Implemented

| File | Responsibility |
|---|---|
| app/models.py | Database tables and relationships |
| app/schemas.py | Input validation and response schemas |
| app/services/issues.py | Business logic and database operations |
| app/routers/issues.py | REST API endpoints |
| app/main.py | Application initialization and error handling |

## 4. Testing and Verification

I tested the backend using Swagger UI and verified
successful requests and error responses.

I also cloned the repository into a separate directory
and followed the README installation instructions.

The fresh installation produced:

- 4 users
- 3 projects
- 60 issues
- 39 active issues
- 14 API operations


## 5. Code Review

As an individual contributor, I performed a self-review
of my backend implementation.

I reviewed the API routers, application configuration,
error handling and README documentation.

I also verified successful API responses and validation errors.

- [Self-review on Pull Request #36](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/36#pullrequestreview-6525275664)

## 6. Show It Tasks

### Task 1 - Open Issues per Project

I used JOIN and GROUP BY to count open issues.

| Project | Open Issues |
|---|---:|
| CARE | 8 |
| LEARN | 7 |
| SHOP | 7 |

### Task 2 - Active Issues per User

I used LEFT JOIN to include users with no active issues.

| User | Active Issues |
|---|---:|
| Admin User | 3 |
| Lina Haddad | 9 |
| Omar Saleh | 9 |
| Sara Nasser | 6 |

### Task 3 - Transaction Rollback

I tested a transaction on issue 2.

- Original status: open
- Updated status: closed
- After ROLLBACK: open

The rollback successfully restored the original status.

### Task 4 - Project Issues Endpoint

I implemented GET /api/projects/{project_id}/issues.

Results using a fresh database:

- Project 1 returned 20 issues with HTTP 200.
- Project 99 returned HTTP 404.
- OpenAPI reported 15 operations.
- The routers remained independent of SQLAlchemy.

### Task 5 - Prevent Editing Closed Issues

I modified the update_issue service function.

- Issue 13 (closed): HTTP 422.
- Issue 2 (open): HTTP 200.
- The closed issue remained unchanged.

All five Show It tasks passed.

---

# Individual Portfolio - Week 04

## 1. Web Interface Development

I developed the web interface for DevInsight AI Lite using
FastAPI, Jinja2, Bootstrap and JavaScript.

I worked individually on all four development slices.

## 2. Contributions

### Slice A - Application Frame

- Configured Jinja2 templates and static files.
- Implemented shared navigation and error handling.
- [Merged Pull Request #39](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/39)

### Slice B - Dashboard

- Implemented live statistics and dynamic charts.
- Added project filtering using the Fetch API.
- [Merged Pull Request #41](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/41)

### Slice C - Issue Pages

- Implemented issue filtering, searching and pagination.
- Added status transitions and comments.
- [Merged Pull Request #43](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/43)

### Slice D - Forms and Projects

- Implemented issue creation, editing and deletion.
- Added form validation and project management.
- [Merged Pull Request #45](https://github.com/Ounalietan/DevInsight-AI-Lite/pull/45)

## 3. Testing and Verification

I tested the application using Google Chrome and DevTools.

- Verified dashboard statistics and filtering.
- Tested issue creation, editing and deletion.
- Verified comment persistence after refreshing.
- Tested client-side and server-side validation.
- Verified duplicate project key rejection.
- Tested the custom 404 error page.
- Tested the dashboard at a width of 390 pixels.

## 4. Clean Clone Test

I created a fresh clone of the repository and installed
the dependencies in a separate virtual environment.

- 4 users, 3 projects and 60 issues were initialized.
- All 14 template and static files were present.
- All seven tested pages returned HTTP 200.
- Successful issue creation returned HTTP 303.
- The final issue count was 61.

## 5. Usability Gap

### Observation

After creating an issue and changing its status, the
original creation success message remained visible.

### Suggested Improvement

Remove the success message parameter from the URL after
displaying it, so refreshing the page does not display
an outdated notification.

## 6. Mobile View

Dashboard tested at a viewport width of 390 pixels.

![Mobile Dashboard](../screenshots/week4-dashboard-mobile.png)