import os

def show_tasks(tasks):
    if not tasks:
        print("no tasks found")
    else:
        for i, task in enumerate(tasks,1):
            print(f"{i}. {task}")
def add_task(tasks, new_tasks):
    tasks.append(new_tasks)
    print("Task Added Successfully.")

def update_task(tasks, index, updated_task):
    if 1 <= index <=len(tasks):
        tasks[index - 1] = updated_task
        print("Task Updated Successfully.")
    else:
        print("Invalid Task Index.")

def delete_task(tasks, index):
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        print(f"Task '{removed}' Deleted Successfully.")
    else:
        print("Invalid Task Index.")


def save_task_to_file(file_path, tasks):
    with open(file_path, "w") as file:
        for task in tasks:
            file.write(f"{task}\n")



def load_tasks_from_file(file_path):
    tasks = []
    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            tasks = file.read().splitlines()
    return tasks
        
    
def main(): 
    file_path = "todo_list.txt"
    tasks = load_tasks_from_file(file_path)
    while True:
        print("\n===== To-Do List =====")
        print("1. Show Tasks")
        print("2. Add Tasks")
        print("3. Update Tasks")
        print("4. Delete Tasks")
        print("5. Save And Exit")
        choice = input("Enter Your Choice (1-5): ")
        if choice=="1":
            show_tasks(tasks)
        elif choice=="2":
            new_task = input("Enter The Task To Add: ")
            add_task(tasks, new_task)
        elif choice=="3":
            index = int(input("Enter The Task Index To Update: "))
            updated_task = input("Enter The Updated Task: ")
            update_task(tasks, index, updated_task)
        elif choice=="4":
            index = int(input("Enter The Task Index To Delete: "))
            delete_task(tasks, index)
        elif choice=="5":
            save_task_to_file(file_path, tasks)
            print("Task Saved. Exicted..")
            break
        else:
            print("Invalid Choice. Please Try Again.")


if __name__ == "__main__":
    main()