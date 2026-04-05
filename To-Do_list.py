tasks= []

def show_menu():
    print("---TO_DO_list---")
    print("1. View tasks")
    print("2. Add tasks")
    print("3. Remove tasks")
    print("4. EXIT")

def view_task():
    if not tasks:
        print("no task avaliable.")
    else:
        print("Your tasks")
        for i, task in enumerate(tasks, star = 1):
            print(f"{i}.{task}")

def add_task():
    task = input("Enetr a task:")
    tasks.append(task)
    print("task is add sccessfully")

def remove_task():
    view_task()
    try:
        task_num = int(input("Enter task number to remove: "))
        if 1 <= task_num <= len(tasks):
         removed = tasks.pop(tasks - 1)
         print(f"Removed task {removed}")
        else:
            print("invalid task input")
    except ValueError:
        print("Please enter a valid tasks input.. ")
while True:
        show_menu()
        options = input("Enter your choose:()")
        if options =="1":
         view_task()
        elif options == "2":
         add_task()
        elif options == "3":
         remove_task()
        elif options == "4":
         print("<<Thanks for your time>>")
        break        
else: print("Enter a valid option")


