# Task 5 – Structured Tool Calling & Function Execution

## 1. Project Overview

For Task 5, I extended the OpsFlo Intelligent Maintenance Agent by adding an AI-powered tool-calling system.

The main purpose of this task is to allow an AI model to understand a user's request, identify which function is required, and execute that function with the correct input values.

Instead of manually selecting and calling functions, I integrated Google's Gemini API so that the model can decide which maintenance tool should be used.

I implemented three tools for common maintenance-related operations: calculating downtime costs, estimating repair costs, and generating maintenance summaries.

This task helped me understand how an AI model can interact with Python functions and how structured tool execution works in a real application.

## 2. Objective

The main objectives of this task are:

- Define at least three Python functions as tools.
- Integrate an LLM that supports function calling.
- Allow the model to select the appropriate tool based on the user's request.
- Receive structured arguments from the model.
- Validate the arguments before executing a function.
- Execute the selected function programmatically.
- Return the result to the AI model for a final response.
- Maintain logs of model decisions, tool arguments, execution results, and final responses.

## 3. Tools Implemented

I implemented three maintenance-related tools.

### 3.1 Calculate Downtime Cost

**Function name:** `calculate_downtime()`

This function calculates the financial loss caused by machine downtime.

It accepts two input values:

- `hours`: Number of hours the machine was unavailable.
- `cost_per_hour`: Estimated financial loss for each hour.

**Formula:**

```text
Total Downtime Cost = Hours × Cost Per Hour
```

**Example:**

```python
calculate_downtime(5, 1000)
```

**Output:**

```json
{
    "tool": "calculate_downtime",
    "hours": 5,
    "cost_per_hour": 1000,
    "total_downtime_cost": 5000
}
```

### 3.2 Estimate Repair Cost

**Function name:** `estimate_repair_cost()`

This function calculates the estimated total repair cost by adding the parts cost and labor cost.

It accepts two input values:

- `parts_cost`: Cost of replacement parts.
- `labor_cost`: Cost of technician work.

**Formula:**

```text
Total Repair Cost = Parts Cost + Labor Cost
```

**Example:**

```python
estimate_repair_cost(2500, 1500)
```

**Output:**

```json
{
    "tool": "estimate_repair_cost",
    "parts_cost": 2500,
    "labor_cost": 1500,
    "total_repair_cost": 4000
}
```

### 3.3 Generate Maintenance Summary

**Function name:** `generate_summary()`

This function generates a short summary from a maintenance report.

It accepts:

- `report_text`: The maintenance report provided by the user.

The function extracts the first two sentences to create a simple summary.

**Example:**

```python
generate_summary(
    "Machine stopped due to motor failure. Technician inspected the motor. Replacement is required."
)
```

**Output:**

```json
{
    "tool": "generate_summary",
    "original_length": 99,
    "summary": "Machine stopped due to motor failure. Technician inspected the motor."
}
```

*Note: The original length shown here is illustrative; the actual value depends on the exact input text.*

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | AI model and function calling |
| Google Gen AI SDK | Connecting Python with Gemini |
| Pydantic | Validating tool arguments |
| JSON | Structured tool inputs and outputs |
| Python Logging | Recording model decisions and tool execution |
| Unittest | Testing the implemented tools |
| python-dotenv | Loading API credentials securely |

## 5. Project Structure

Task 5 is maintained in a separate folder so that the existing Task 1 implementation remains unchanged.

```text
OpsFlo_Maitenance_Agent/
│
├── app/
│   │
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
├── .env
├── .env.example
├── .gitignore
├── maintenance.db
└── README.md
```

### Important files

- `agent.py`: Connects to Gemini, handles tool selection, validates arguments, executes tools, and prepares the final response.
- `tools.py`: Contains the three Python functions.
- `schemas.py`: Defines strict validation rules using Pydantic.
- `test_tools.py`: Contains automated tests for the maintenance tools.

## 6. How Tool Calling Works

The application follows this workflow:

1. The user enters a maintenance-related request.
2. The request is sent to the Gemini model.
3. Gemini understands the request and selects the appropriate tool.
4. The model returns the tool name and structured arguments.
5. The application checks whether the selected tool is supported.
6. Pydantic validates the received arguments.
7. If validation succeeds, the corresponding Python function is executed.
8. The tool result is sent back to Gemini.
9. Gemini generates the final response for the user.
10. The model decision, arguments, execution result, and final response are recorded in the log file.

## 7. Structured Argument Validation

