Automated testing CI runs unit tests automatically on every code push using GitHub Actions.

What it does
This project provides a Python calculator module with test suites. It runs continuous integration checks to verify code correctness before merge.

Pipeline stages
- Checkout code from the repository.
- Set up Python environment version 3.10.
- Install pytest dependency.
- Execute unit test suite.

Tech stack
- Python
- Pytest
- GitHub Actions

How to run tests locally
1. Install pytest using pip install pytest.
2. Run pytest tests/ in your terminal.

CI Pipeline Status
![CI Pipeline](images/ci_pipeline.png)
