User management API provides endpoints to create, read, update, and delete users.

What it does
This application exposes a REST API built with FastAPI for managing user accounts in memory. Automated testing runs on every push using GitHub Actions with code coverage enforcement.

API endpoints
- POST /users/ to create a user account.
- GET /users/ to list all user records.
- GET /users/{id} to retrieve a user by identifier.
- PUT /users/{id} to update existing user data.
- DELETE /users/{id} to remove a user record.

Tech stack
- Python
- FastAPI
- Uvicorn
- Pytest
- GitHub Actions

How to run tests locally
1. Install dependencies using pip install -r requirements.txt.
2. Run pytest --cov=src tests/ to execute test suites and check code coverage.

![CI Pipeline](ci_pipeline.png)

