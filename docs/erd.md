# Entity Relationship Diagram (ERD)

## DevInsight AI Lite

The following diagram represents the database structure
and relationships between the main system entities.

```mermaid
erDiagram
    USERS ||--o{ ISSUES : reports
    USERS |o--o{ ISSUES : "is assigned"
    USERS ||--o{ COMMENTS : writes
    PROJECTS ||--o{ ISSUES : contains
    ISSUES ||--o{ COMMENTS : has
    ISSUES |o--o{ ISSUES : "is duplicate of"

    USERS {
        int id PK
        string full_name
        string email UK
        string password_hash
        string role
        datetime created_at
    }

    PROJECTS {
        int id PK
        string key UK
        string name
        text description
        datetime created_at
    }

    ISSUES {
        int id PK
        int project_id FK
        int reporter_id FK
        int assignee_id FK
        int duplicate_of_id FK
        string title
        text description
        string category
        string priority
        string status
        string predicted_category
        float prediction_confidence
        datetime created_at
        datetime updated_at
    }

    COMMENTS {
        int id PK
        int issue_id FK
        int author_id FK
        text body
        datetime created_at
    }
```

## Database Design Decisions

- Category, priority and status use text columns with CHECK constraints because their allowed values are limited and rarely change.
- The assignee_id field is nullable because a newly reported issue may not have an assigned user.
- The predicted_category field is stored separately from the selected category to evaluate model predictions.
- Deleting an issue automatically removes its related comments.
- Projects containing existing issues cannot be deleted to preserve issue history.