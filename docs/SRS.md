# Software Requirements Specification (SRS)

## DevInsight AI Lite

- Student Name: Oun Alietan
- GitHub Username: ounalietan
- Version: 1.0

## 1. Purpose and Scope

DevInsight AI Lite is a web-based application designed to help
software development teams manage and track software issues
in one centralized system.

The system allows users to report issues, track their progress,
search existing reports and view statistics.

Machine learning will be used to suggest issue categories
and identify potentially duplicate reports. Users will
make the final decisions.

### Out of Scope

- Email notifications.
- File attachments.
- Integration with external tools.
- Paid AI services.

## 2. Users

| User | Responsibilities |
|---|---|
| Member | Reports issues, adds comments and manages assigned issues. |
| Administrator | Performs member actions, creates projects and deletes issues. |
| API Client | Reads and modifies issue records through the REST API. |
## 3. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-1 | Allow users to register and log in using an email address and password. | Must |
| FR-2 | Allow authenticated users to create issues with a project, title, description, category and priority. | Must |
| FR-3 | Allow the reporter, assigned user or administrator to edit an issue. | Must |
| FR-4 | Support Open, In Progress, Resolved and Closed statuses and reject invalid status transitions. | Must |
| FR-5 | Display paginated issues with filters for project, status, category and priority. | Must |
| FR-6 | Allow users to search for keywords in issue titles and descriptions. | Must |
| FR-7 | Allow authenticated users to add comments to issues. | Should |
| FR-8 | Allow administrators to create projects and delete issues. | Must |
| FR-9 | Display statistics by status, category and priority for one project or all projects. | Must |
| FR-10 | Suggest an issue category and confidence score while the user types a report. | Must |
| FR-11 | Display similar existing issues when creating or viewing an issue. | Must |
| FR-12 | Identify potential duplicate issues and allow users to close an issue as a duplicate of another. | Should |
| FR-13 | Provide all system functionality through a documented REST API. | Must |
## 4. Non-Functional Requirements

| ID | Quality | Requirement | Verification Method |
|---|---|---|---|
| NFR-1 | Performance | The issue list must respond in less than 500 ms with 5,000 issues on a standard laptop. | Performance testing |
| NFR-2 | Performance | Category predictions must take less than 200 ms of server processing time. | Response time testing |
| NFR-3 | Security | User passwords must be stored as salted Argon2 hashes. | Code review and testing |
| NFR-4 | Security | The repository must not contain passwords, API keys or other secrets. | Review Git history and .gitignore |
| NFR-5 | Security | All data modifications must require authentication and authorization. | Automated access control tests |
| NFR-6 | Reliability | The application must continue working without AI suggestions if the model file is missing. | Missing model test |
| NFR-7 | Maintainability | Automated tests must cover at least 80% of application code. | CI coverage report |
| NFR-8 | Portability | Switching between SQLite and PostgreSQL must require configuration changes only. | Test both databases |
| NFR-9 | Usability | All main operations must support keyboard navigation and all input fields must have labels. | Manual usability testing |
| NFR-10 | Cost | The system must use free tools and hosting without requiring a GPU or paid APIs. | Review tools and hosting |
| NFR-11 | Model Quality | The classification model must achieve a Macro F1 score of at least 0.65 on unseen data and clearly outperform the baseline. | Model evaluation report |
## 5. Constraints and Assumptions

- The application will use FastAPI to serve both web pages and REST API endpoints.
- SQLite will be used during development and PostgreSQL during deployment.
- Training datasets must not contain sensitive or personal information.
- The machine learning model will be trained locally and loaded by the server for predictions.
- Free hosting services may cause delays after periods of inactivity.

## 6. Data

The system will store and manage the following entities:

- Users
- Projects
- Issues
- Comments

The relationships between these entities are described
in the [Entity Relationship Diagram](erd.md).

## 7. Requirements Mapping

| Planned Feature | Requirement ID |
|---|---|
| User registration and authentication | FR-1 |
| Issue creation | FR-2 |
| Issue editing and permissions | FR-3 |
| Issue status management | FR-4 |
| Issue listing and filtering | FR-5 |
| Keyword search | FR-6 |
| Comments management | FR-7 |
| Administrative operations | FR-8 |
| Statistics dashboard | FR-9 |
| AI category prediction | FR-10 |
| Similar issue detection | FR-11 |
| Duplicate issue management | FR-12 |
| REST API integration | FR-13 |