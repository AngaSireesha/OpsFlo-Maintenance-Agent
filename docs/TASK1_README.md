# Task 1 – Intelligent Maintenance Agent

## 1. Project Overview

The Intelligent Maintenance Agent is a Python-based application developed to make the process of handling machine maintenance complaints easier.

In industries, machines may stop working or develop problems during production. When this happens, maintenance teams need to understand the issue and decide how urgently it should be fixed.

I developed this application to simplify that process. The user can enter a maintenance complaint in normal English, and the application analyzes the complaint, identifies the possible issue type, assigns a priority level, and saves the result in an SQLite database.

The main idea is to reduce the manual effort involved in organizing maintenance complaints.

## 2. Objective

The main objective of this project is to create a simple maintenance complaint management system that can:

- Accept maintenance complaints from users.
- Identify the type of issue.
- Assign a priority level.
- Generate a structured JSON result.
- Store maintenance reports in a database.
- Allow users to view previously saved reports.

## 3. Features

### 3.1 Complaint Input

The application accepts maintenance complaints as normal text.

For example:

`Motor is overheating`

### 3.2 Issue Classification

Based on the complaint, the application identifies the possible issue category.

The supported categories are:

- Electrical
- Mechanical
- Sensor
- Unknown

### 3.3 Priority Assignment

The application assigns a priority level based on the complaint.

The available priority levels are:

- High
- Medium
- Low

### 3.4 JSON Output

After processing the complaint, the application generates a structured JSON response containing the complaint, issue type, and priority.

### 3.5 Database Storage

The generated maintenance report is stored in an SQLite database. This helps maintain a record of complaints for future reference.

### 3.6 View Maintenance Reports

A separate Python file allows users to view the maintenance reports stored in the database.

### 3.7 Logging and Error Handling

The application uses logging to record important activities and errors. This makes it easier to understand what happens during execution and troubleshoot problems.

## 4. How the Application Works

The application follows a simple workflow:

1. The user enters a maintenance complaint.
2. The application validates the complaint.
3. The complaint is analyzed to identify the issue type.
4. A priority level is assigned.
5. A structured JSON result is generated.
6. The report is saved in the SQLite database.
7. The user can view the saved reports separately.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| SQLite | Storing maintenance reports |
| JSON | Representing structured output |
| Logging | Recording application activities and errors |
| Unittest | Testing application functionality |

## 6. Project Structure

The following files are related to Task 1:

```text
OpsFlo_Maitenance_Agent/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── view_reports.py
│   └── test_database.py
│
├── docs/
│   └── TASK1_README.md
│
├── logs/
│   └── maintenance.log
│
├── maintenance.db
├── .gitignore
└── README.md
```

**Note:** Task 5 is maintained separately inside the `app/task5/` folder. It does not change the Task 1 implementation.

## 7. How to Run the Application

### Step 1: Open the project folder

Open the project folder in PowerShell or the terminal.

### Step 2: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Run the application

```powershell
python app/main.py
```

### Step 4: View saved maintenance reports

```powershell
python app/view_reports.py
```

## 8. Sample Execution

**Input:**

```text
motor is over heating
```

**Output:**

```json
{
    "complaint": "motor is over heating",
    "issue_type": "Mechanical",
    "priority": "Low"
}
```

The application then displays:

```text
Report saved successfully!
```

This confirms that the complaint was processed and the report was saved successfully.

## 9. Database Management

SQLite is used to store the maintenance reports.

Whenever a complaint is processed successfully, the application saves the relevant information in the database.

The saved reports can be retrieved later using:

```powershell
python app/view_reports.py
```

This makes it easier to maintain and review previous maintenance complaints.

## 10. Testing

I tested the database functionality to check whether maintenance reports can be saved and retrieved correctly.

To run the Task 1 database test, use:

```powershell
python -m unittest app.test_database -v
```

The test verifies that a maintenance complaint can be saved and found in the database.

## 11. Limitations

Although the application performs the required maintenance complaint processing, it has some limitations:

- The issue classification is based on predefined rules.
- The application runs through a command-line interface.
- It does not provide a graphical user interface.
- The classification may not understand every possible way of describing a machine problem.

These limitations can be addressed in future versions.

## 12. Future Enhancements

Some improvements that can be added in the future are:

- Integrating an AI model for more flexible complaint classification.
- Developing a web-based user interface.
- Adding user authentication.
- Providing maintenance report filtering and searching.
- Using a larger database for industrial-scale applications.

## 13. Conclusion

Through this task, I developed a basic Intelligent Maintenance Agent using Python and SQLite.

The application accepts maintenance complaints, identifies the possible issue type, assigns a priority, generates structured output, and stores the reports in a database.

While developing this task, I gained practical experience with Python programming, database operations, JSON handling, logging, and unit testing.

This task also