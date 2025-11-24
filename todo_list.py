tasks = [
     {'task': 'Buy milk', 'priority': 'high', 'deadline': '2025-11-30', 'done': False},
    {'task': 'Pay bills', 'priority': 'medium', 'deadline': '2025-11-28', 'done': False}
]

def add_task():
    while True:
        description = input('Enter description: ').capitalize()
        if not description:
            print('Description cannot be empty.')
            continue
        while True:
            priority = input('Enter Priority (high/medium/low): ').lower()
            if not priority:
                print('Priority cannot be empty')
                continue
            elif priority not in ['high', 'medium', 'low']:
                print('Invalid input')
                continue
            break
        while True:
            deadline = input('Enter Deadline(YYYY-MM-DD): ')
            parts = deadline.split('-')
            if len(parts) != 3 or not all(p.isdigit() for p in parts):
                print('Invalid date format')
                continue
            break
        task = { 'task': description,
                'priority': priority,
                'deadline': deadline,
                'done': False
        }
        tasks.append(task)
        print('Task added')
        break


def view_tasks():
    for i, task in enumerate(tasks, start=1):
        status = '✅' if task['done'] else '❌'
        print(f"{i}. {task['task']} | {task['priority']} | {task['deadline']} | Status:{status}")

def mark_as_done():
    view_tasks()
    try:
        task_number = int(input('Enter task number: '))
    except ValueError:
        print('Must be integer')
        return
    if task_number < 1 or task_number > len(tasks):
        print('Task does not exist')
        return
    tasks[task_number-1]['done']= True
    print(f"Task \"{tasks[task_number-1]['task']}\" marked as done ✅")

def delete_task():
    view_tasks()
    try:
        task_number = int(input('Enter task number: '))
    except ValueError:
        print('Must be integer')
        return
    if task_number < 1 or task_number > len(tasks):
        print('Task does not exist')
        return
    deleted_task = tasks[task_number-1]['task']
    tasks.pop(task_number-1)
    print(f"Task \"{deleted_task}\" has been deleted ✅\n")


while True:
    menu = int(input('WHAT DO YOU WANNA DO?😊 \nCHOOSE 1, 2, 3 OR 4 \n1. Add Task \n2. View task \n3. Mark as done \n4. Delete Task \n5. Exit \n --- ' ))
    if menu == 1:
        add_task()
    elif menu == 2:
        view_tasks()
    elif menu == 3:
        mark_as_done()
    elif menu == 4:
        delete_task()
    elif menu == 5:
        break
    elif menu not in [1, 2, 3, 4, 5]:
        print('You must choose 1, 2, 3 or 4')
    