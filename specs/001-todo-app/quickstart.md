# Quickstart Guide: In-Memory Todo Console App

## Prerequisites

- Python 3.13+ installed on your system
- UV package manager installed
- Basic command line knowledge

## Setup

1. **Verify Python Installation**
   ```bash
   python --version
   # Should show Python 3.13.x or higher
   ```

2. **Install UV (if not already installed)**
   ```bash
   pip install uv
   ```

3. **Create Project Directory**
   ```bash
   mkdir todo-app
   cd todo-app
   ```

4. **Create Virtual Environment (Optional but Recommended)**
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the Application

1. **Create the todo.py file** with the implementation code

2. **Run the application**
   ```bash
   python todo.py
   ```

## Using the Application

Once the application is running, you'll see a menu with the following options:

```
Todo Console Application
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
Choose an option:
```

### Adding a Task
1. Select option 1
2. Enter the task title when prompted
3. Enter the task description when prompted (optional)
4. The task will be added with a unique ID

### Viewing Tasks
1. Select option 2
2. All tasks will be displayed with their ID, title, and completion status

### Updating a Task
1. Select option 3
2. Enter the task ID when prompted
3. Enter the new title (or press Enter to keep current)
4. Enter the new description (or press Enter to keep current)

### Deleting a Task
1. Select option 4
2. Enter the task ID when prompted
3. Confirm deletion if prompted

### Marking Task Complete/Incomplete
1. Select option 5
2. Enter the task ID when prompted
3. The completion status will toggle

### Exiting the Application
1. Select option 6
2. The application will close

## Error Handling

- If you enter an invalid task ID, you'll receive an error message
- If you enter an invalid menu option, you'll be prompted again
- Empty task titles will result in an error message

## Development

To modify the application:

1. Edit the `todo.py` file
2. Run `python todo.py` to test changes
3. All functionality is contained in a single file