# TASK MANAGEMENT SYSTEM
### Python Programming Project 1 | Decode Labs Industrial Training Programme

## 1. Project Overview

The Task Management System is a command-line application developed in Python as part of the Decode Labs Industrial Training Programme.

The application enables users to create, retrieve, update and delete task records. It demonstrates foundational Python programming concepts, structured data representation and file-based data persistence.

## 2. Project Objectives

The project objectives are to:

- Develop an application that allows users to add and view tasks.
- Apply Python lists and the `append()` method to manage a collection of tasks.
- Use dictionaries to represent structured task records.
- Apply iteration and conditional logic to process user requests.
- Understand how structured data can be represented in Python.
- Introduce data persistence through JSON file storage.

## 3. Technologies and Development Environment

| Component | Technology |
|---|---|
| Programming language | Python |
| Development environment | Visual Studio Code |
| Data structures | Lists and dictionaries |
| Data persistence | JSON |
| Version control | Git |
| Source code hosting | GitHub |

## 4. Functional Requirements and Implemented Features

The application provides the following functionality:

### 4.1 Task Creation
Users can enter a task description. Each task is assigned an identifier, a default status of `Pending`, and a creation date.

### 4.2 Task Retrieval
Users can display all stored task records, including their identifiers, descriptions, statuses and creation dates.

### 4.3 Task Status Management
Users can select a task by its identifier and change its status from `Pending` to `Completed`. The updated record is saved to the JSON file.

### 4.4 Task Deletion
Users can remove a task by providing its identifier. The updated task list is saved to the JSON file.

### 4.5 Data Persistence
Task records are stored in `tasks.json`. The application loads existing records when it starts and saves changes after task creation, status updates and deletion.

## 5. Application Flowchart

The flowchart describes the main execution path and the operations available through the command-line menu.

```mermaid
flowchart TD
    A([Start Application]) --> B[Load Existing Tasks from JSON]
    B --> C[Display Main Menu]
    C --> D{User Selection}

    D -->|1. Add Task| E[Enter Task Description]
    E --> F{Description Valid?}
    F -->|No| G[Display Validation Message]
    G --> C
    F -->|Yes| H[Create Task Record]
    H --> I[Save Task List to JSON]
    I --> C

    D -->|2. View Tasks| J[Display Stored Tasks]
    J --> C

    D -->|3. Mark Completed| K[Enter Task ID]
    K --> L[Find Selected Task]
    L --> M{Task Found?}
    M -->|Yes| N[Update Status to Completed]
    N --> I
    M -->|No| O[Display Task Not Found]
    O --> C

    D -->|4. Delete Task| P[Enter Task ID]
    P --> Q[Find and Remove Selected Task]
    Q --> R{Task Found?}
    R -->|Yes| I
    R -->|No| S[Display Task Not Found]
    S --> C

    D -->|5. Exit| T([End Application])
```

## 6. Input–Process–Output (IPO) Model

The IPO model describes how the application receives information, processes it and produces results.

| Input | Process | Output |
|---|---|---|
| Task description | Validate input and create a task dictionary | Task added confirmation |
| Menu selection | Select the corresponding application operation | Requested operation is performed |
| View request | Iterate through the task list | Task records displayed |
| Task ID for completion | Locate the matching record and update its status | Updated task status |
| Task ID for deletion | Locate and remove the matching record | Deletion confirmation |
| Existing JSON file | Read and load stored task records | Previously saved tasks available |

## 7. Data Structure and Representation

The application uses a list of dictionaries to manage task records.

Each dictionary represents an individual task and contains the following attributes:

| Attribute | Description |
|---|---|
| `id` | Task identification number |
| `description` | User-provided task description |
| `status` | Current task status |
| `date_created` | Date the task was created |

The list represents the collection of task records, while each dictionary represents an individual record. This reflects the training material's introduction to structured records and the relationship between programming data structures and database concepts.

## 8. Python Programming Concepts Applied

- **Lists:** Organising and managing multiple task records.
- **Dictionaries:** Representing structured task information.
- **List methods:** Applying `append()` and `remove()`.
- **Loops:** Using `while` and `for` loops for application control and record processing.
- **Conditional statements:** Implementing decisions with `if`, `elif` and `else`.
- **Functions:** Structuring application execution through functions, including `main()`.
- **User input:** Collecting task descriptions and menu selections.
- **Date handling:** Recording task creation dates using the `datetime` module.
- **JSON processing:** Using `json.load()` and `json.dump()` to retrieve and store data.
- **File handling:** Checking file existence and reading and writing application data.
- **Application entry point:** Using `if __name__ == "__main__":`.

## 9. Application Execution

1. Install Python on the development machine.
2. Open the project directory in Visual Studio Code.
3. Open the integrated terminal.
4. Run the following command:

```bash
python todo.py
```

5. Follow the command-line menu to perform the available operations.

## 10. Data Persistence and Storage

The application uses JSON-based file storage to maintain task records beyond the execution period of the program.

When the application starts, it checks whether `tasks.json` exists. If the file is available, the stored task records are loaded into the application. Changes made when adding, completing or deleting tasks are written back to the JSON file.

This demonstrates the distinction between temporary runtime memory and persistent data storage.

## 11. Project Structure

```text
Decode_Labs_Project_1/
│
├── todo.py
├── tasks.json
├── main_practice.py
├── README.md
└── .gitignore
```

| File | Description |
|---|---|
| `todo.py` | Main application source code |
| `tasks.json` | Persistent task data |
| `main_practice.py` | Supporting Python practice exercise |
| `README.md` | Project documentation, flowchart and IPO model |
| `.gitignore` | Excludes local or generated files from version control |

## 12. Learning Outcomes

The development of this application provided practical experience in:

- Applying foundational Python programming principles.
- Managing structured information using lists and dictionaries.
- Implementing an interactive command-line application.
- Processing records through iteration and conditional statements.
- Managing application data through JSON file operations.
- Understanding the importance of data persistence.
- Using Git for source code version control.

## 13. Conclusion

The Task Management System demonstrates the practical application of foundational Python programming concepts through the development of a functional command-line application. It provides a basis for further study of software development, structured data management, database concepts and application design.

## 14. Project Information

**Programme:** Decode Labs Industrial Training Programme  
**Project:** Python Programming Project 1  
**Project title:** Task Management System  
**Author:** Martins Jesurobo  
**Programming language:** Python
