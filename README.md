# Warex.ai QA Automation Project
This repository contains the automated test suite for the **Warex.ai** platform. The project is designed to verify critical user journeys including Public Navigation, User Acquisition, and Authentication.
It utilizes **Selenium WebDriver** with **Python** and **Pytest**, following the **Page Object Model (POM)** design pattern for maintainability and scalability.

## Project Structure
```text
warex-qa-automation/
├── pages/                  # Page Objects (UI Logic & Locators)
│   ├── base_page.py        # Base wrapper for Selenium interactions
│   ├── home_page.py        # Homepage actions
│   ├── login_page.py       # Login page actions (handles dynamic inputs)
│   └── signup_modal.py     # Signup modal interactions
├── tests/                  # Test Scripts
│   ├── conftest.py         # Pytest fixtures (Driver Setup/Teardown)
│   ├── test_auth_flow.py   # Signup modal & navigation tests
│   ├── test_home_public.py # Public UI & Region Slider tests
│   └── test_login.py       # Login functionality tests
├── config.py               # Environment configuration loader
├── TEST_CASES.md           # Manual Test Cases (20+ scenarios)
├── TEST_STRATEGY.md        # Test Strategy & Approach Document
└── requirements.txt        # Python dependencies
```

## Prerequisites
  * **Python 3.8** or higher
  * **Google Chrome** browser installed

## Setup & Installation
1.  **Clone the repository**:
    ```bash
    git clone https://github.com/BobbyHunter/warex-qa-automation.git
    cd warex-qa-automation
    ```
2.  **Create a Virtual Environment** 
      * **Windows:**
        ```bash
        python -m venv venv
        venv\Scripts\activate
        ```
      * **Mac/Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
3.  **Install Dependencies**
    Install all required packages (Selenium, Pytest, Webdriver-Manager) using pip:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration
This project uses environment variables to manage sensitive credentials.
1.  **Create a `.env` file** in the project root directory (same level as `requirements.txt`).
2.  Add your test account credentials to the `.env` file following the format below:

    ```ini
    # .env
    VALID_EMAIL=your_registered_email@example.com
    VALID_PASSWORD=your_valid_password
    BASE_URL=https://warex.ai
    ```
**Note:** The `.env` file is git-ignored to prevent leaking credentials.

## Running the Tests
**1. Run All Tests**
Execute the entire suite:
```bash
pytest
```
**2. Run with Verbose Output**
To see the execution details of each test case:
```bash
pytest -v
```
**3. Run Specific Test File**
Example: Running only the Login tests:
```bash
pytest tests/test_login.py
```