I used Pydantic to validate the arguments received from the AI model before executing any function.

The validation system checks:

- Whether the required arguments are present.
- Whether the values have the expected data types.
- Whether numeric values are non-negative.
- Whether unexpected arguments are provided.
- Whether the maintenance report is within the permitted length.

I also configured the schemas to reject additional fields using `extra="forbid"` and enabled strict validation.

This helps prevent invalid or unexpected inputs from reaching the Python functions.

## 8. Gemini API Integration

I integrated Google's Gemini API using the Google Gen AI Python SDK.

The API key is stored in a `.env` file instead of being directly written into the Python source code.

The application loads the API key using `python-dotenv`.

The Gemini model receives the user's request and the available function declarations. Based on the request, it can return a function call with structured arguments.

The Python application then executes the selected function and sends its result back to the model.

## 9. Logging

Logging is used to track the tool-calling process.

The application records important information such as:

- User request.
- Model's selected tool.
- Arguments returned by the model.
- Validation and execution results.
- Final response.

The log file used for Task 5 is:

```text
logs/tool_calling.log
```

This makes it easier to understand how the model selected and executed a tool and helps with debugging.

## 10. How to Run Task 5

### Step 1: Open the project folder

Open PowerShell inside the project directory.

### Step 2: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install the required packages

```powershell
python -m pip install google-genai python-dotenv pydantic
```

### Step 4: Configure the API key

Create a `.env` file in the project root directory and add:

```text
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=your_available_gemini_model
```

Replace the example values with your own API key and the Gemini model configured in `agent.py`.

Do not share the actual API key or upload the `.env` file to GitHub.

### Step 5: Run Task 5

```powershell
python -m app.task5.agent
```

Enter a maintenance-related request when prompted.

## 11. Sample Execution

### Example 1: Downtime Calculation

**User input:**

```text
Calculate downtime cost for 5 hours with a cost per hour of 1000.
```

**Selected tool:**

```text
calculate_downtime
```

**Tool arguments:**

```json
{
    "hours": 5,
    "cost_per_hour": 1000
}
```

**Tool result:**

```json
{
    "total_downtime_cost": 5000
}
```

**Final response:**

```text
The total downtime cost is $5,000.
```

### Example 2: Repair Cost Estimation

**User input:**

```text
Estimate repair cost with parts cost of 2500 and labor cost of 1500.
```

**Selected tool:**

```text
estimate_repair_cost
```

**Tool arguments:**

```json
{
    "parts_cost": 2500,
    "labor_cost": 1500
}
```

**Tool result:**

```json
{
    "total_repair_cost": 4000
}
```

**Final response:**

```text
The estimated repair cost is $4,000.
```

### Example 3: Maintenance Summary

**User input:**

```text
Generate a summary of this maintenance report: The machine stopped working due to motor failure. The technician inspected the motor. The motor needs replacement. Production is currently affected.
```

**Selected tool:**

```text
generate_summary
```

**Tool result:**

```text
The machine stopped working due to motor failure.
The technician inspected the motor.
```

The model then generates a final response using the tool result.

## 12. Testing

I created automated unit tests to verify the functionality of the three tools.

The tests cover:

- Correct downtime cost calculation.
- Rejection of negative downtime values.
- Correct repair cost calculation.
- Rejection of negative repair costs.
- Maintenance summary generation.
- Rejection of empty summary input.

To run the tests:

```powershell
python -m unittest app.task5.test_tools -v
```

The six tool tests passed successfully.

The combined Task 1 and Task 5 test command is:

```powershell
python -m unittest discover -s app -p "test*.py" -v
```

The combined test run completed successfully with seven tests passing.

## 13. Security and Validation

Some precautions were taken while developing this task:

- The Gemini API key is stored in an environment file.
- The `.env` file should be excluded from Git using `.gitignore`.
- Tool arguments are validated before execution.
- Unexpected tool names are rejected.
- Negative numeric values are not accepted.
- Empty or excessively long maintenance reports are rejected.

These checks help make tool execution more reliable.

## 14. Conclusion

Through this task, I extended the OpsFlo project with an AI-powered structured tool-calling system.

I integrated the Gemini API, implemented three maintenance-related Python tools, and used Pydantic to validate the arguments received from the model.

The application can understand a user's request, select the appropriate tool, execute the function, and return a meaningful response.

I also implemented logging and automated testing to verify the functionality.

This task helped me gain practical experience with LLM integration, function calling, structured data, input validation, API integration, and Python application development.