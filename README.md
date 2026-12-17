# SauceDemo UI Automation Framework
[![CI](https://github.com/smile-rus1/automatation_ui/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/smile-rus1/automatation_ui/actions/workflows/ci.yml)

A UI test automation framework built with Python, Pytest, and Playwright. The project demonstrates a scalable test architecture using Page Object Model, Page Factory, reusable components, Docker containerization, Allure reporting, and GitHub Actions CI.

## Allure Report

**[View Allure Test Report](https://smile-rus1.github.io/automatation_ui/)**
![Allure Dashboard](docs/images/allure-dashboard.png)

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Pytest | Test framework |
| Playwright | Browser automation |
| Allure | Test reporting and visualization |
| Page Object Model | Page-level abstraction |
| Page Factory | Centralized page object creation |
| Components | Reusable UI elements and business logic |
| Faker | Test data generation |
| Docker | Containerization |
| Docker Compose | Container orchestration |
| GitHub Actions | CI automation |

## Project Architecture

```mermaid
flowchart TD
    A[Tests] --> B[Fixtures]
    B --> C[Page Factory]
    C --> D[Pages / POM]
    D --> E[Components]
    E --> F[Playwright]

    F --> G[Application]

    A --> H[Allure Reporting]
```

The framework follows a layered architecture that separates test scenarios, page objects, reusable components, and test infrastructure.

```text
automatation_ui/
│
├── .github/
│   └── workflows/
│       └── ci.yml                 # GitHub Actions CI workflow
│
├── components/                    # Reusable UI components
│   ├── product/
|   |  └── product.py
│   └── cart_item/
│      └── cart_item.py
│
├── fixtures/                     # Pytest fixtures
│   ├── auth.py                    # Authentication fixtures
│   ├── data.py                    # Test data fixtures
│   └── pages.py                   # Page object fixtures
│
├── page_factory/                  # Page Factory implementation
│   ├── button.py                  
|   ├── component.py               # base component
|   ├── div.py                     
|   ├── h.py                       
|   ├── img.py                     
|   ├── input.py
|   ├── link.py
|   ├── navbar.py
|   ├── select.py
|   └── title.py
|
├── pages/                         # Page Object Model
│   ├── base_page.py               # Base page functionality
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│   
│
├── tests/                         # Automated test scenarios
│   ├── test_auth.py
│   ├── test_cart.py
|   ├── test_order.py
│   └── test_invenroty_products.py
│
├── artifacts/                     # Test execution artifacts
│   └── runs/
│       └── <run_id>/
│           ├── allure-results/
│           └── allure-report/
│
├── .dockerignore
├── .gitignore
├── Dockerfile                     # Docker image configuration
├── docker-compose.yml             # Docker services configuration
├── docker-entrypoint.sh           # Test execution and report generation
├── conftest.py                    # Global pytest configuration
├── pytest.ini                     # Pytest configuration and markers
├── requirements.txt               # Python dependencies
└── settings.py                    # Environment configuration
```

### Main Components

**1. Tests (`tests/`)**

Contains automated test scenarios grouped by application functionality.

Tests are responsible for:
- Verifying application behavior.
- Checking business requirements.
- Validating UI interactions and application responses.
- Organizing test execution using Pytest markers.
- Integrating Allure metadata such as features, stories, and severity levels.

**2. Pages (`pages/`) — Page Object Model**

Contains page objects representing individual application pages.

Each page encapsulates its locators and page-specific interactions.

`BasePage` provides common functionality shared across page objects, reducing code duplication and keeping page implementations consistent.

**3. Page Factory (`page_factory/`)**

Responsible for centralized page object creation.

Instead of manually instantiating page objects throughout the tests, the factory provides a unified mechanism for accessing application pages.

This makes the framework easier to maintain and extend.

**4. Components (`components/`)**

Contains reusable UI components and their associated business logic.

This is where most component-level interactions and validations are implemented.

For example:
- Product components.
- Cart item components.
- Buttons, inputs, titles, and other reusable UI elements.
- Component-specific actions and assertions.

This approach allows page objects to be composed of smaller reusable elements instead of duplicating the same logic across multiple pages.

**5. Fixtures (`fixtures/`)**

Contains reusable Pytest fixtures responsible for test preparation and dependency management.

The fixtures are separated by responsibility:
- `auth.py` — authentication and authorized user setup.
- `data.py` — test data preparation.
- `pages.py` — page object initialization.

The root `conftest.py` registers these fixture modules and makes their fixtures available throughout the test suite.

**6. Configuration**

- `settings.py` — loads environment variables using `python-dotenv`.
- `pytest.ini` — defines Pytest configuration, test markers, and execution settings.
- `requirements.txt` — contains project dependencies.

## Docker

The project supports containerized test execution using Docker and Docker Compose.

The Docker setup includes:

- **Dockerfile** — builds the test execution image, installs Python dependencies, Playwright browsers, system dependencies, and Allure CLI.
- **docker-compose.yml** — defines services for running automated tests and serving generated Allure reports.
- **docker-entrypoint.sh** — creates a unique directory for each test run, executes Pytest, generates an Allure HTML report, and preserves the original test exit code.

Test results and reports are stored in the `artifacts/` directory, which is mounted as a Docker volume. This allows artifacts to remain available on the host machine after the test container exits.

## Getting Started

### Prerequisites

Make sure you have installed:

- Git
- Docker
- Docker Compose (Docker Compose V2)

### 1. Clone the repository

```bash
git clone https://github.com/smile-rus1/automatation_ui.git

cd automatation_ui
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
URL=https://www.saucedemo.com/
LOGIN=
PASSWORD=
INCORRECT_PASSWORD=
LOCKED_USER=
```

You can take credentials from saucedemo

The `.env` file is used for local configuration and is not included in the Docker image.

## Running Tests with Docker Compose

### 1. Build the Docker image and execute tests

```bash
docker compose --profile test run --build --rm tests
```

This command:

1. Builds the Docker image using the Dockerfile.
2. Creates a test container.
3. Executes the test suite through `docker-entrypoint.sh`.
4. Generates Allure test results.
5. Generates an HTML report.
6. Removes the test container after execution.

Test results and reports remain available in the local `artifacts/` directory.

### 2. Run a specific test group

The framework supports Pytest markers for selective test execution.

For example:

```bash
docker compose --profile test run --build --rm tests -m auth
```

Other available markers include:

```bash
-m auth
-m cart
-m inventory
-m order
-m regression
```

### 3. View the Allure report

After test execution, start the report service:

```bash
docker compose --profile report up -d
```

Open the following address in your browser:

```text
http://localhost:8080/
```

Each execution generates its own report directory:

```text
artifacts/
└── runs/
    └── <run_id>/
        ├── allure-results/
        └── allure-report/
            └── index.html
```

To access a specific report, navigate to:

```text
http://localhost:8080/runs/<run_id>/allure-report/
```

The `<run_id>` is printed in the test execution logs.

To stop the report service:

```bash
docker compose --profile report down
```

## Allure Reporting

Allure is integrated with Pytest to provide detailed and structured test execution reports.

The framework uses Allure annotations to organize test scenarios and provide additional context.

Reporting features include:

- Test execution status.
- Features and stories.
- Severity levels.
- Test steps.
- Execution details and failure information.
- Screenshots and other test artifacts when attached.

Every test execution produces a separate `allure-results` directory and a corresponding HTML report.

**[Open the published Allure Report](https://smile-rus1.github.io/automatation_ui/)**

## Continuous Integration (CI)

GitHub Actions is used to automate test execution.

The workflow is located in:

```text
.github/workflows/tests.yml
```

The CI pipeline provides:

- Automated test execution on repository updates.
- Pull request test validation.
- Scheduled regression test execution.
- Manual workflow execution with test suite selection.
- Allure report generation.
- Uploading test artifacts.
- Publishing the Allure report to GitHub Pages.

The pipeline helps detect regressions automatically and keeps test execution results available for review.

You can find workflow execution history in the repository's **Actions** tab.

**[GitHub Actions](https://github.com/smile-rus1/automatation_ui/actions)**

## Goals of the Project

The main goal of this project is to demonstrate practical UI automation engineering practices:

- Building a maintainable automation framework.
- Applying Page Object Model and Page Factory patterns.
- Creating reusable UI components.
- Separating test scenarios from application interaction logic.
- Managing test data and fixtures.
- Integrating Allure reporting.
- Running automated tests inside Docker containers.
- Automating test execution using GitHub Actions.

---

**Application under test:** [SauceDemo](https://www.saucedemo.com/)

**Repository:** [automatation_ui](https://github.com/smile-rus1/automatation_ui)
