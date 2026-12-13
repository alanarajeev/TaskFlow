from datetime import date


class Task:
    def __init__(self,task_id,title,description,priority,deadline):
        self.task_id=task_id
        self.title=title
        self.description=description
        self.priority=priority
        self.deadline=deadline
        self.completed=False

    def mark_completed(self):
        self.completed=True

    def display_task(self):
        print(f'Task ID: {self.task_id}')
        print(f'Title: {self.title}')
        print(f'Description: {self.description}')
        print(f'Priority: {self.priority}')
        if self.deadline:
            print(f'Deadline: {self.deadline}')
        else:
            print('Deadline: No deadline')
        print(f'Status: {self.get_status()}')

    def get_status(self):
        if self.completed:
            return 'Completed'
        if self.deadline and self.deadline<date.today():
            return 'Overdue'
        return 'Pending'

    def to_dict(self):
        return {'task_id':self.task_id, 'title':self.title, 'description':self.description,
                'priority':self.priority, 'deadline': self.deadline.isoformat() if self.deadline else None,
                'completed': self.completed}

    @classmethod
    def from_dict(cls,data):
        deadline=date.fromisoformat(data['deadline']) if data['deadline'] else None
        task=cls(data['task_id'],data['title'],data['description'],data['priority'],deadline)
        task.completed=data['completed']
        return task
 