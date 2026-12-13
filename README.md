
# TaskFlow

### An Intelligent Task Management and Dependency Scheduling System

TaskFlow is a command-line task management application developed using Python. It helps users organise tasks, manage deadlines, track progress, and schedule tasks intelligently based on priority and dependencies.

The project demonstrates the practical application of Object-Oriented Programming, data structures, graph algorithms, and persistent data storage.


## Features

- Create, view, edit, and delete tasks.
- Assign priorities (High, Medium, Low) to tasks.
- Set deadlines and track task status (Pending, Completed, Overdue).
- Sort tasks by priority and deadline.
- Filter tasks by status and priority.
- Create and manage dependencies between tasks.
- Prevent circular dependencies using cycle detection.
- Enforce dependency-aware task completion.
- Explore task dependencies using Breadth-First Search (BFS) and Depth-First Search (DFS).
- Generate valid task execution sequences using topological sorting.
- Generate intelligent task schedules using priority queues and dependency constraints.
- Store and retrieve tasks and dependencies using JSON persistence.
- Validate user input and handle common errors.


## Technical Concepts and Algorithms

### Object-Oriented Programming
- Classes and objects
- Encapsulation of task-related data and functionality
- Modular code organisation

### Data Structures
- Lists
- Dictionaries
- Queues
- Stacks
- Heaps (Priority Queues)
- Adjacency Lists (Graphs)

### Algorithms
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Cycle Detection
- Topological Sorting (Kahn's Algorithm)
- Dependency-Aware Scheduling
- Priority-Based Scheduling


## Project Structure

```text
TaskFlow/
│
├── main.py           # Main menu and application entry point
├── task.py           # Task class and task-related operations
├── task_manager.py   # Task management, graph algorithms, and scheduling
├── .gitignore        # Excludes personal data and generated files
└── README.md         # Project documentation
```


## Requirements

- Python 3.x
- No external Python packages required (uses Python standard library).


## Installation and Execution

1. Clone the repository:

   ```bash
   git clone https://github.com/alanarajeev/TaskFlow.git
   ```

2. Navigate to the project directory:

   ```bash
   cd TaskFlow
   ```

3. Run the application:

   ```bash
   python main.py
   ```


## Usage

After running `main.py`, users can interact with TaskFlow through the terminal menu.

The application allows users to:

1. Create and manage tasks.
2. Assign priorities and deadlines.
3. Track task completion and overdue status.
4. Establish dependencies between tasks.
5. Explore dependency relationships using BFS and DFS.
6. Generate valid execution orders using topological sorting.
7. Generate intelligent schedules based on task priorities and dependencies.

Tasks and their dependencies are stored locally in a JSON file (`tasks.json`) and are restored when the application is restarted.


## Future Improvements

- Develop a graphical user interface (GUI).
- Add task search functionality.
- Introduce recurring tasks and reminders.
- Add automated unit tests.
- Support exporting task schedules and reports.

