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