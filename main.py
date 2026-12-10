from task import Task
from storage import load_tasks, save_tasks
from datetime import datetime
tasks = load_tasks()
next_id = max((task.id for task in tasks), default=0) + 1
print(r"""
  _______          _      ______ _
 |__   __|        | |    |  ____| |
    | | __ _  ___ | | __ | |__  | | _____      __
    | |/ _` |/ __|| |/ / |  __| | |/ _ \ \ /\ / /
    | | (_| | (__ |   <  | |    | | (_) \ V  V /
    |_|\__,_|\___||_|\_\ |_|    |_|\___/ \_/\_/
    """)
print("                 YOUR DAY. YOUR TASKS.")
while(True):
    print('''================================
          TASKFLOW
================================

1. Add Task
2. View All Tasks
3. Mark Task as Completed
4. Edit Task
5. Delete Task
6. Search Tasks
7. Filter Tasks
8. Exit
    ''')
    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            while True:
                title = input("Enter task name: ").strip()
                if title == "":
                    print("Task title cannot be empty or spaces only.")
                    continue
                break
            while True:
                print("""
Select Task Priority:
1. High
2. Medium
3. Low
""")
                try:
                  p_choice = int(input("Enter your priority: "))
                  if p_choice == 1:
                    priority = "High"
                    break
                  elif p_choice == 2:
                    priority = "Medium"
                    break
                  elif p_choice == 3:
                    priority = "Low"
                    break
                  else:
                    print("Please enter a valid integer between 1 and 3.")
                except ValueError:
                  print("Please enter a valid integer between 1 and 3.")
            today = datetime.now().date()
            while True:
                raw_date = input("Enter due date (DD-MM-YYYY) or press Enter to skip: ").strip()
                if raw_date == "":
                    due_date = None
                    break
                try:
                    parsed_date = datetime.strptime(raw_date, "%d-%m-%Y").date()
                    if parsed_date < today:
                        print("Due date cannot be in the past! Enter today or a future date.")
                        continue
                    due_date = raw_date
                    break
                except ValueError:
                    print("Invalid date! Please use DD-MM-YYYY format or leave blank to skip.")
            new_task = Task(next_id, title,"Pending",priority,due_date)   
            tasks.append(new_task)
            next_id += 1
            save_tasks(tasks)
            print("Task added successfully!")
        elif choice == 2:
            if not tasks:
                print("No task added!")
            else :
                print("Your Tasks:")
                for task in tasks:
                    task.display_task()
        elif choice == 3:
            try:
                target_id = int(input("Enter the Task ID: "))
                found = False
                for task in tasks:
                    if task.id == target_id:
                        task.mark_completed()
                        print("Task marked as completed!")
                        save_tasks(tasks)
                        found = True
                        break
                if not found:
                    print("Task ID not found!")
            except ValueError:
                print("Please enter a valid Task ID number")
        elif choice == 4:
            try:
                target_id = int(input("Enter the Task ID: ")) 
                found = False
                for task in tasks:
                    if task.id == target_id:
                        new_title = input("Enter new task title: ").strip()
                        if not new_title:
                            print("Error! Task title cannot be empty. ")
                        else :
                            task.update_title(new_title)
                            print("Task title updated successfully!")
                            save_tasks(tasks)
                        found = True
                        break
                if not found:
                    print("Task ID not found!")
            except ValueError :
                print("Please enter a valid Task ID number")
        elif choice == 5:  
            try:
                target_id = int(input("Enter the Task ID: "))
                found = False
                for task in tasks:
                    if task.id == target_id:
                        tasks.remove(task)
                        print("Task deleted successfully!")
                        save_tasks(tasks)
                        found = True
                        break
                if not found:
                    print("Task ID not found!")
            except ValueError :
                print("Please enter a valid Task ID number")
        elif choice == 6:
            keyword = input("Enter keyword: ").strip().lower()
            if not keyword:
              print("Search keyword cannot be empty!")
            else:
              found = False
              print("\nSearch Results:\n")
              for task in tasks:
                if keyword in task.title.lower():
                  task.display_task()
                  print()
                  found = True
              if not found:
                print("No matching tasks found!")
        elif choice == 7 :
            if not tasks:
                print("No tasks available to filter!")
            else :
                while True:
                    print('''Select Filter:
    1. Pending Tasks
    2. Completed Tasks
    ''')
                    try:
                        f_choice = int(input("Enter filter: "))
                        if f_choice == 1:
                            print("Your Pending Tasks:")
                            found = False
                            for task in tasks:
                                if task.status == "Pending":
                                    task.display_task()
                                    print()
                                    found  = True
                            if not found :
                                print("No pending tasks found.")
                            break
                        elif f_choice == 2:
                            print("Your Completed Tasks:")
                            found = False
                            for task in tasks:
                                if task.status == "Completed":
                                    task.display_task()
                                    print()
                                    found = True
                            if not found:
                                print("No completed tasks found.")
                            break
                        else:
                            print("Please enter a valid integer (1 or 2).")
                    except ValueError:
                        print("Please enter a valid integer (1 or 2).")
        elif choice == 8:
            print("Thanks! For visiting TaskFlow.")
            break
        else :
            print("Invalid choice! Please enter from 1 to 8. ")
    except ValueError:
        print("Please enter a valid integer from 1 to 8. ")