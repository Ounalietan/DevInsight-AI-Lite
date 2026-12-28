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