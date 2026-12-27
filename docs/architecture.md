# System Architecture

## DevInsight AI Lite

The application uses a layered architecture within a single
FastAPI web service. Each layer has a specific responsibility
to simplify development, testing and maintenance.

```mermaid
flowchart TB
    browser["Browser: HTML, Bootstrap, JavaScript"]
    client["External Applications"]

    subgraph service["FastAPI Web Service"]
        pages["Page Routes - Jinja2 Templates"]
        api["REST API Routes"]
        schemas["Pydantic Data Validation"]
        services["Business Logic Services"]
        ml["ML Module - Classification and Similarity"]
        models["SQLAlchemy Models"]
    end

    db[("SQLite Local / PostgreSQL Online")]
    model[["Trained Model File"]]

    browser --> pages
    browser --> api
    client --> api
    pages --> schemas
    api --> schemas
    schemas --> services
    services --> ml
    services --> models
    models --> db
    ml --> model
```

## Component Responsibilities

| Component | Responsible For | Must Not Handle |
|---|---|---|
| Browser | User interface and interactions | Direct database access |
| External Applications | Sending API requests | Internal database operations |
| Page Routes | HTTP requests and HTML templates | SQL queries and ML algorithms |
| REST API Routes | API requests and responses | Direct database queries |
| Schemas | Data validation and input constraints | Database operations and HTTP handling |
| Services | Business rules and application logic | HTML rendering and HTTP handling |
| Models | Database tables and relationships | Business rules and HTTP requests |
| ML Module | Text classification and similarity | HTTP requests and database access |
| Database | Persistent data storage | User interface rendering |
| Trained Model File | Storing trained model parameters | Application request handling |

## Offline and Online Processing

The machine learning model is trained locally on a developer's
computer. The trained model is saved as a file and loaded
when the web service starts.

This approach reduces server resource requirements and allows
the application to run without a dedicated GPU.

## Key Architecture Decisions

| Decision | Reason | Limitation |
|---|---|---|
| Single FastAPI service | Simple development and deployment | All components scale together |
| Server-rendered pages with JavaScript | Reduces frontend complexity | Less interactive than a full single-page application |
| TF-IDF and Logistic Regression | Fast CPU training and easy interpretation | Limited understanding of semantic meaning |
| Signed token in an HttpOnly cookie | Supports authentication for pages and API | Logout cannot invalidate other copies of the token automatically 
| Nullable assignee | Allows issues to be reported before assignment | Some issues may remain unassigned |
| Separate predicted category | Allows comparison between model predictions and user decisions | Requires additional storage ||
## Input Validation Workflow

When a user submits an issue, the system validates
the input before storing it in the database.

For example, if a user enters "abc" as an issue title:

1. The browser sends the submitted data to FastAPI.
2. The Pydantic schema validates the title length.
3. The title is rejected because it contains fewer than five characters.
4. The system displays a validation error and preserves the entered data.
5. No invalid issue is saved in the database.
## Use Case Diagram

```mermaid
flowchart LR
    Member[Member]
    Admin[Administrator]
    Client[API Client]

    subgraph System["DevInsight AI Lite"]
        UC1([Register and Login])
        UC2([Report Issue])
        UC3([Edit Issue])
        UC4([Update Issue Status])
        UC5([Filter Issues])
        UC6([Search Issues])
        UC7([Add Comments])
        UC8([Manage Projects and Delete Issues])
        UC9([View Dashboard])
        UC10([Get Category Suggestions])
        UC11([Find Similar Issues])
        UC12([Manage Duplicates])
        UC13([Access REST API])
    end

    Member --- UC1
    Member --- UC2
    Member --- UC3
    Member --- UC4
    Member --- UC5
    Member --- UC6
    Member --- UC7
    Member --- UC9
    Member --- UC10
    Member --- UC11
    Member --- UC12

    Admin --- UC1
    Admin --- UC8
    Admin --- UC9

    Client --- UC13
```

Administrators also have all member permissions.
API clients can access system features according to
their authorization level.