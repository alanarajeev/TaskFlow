from task_manager import TaskManager


manager=TaskManager()
manager.load_tasks()

while True:
    print('''
    ========== Task Flow ==========
    1. Add a task
    2. View tasks
    3. Mark a task as completed
    4. Delete a task
    5. Edit a task
    6. Sort tasks by priority
    7. Sort tasks by deadline
    8. Filter tasks by status
    9. Filter tasks by priority
    10. Add task dependency
    11. View Dependencies
    12. Remove dependency
    13. Perform BFS traversal
    14. Perform DFS traversal
    15. Generate task execution order
    16. Generate intelligent task schedule
    17. Exit
    ================================    
    ''')
    choice=input('Enter your choice: ')
    if choice=='1':
        manager.create_task()
    elif choice=='2':
        manager.view_tasks() 
    elif choice=='3':
        manager.complete_task()
    elif choice=='4':
        manager.delete_task()
    elif choice=='5':
        manager.edit_task()
    elif choice=='6':
        manager.sort_by_priority()
    elif choice=='7':
        manager.sort_by_deadline()
    elif choice=='8':
        manager.filter_by_status()
    elif choice=='9':
        manager.filter_by_priority()
    elif choice=='10':
        manager.add_dependency()
    elif choice=='11':
        manager.view_dependencies()
    elif choice=='12':
        manager.remove_dependency()
    elif choice=='13':
        manager.bfs()
    elif choice=='14':
        manager.dfs()
    elif choice=='15':
        manager.topological_sort()
    elif choice=='16':
        manager.smart_schedule()

    elif choice=='17':
        print('Goodbye')
        break
    else:
        print('Invalid choice. Please try again.')


