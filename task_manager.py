
from task import Task
from datetime import date, datetime
import json
from collections import deque
import heapq

   

class TaskManager:
    def __init__(self):
        self.tasks=[]
        self.next_id=1
        self.graph={}

    def add_task(self,task):
        self.tasks.append(task)
        self.graph[task.task_id]=[]

    def view_tasks(self):
        if len(self.tasks)==0:
            print('No tasks available.')
        else:
            for task in self.tasks:
                task.display_task()
                print('----------')

    def create_task(self):        
        while True:
            title=input('Enter task title: ').strip()
            if title:
                break
            print('Task title cannot be empty.')
                    
        description=input('Enter task description: ').strip()

        priority=self.get_priority()

        deadline=self.get_deadline()
        
        task=Task(self.next_id,title,description,priority,deadline)
        self.add_task(task)
        print('Task added successfully! ')
        self.next_id+=1
        self.save_tasks()

    def complete_task(self):
        if not self.tasks:
            print('No tasks available.')
            return                
        task_id=self.get_task_id()
        task_lookup={task.task_id: task for task in self.tasks}
        if task_id not in task_lookup:
            print('Task not found.')
            return
        task=task_lookup[task_id]
        if task.completed:
            print('This task is already completed.')
            return
        prerequisite_ids=self.get_prerequisites(task_id)
        pending=[task_lookup[pid] for pid in prerequisite_ids if not task_lookup[pid].completed]
        if pending:
            print('Cannot complete this task yet.')
            print('Complete these prerequisite tasks first: ')
            for prerequisite in pending:
                print(f'{prerequisite.task_id}: {prerequisite.title}')
            return
        task.mark_completed()
        print('Task marked as completed! ')
        self.save_tasks()
        
    def delete_task(self):
        if not self.tasks:
            print('No tasks available.')
            return
                
        task_id=self.get_task_id()
        
        for task in self.tasks:
            if task.task_id==task_id:
                self.tasks.remove(task)
                self.graph.pop(task_id)
                for neighbours in self.graph.values():
                    if task_id in neighbours:
                        neighbours.remove(task_id)
                print('Task deleted successfully! ')
                self.save_tasks()
                return
        print('Task not found.')

    def edit_task(self):
        if not self.tasks:
            print('No tasks available.')
            return
                
        task_id=self.get_task_id()
        
        for task in self.tasks:
            if task.task_id==task_id:
                print('''
What would you like to edit?
1. Title
2. Description
3. Priority
4. Deadline
''')
                choice=input('Enter your choice: ')
                if choice=='1':
                    while True:
                        title=input('Enter task title: ').strip()
                        if title:
                            break
                        print('Task title cannot be empty.')                                        
                    task.title=title

                elif choice=='2':
                    task.description=input('Enter new description: ').strip()

                elif choice=='3':
                    task.priority=self.get_priority()                    

                elif choice=='4':
                    task.deadline=self.get_deadline()    
                else:
                    print('Invalid choice')
                    return
                print('Task updated successfully! ')
                self.save_tasks()
                return
        print('Task not found.')

    def get_task_id(self):
        while True:
            try:
                task_id=int(input('Enter task ID: '))
                if task_id>0:
                    return task_id
                print('Task ID must be positive.')
            except ValueError:
                print('Please enter a valid number.')
            
    def get_priority(self):
        while True:
            priority=input('Enter priority (High/Medium/Low): ').strip().capitalize()
            if priority in ['High','Medium','Low']:
                return priority
            print('Invalid priority. Please try again.')

    def get_deadline(self):
        while True:
            deadline=input("Enter deadline (YYYY-MM-DD), or press Enter to skip: ").strip()
            if deadline=='':
                return None
            try:
                return datetime.strptime(deadline,"%Y-%m-%d").date()
            except ValueError:
                print('Invalid date. Please use YYYY-MM-DD')        

    def sort_by_priority(self):
        if not self.tasks:
            print('No tasks available.')
            return
        priority_order={'High':1,'Medium':2,'Low':3}
        sorted_tasks=sorted(self.tasks,key=lambda task: priority_order[task.priority])
        for task in sorted_tasks:
            task.display_task()
            print('----------')

    def sort_by_deadline(self):
        if not self.tasks:
            print('No tasks available.')
            return
        sorted_tasks=sorted(self.tasks, key=lambda task: task.deadline or date.max)
        for task in sorted_tasks:
            task.display_task()
            print('----------')

    def filter_by_status(self):
        if not self.tasks:
            print('No tasks available.')
            return
        status=input('Enter status (Pending/Completed/Overdue): ').strip().capitalize()
        if status not in ['Pending','Completed','Overdue']:
            print('Invalid status.')
            return
        filtered_tasks=[task for task in self.tasks if task.get_status()==status]
        if not filtered_tasks:
            print('No tasks found with this status.')
            return
        for task in filtered_tasks:
            task.display_task()
            print('----------')

    def filter_by_priority(self):
        if not self.tasks:
            print('No tasks available.')
            return
        priority=self.get_priority()
        filtered_tasks=[task for task in self.tasks if task.priority==priority]
        if not filtered_tasks:
            print('No tasks found with this priority.')
            return
        for task in filtered_tasks:
            task.display_task()
            print('----------')

    def save_tasks(self):
        data={'tasks':[task.to_dict() for task in self.tasks], 'graph':self.graph}
        try:
            with open('tasks.json','w') as file:
                json.dump(data,file,indent=4)
        except OSError as error:
            print(f'Could not save tasks: {error}')

    def load_tasks(self):
        try:
            with open('tasks.json','r') as file:
                data=json.load(file)
            if not isinstance(data,dict):
                raise ValueError('Invalid file format.')
            if not isinstance(data.get('tasks'),list):
                raise ValueError('Invalid task data.')
            if not isinstance(data.get('graph'),dict):
                raise ValueError('Invalid graph data')

            task_ids=set()
            required_fields={'task_id','title','description','priority','deadline','completed'}
            for task_data in data['tasks']:
                if not isinstance(task_data,dict):
                    raise ValueError("Invalid task record.")
                if not required_fields.issubset(task_data):
                    raise ValueError('Missing task information.')
                task_id=task_data['task_id']
                if type(task_id) is not int or task_id<=0:
                    raise ValueError('Invalid task ID')
                if task_id in task_ids:
                    raise ValueError('Duplicate task ID')
                task_ids.add(task_id)
                if not isinstance(task_data['title'],str) or not task_data['title'].strip():
                    raise ValueError('Invalid task title.')
                if not isinstance(task_data['description'],str):
                    raise ValueError('Invalid description.')
                if task_data['priority'] not in ['High','Medium','Low']:
                    raise ValueError('Invalid priority. ')
                if type(task_data['completed']) is not bool:
                    raise ValueError('Invalid completion status.')
                deadline=task_data['deadline']
                if deadline is not None:
                    if not isinstance(deadline,str):
                        raise ValueError('Invalid deadline.')
                    date.fromisoformat(deadline)
            loaded_tasks=[Task.from_dict(task_data) for task_data in data['tasks']]
            loaded_graph={}
            for key,neighbours in data['graph'].items():
                task_id=int(key)
                if task_id in loaded_graph:
                    raise ValueError('Duplicate graph vertex.')
                if not isinstance(neighbours,list):
                    raise ValueError('Invalid dependency list.')
                loaded_graph[task_id]=neighbours
            if set(loaded_graph)!=task_ids:
                raise ValueError('Task IDs and graph vertices do not match.')
            for task_id, neighbours in loaded_graph.items():
                if len(neighbours)!=len(set(neighbours)):
                    raise ValueError('Duplicate dependencies found.')
                for neighbour in neighbours:
                    if type(neighbour) is not int or neighbour not in task_ids:
                        raise ValueError('Invalid dependency relationship.')
                    if neighbour==task_id:
                        raise ValueError('Self dependency found.')
            indegree={task_id:0 for task_id in loaded_graph}
            for neighbours in loaded_graph.values():
                for neighbour in neighbours:
                    indegree[neighbour]+=1
            queue=deque(task_id for task_id in indegree if indegree[task_id]==0)
            count=0
            while queue:
                current=queue.popleft()
                count+=1
                for neighbour in loaded_graph[current]:
                    indegree[neighbour]-=1
                    if indegree[neighbour]==0:
                        queue.append(neighbour)
            if count!=len(task_ids):
                raise ValueError('Dependency graph contains a cycle. ')
            self.tasks=loaded_tasks
            self.graph=loaded_graph
            if self.tasks:
                self.next_id=max(task_ids)+1
            else:
                self.next_id=1
           
        except FileNotFoundError:
            self.tasks=[]
            self.next_id=1
            self.graph={}
        except (json.JSONDecodeError, KeyError, TypeError, ValueError, OSError) as error:
            print(f'Could not load saved tasks: {error}') 
            self.tasks=[]
            self.next_id=1  
            self.graph={}

    def add_dependency(self):
        if len(self.tasks)<2:
            print('At least two tasks are required.')
            return
        print('Enter the task that must be completed first.')
        first_id=self.get_task_id()
        print('Enter the task that must be completed second.')
        second_id=self.get_task_id()

        if first_id not in self.graph or second_id not in self.graph:
            print('One or both tasks do not exist.')
            return

        if first_id==second_id:
            print('A task cannot depend on itself.')
            return

        if second_id in self.graph[first_id]:
            print('This dependency already exists.')
            return

        if self.path_exists(second_id, first_id):
            print('This dependency would create a cycle.')
            return

        self.graph[first_id].append(second_id)
        print('Dependency added successfully.')
        self.save_tasks()

    def view_dependencies(self):
        has_dependencies=False
        for first_id, second_ids in self.graph.items():
            for second_id in second_ids:
                has_dependencies=True
                first_task=next(task for task in self.tasks if task.task_id==first_id)
                second_task=next(task for task in self.tasks if task.task_id==second_id)
                print(f'{first_id} : {first_task.title} must be completed before {second_id} : {second_task.title}')
        if not has_dependencies:
            print('No dependencies available.')

    def remove_dependency(self):
        if len(self.tasks)<2:
            print('At least two tasks are required.')
            return
        print('Enter the task that must be completed first. ')
        first_id=self.get_task_id()
        print('Enter the task that must be completed second. ')
        second_id=self.get_task_id()
        if first_id not in self.graph or second_id not in self.graph:
            print('One or both tasks do not exist.')
            return
        if second_id not in self.graph[first_id]:
            print('This dependency does not exist.')
            return
        self.graph[first_id].remove(second_id)
        print('Dependency removed successfully! ')
        self.save_tasks()

    def bfs(self):
        if not self.tasks:
            print('No tasks available.')
            return
        start_id=self.get_task_id()
        if start_id not in self.graph:
            print('Task not found.')
            return
        queue=deque([start_id])
        visited={start_id}
        print('BFS traversal: ')
        while queue:
            current=queue.popleft()
            current_task=next(task for task in self.tasks if task.task_id==current)
            print(f'{current}: {current_task.title}')
            for neighbour in self.graph[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

    def dfs(self):
        if not self.tasks:
            print('No tasks available.')
            return
        start_id=self.get_task_id()
        if start_id not in self.graph:
            print('Task not found.')
            return
        stack=[start_id]
        visited={start_id}
        print('DFS traversal:')
        while stack:
            current=stack.pop()
            current_task=next(task for task in self.tasks if task.task_id==current)
            print(f'{current}: {current_task.title}')
            for neighbour in reversed(self.graph[current]):
                if neighbour not in visited:
                    visited.add(neighbour)
                    stack.append(neighbour)

    def path_exists(self, start, target):
        stack=[start]
        visited={start}
        while stack:
            current=stack.pop()
            if current==target:
                return True
            for neighbour in self.graph[current]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    stack.append(neighbour)
        return False

    def topological_sort(self):
        if not self.tasks:
            print('No tasks available.')
            return
        indegree={task_id: 0 for task_id in self.graph}
        for neighbours in self.graph.values():
            for neighbour in neighbours:
                indegree[neighbour]+=1
        queue=deque()
        for task_id in indegree:
            if indegree[task_id]==0:
                queue.append(task_id)
        order=[]
        while queue:
            current=queue.popleft()
            order.append(current)
            for neighbour in self.graph[current]:
                indegree[neighbour]-=1
                if indegree[neighbour]==0:
                    queue.append(neighbour)
        if len(order)!=len(self.tasks):
            print('Cannot create execution order: Cycle detected.')
            return
        print('Valid task execution order: ')
        for task_id in order:
            task=next(task for task in self.tasks if task.task_id==task_id)
            print(f'{task_id}: {task.title}')

    def smart_schedule(self):
        if not self.tasks:
            print('No tasks available.')
            return
        priority_order={'High':1,'Medium':2,'Low':3}
        task_lookup={task.task_id: task for task in self.tasks}
        incomplete_ids={task.task_id for task in self.tasks if not task.completed}
        if not incomplete_ids:
            print('All tasks are already completed.')
            return
        
        indegree={task_id:0 for task_id in incomplete_ids}
        for first_id in incomplete_ids:
            for neighbour in self.graph[first_id]:
                if neighbour in incomplete_ids:
                    indegree[neighbour]+=1
        heap=[]
        for task_id, degree in indegree.items():
            if degree==0:
                task=task_lookup[task_id]
                heapq.heappush(heap,(priority_order[task.priority],
                                     task.deadline or date.max, task_id))
        order=[]
        while heap:
            priority, deadline, current= heapq.heappop(heap)
            order.append(current)
            for neighbour in self.graph[current]:
                if neighbour in incomplete_ids:
                    indegree[neighbour]-=1
                    if indegree[neighbour]==0:
                        task=task_lookup[neighbour]
                        heapq.heappush(heap,(priority_order[task.priority],
                                         task.deadline or date.max, neighbour))
        if len(order)!=len(incomplete_ids):
            print('Cannot generate schedule: Cycle detected.')
            return
        print('Intelligent task schedule: ')
        for position, task_id in enumerate(order,start=1):
            task=task_lookup[task_id]
            print(f'{position}. {task_id} : {task.title} | Priority: {task.priority} '
                  f'| Deadline: {task.deadline or "No deadline"}')

    def get_prerequisites(self,task_id):
        prerequisites=[]
        for first_id, neighbours in self.graph.items():
            if task_id in neighbours:
                prerequisites.append(first_id)
        return prerequisites



        

        

    
