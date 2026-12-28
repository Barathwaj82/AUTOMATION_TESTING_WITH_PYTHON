# API Automation Testing

## About
This project performs REST API automation testing using Python, Requests, and Pytest. It validates different HTTP methods and verifies API response status codes.

API Used: https://jsonplaceholder.typicode.com/

## Technologies Used
- Python
- Requests
- Pytest
- REST API
- JSON

## API Test Scenarios

- **POST:** Create a new post.
- **GET:** Retrieve post details.
- **PUT:** Update an existing post.
- **DELETE:** Delete a post.

## Features
- Automated API testing.
- Parameterized test cases using Pytest.
- Multiple test data inputs.
- JSON request body handling.
- HTTP status code validation.
- Reusable API testing methods.

## Installation

Install the required libraries:

```bash
pip install requests pytest
```

## Run Tests

Execute all API test cases:

```bash
pytest API_AUTOMATION_TESTING.py -v
```

## Test Data

Multiple test inputs are maintained using Python lists and dictionaries.

Pytest parameterization is used to execute test cases with different inputs.

## Author

Barath waj P

Python | API Testing | Requests | Pytest
