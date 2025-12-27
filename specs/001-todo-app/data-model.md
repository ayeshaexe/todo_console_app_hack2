# Data Model: In-Memory Todo Console App

## Task Entity

### Attributes

- **id** (int)
  - Type: Integer
  - Constraints: Unique, Auto-generated, Positive
  - Description: Unique identifier for each task
  - Validation: Must be a positive integer

- **title** (str)
  - Type: String
  - Constraints: Required, Non-empty
  - Description: Brief title of the task
  - Validation: Must not be empty or None

- **description** (str)
  - Type: String
  - Constraints: Optional
  - Description: Detailed description of the task
  - Validation: Can be empty or None

- **completed** (bool)
  - Type: Boolean
  - Constraints: Required
  - Description: Completion status of the task
  - Validation: Must be either True or False

### State Transitions

- **Initial State**: When a task is created, `completed` is set to `False` by default
- **Complete State**: When a task is marked complete, `completed` changes to `True`
- **Incomplete State**: When a completed task is marked incomplete, `completed` changes to `False`

## Storage Model

### In-Memory Storage

- **Structure**: Python list of Task objects
- **Access**: Direct list operations for CRUD operations
- **Persistence**: None (data exists only during runtime)

### ID Management

- **Generation**: Auto-incrementing integer starting from 1
- **Uniqueness**: Guaranteed by incrementing counter
- **Lookup**: Direct access using task ID

## Data Validation Rules

1. **Task Creation**:
   - Title must not be empty or None
   - ID must be unique
   - Completed status defaults to False

2. **Task Update**:
   - Task must exist before updating
   - Title can be updated (must not be empty)
   - Description can be updated (can be empty)

3. **Task Deletion**:
   - Task must exist before deletion
   - Invalid ID should result in error message

4. **Task Status Toggle**:
   - Task must exist before toggling status
   - Completed status should flip from current value

## Data Relationships

- **Task List**: A single collection containing all Task entities
- **Task Identity**: Each Task is uniquely identified by its ID
- **Task Lifecycle**: Tasks are created, updated, marked complete/incomplete, and deleted within the same collection

## Implementation Details

```python
class Task:
    def __init__(self, task_id, title, description, completed=False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

# Storage
tasks = []  # List of Task objects
next_id = 1  # Counter for generating unique IDs
```