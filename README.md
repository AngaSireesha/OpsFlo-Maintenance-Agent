# OpsFlo – Intelligent Maintenance Agent

## 1. Project Overview

OpsFlo is a Python-based maintenance complaint management application designed to make handling machine maintenance issues easier and more organized.

The project contains two separate implementations:

- **Task 1 – Intelligent Maintenance Agent:** Processes maintenance complaints, identifies issue types, assigns priority levels, and stores reports in an SQLite database.
- **Task 5 – Structured Tool Calling & Function Execution:** Uses Google's Gemini API to understand maintenance-related requests, select appropriate Python functions, validate their arguments, and return structured results.

Both tasks are maintained within the same project, but their implementations are kept separate to avoid affecting each other's functionality.

## 2. Project Objectives

The main objectives of this project are:

- Simplify the process of handling machine maintenance complaints.
- Identify maintenance issue categories and assign priority levels.
- Store maintenance reports for future reference.
- Use an AI model to select and execute appropriate Python functions.
- Validate tool arguments before execution.
- Maintain logs for monitoring and debugging.
- Test the implemented functionality using automated unit tests.

## 3. Features

### Task 1 – Intelligent Maintenance Agent

- Accepts maintenance complaints in normal English.
- Identifies issue types such as Electrical, Mechanical, Sensor, and Unknown.
- Assigns High, Medium, or Low priority.
- Generates structured JSON output.
- Stores maintenance reports using SQLite.
- Provides a separate option to view saved reports.
- Includes logging and error handling.

### Task 5 – Structured Tool Calling & Function Execution

- Integrates Google's Gemini API.
- Supports AI-based function selection.
- Implements three maintenance-related Python tools.
- Validates tool arguments using Pydantic.
- Rejects invalid arguments and unsupported tool names.
- Executes selected functions programmatically.
- Sends tool results back to the model for a final response.
- Logs model decisions, tool arguments, results, and responses.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database storage |
| Google Gemini API | AI-based function calling |
| Google Gen AI SDK | Gemini integration |
| Pydantic | Structured argument validation |
| JSON | Structured input and output |
| Logging | Application activity tracking |
| python-dotenv | Environment variable management |
| Unittest | Automated testing |

## 5. Project Structure

```text
OpsFlo_Maitenance_Agent/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── view_reports.py
│   ├── test_database.py
│   │
│   └── task5/
│       ├── __init__.py
│       ├── agent.py
│       ├── tools.py
│       ├── schemas.py
│       └── test_tools.py
│
├── docs/
│   ├── TASK1_README.md
│   └── TASK5_README.md
│
├── logs/
│   ├── maintenance.log
│   └── tool_calling.log
│
├── tests/
├── venv/
│
├── .env
├── .env.example
├── .gitignore
├── maintenance.db
└── README.md
```

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Open the project directory

```bash
cd OpsFlo_Maitenance_Agent
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install required packages

For Task 1, Python's standard library is sufficient.

For Task 5, install:

```bash
python -m pip install google-genai python-dotenv pydantic
```

## 7. Environment Configuration

Task 5 requires a Gemini API key.

Create a `.env` file in the project root directory:

```text
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=your_available_gemini_model
```

Replace the example values with your actual API key and the model configured in `app/task5/agent.py`.

A `.env.example` file is also provided as a template.

**Security note:** Never upload your actual `.env` file or expose your API key in public repositories.

## 8. Running the Application

Task 1 and Task 5 have separate entry points.

### Run Task 1

```bash
python app/main.py
```

To view saved maintenance reports:

```bash
python app/view_reports.py
```

### Run Task 5

```bash
python -m app.task5.agent
```

Enter a maintenance-related request when prompted.

## 9. Available Task 5 Tools

| Tool | Description |
|---|---|
| `calculate_downtime()` | Calculates the financial cost of machine downtime. |
| `estimate_repair_cost()` | Calculates the total estimated repair cost. |
| `generate_summary()` | Generates a short summary of a maintenance report. |

## 10. Testing

Run the Task 1 database test:

```bash
python -m unittest app.test_database -v
```

Run the Task 5 tool tests:

```bash
python -m unittest app.task5.test_tools -v
```

Run the combined tests:

```bash
python -m unittest discover -s app -p "test*.py" -v
```

**Testing result:** The combined test run completed successfully with seven tests passing.

## 11. Logging

The project maintains separate log files for the two tasks.

| Log file | Purpose |
|---|---|
| `logs/maintenance.log` | Records Task 1 application activities. |
| `logs/tool_calling.log` | Records Task 5 model decisions and tool execution details. |

These logs help track application behavior and identify errors.

## 12. Documentation

Detailed documentation for each task is available separately:

- [Task 1 – Intelligent Maintenance Agent](docs/TASK1_README.md)
- [Task 5 – Structured Tool Calling & Function Execution](docs/TASK5_README.md)

## 13. Current Limitations

- Task 1 uses predefined rules for complaint classification.
- The application currently uses a command-line interface.
- Task 5 requires an active internet connection and a valid Gemini API key.
- AI-generated tool arguments must pass validation before execution.

## 14. Future Enhancements

Possible improvements include:

- Developing a web-based user interface.
- Adding user authentication and role management.
- Integrating more maintenance-related tools.
- Improving complaint classification using AI.
- Adding maintenance analytics and report visualization.
- Supporting larger databases for industrial applications.

## 15. Conclusion

OpsFlo combines basic maintenance complaint management with AI-powered function execution.

Task 1 provides the foundation for processing and storing maintenance complaints, while Task 5 extends the project with Gemini-based structured tool calling.

By developing these two tasks separately within one project, I gained practical experience in Python development, database management, API integration, LLM function calling, input validation, logging, and automated testing.

The project demonstrates how Python applications can be extended with AI capabilities to support practical maintenance-related operations.