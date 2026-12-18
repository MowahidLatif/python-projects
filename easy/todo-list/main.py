def main():

    print('Welcome to your todo list')
    print('1) Add 2) View 3) Mark done 4) Delete 5) Quit')
    todo_list = {}
    task_id = 0

    while True:
        option = int(input('Select from the options above: '))

        if option == 5:
            break

        task_id = handle_choice(option, todo_list, task_id)


def handle_choice(choice, todo_list, task_id):
    match(choice):
        case 1:
            return add_to_list(todo_list, task_id)

        case 2:
            view_list(todo_list)

        case 3:
            mark_task_complete(todo_list)

        case 4:
            delete_list_item(todo_list,)

        case _:
            print("Invalid choice.")
            return True

    return task_id

def add_to_list(todo_list, task_id):
    new_task = str(input('Add New Task Here: '))
    is_complete = False
    todo_list[task_id] = [new_task, is_complete]
    task_id = increment_id(task_id)
    return task_id

def view_list(todo_list):
    for key, value in todo_list.items():
        print(f'{key}: {value}')

def mark_task_complete(todo_list):
    view_list(todo_list)
    choice = int(input('Which task do you want to mark complete? '))
    todo_list[choice][1] = True
    return

def delete_list_item(todo_list):
    view_list(todo_list)
    choice = int(input('Which task do you want to delete? '))
    todo_list[choice][1] = ""
    todo_list[choice][0] = ""

def increment_id(task_id):
    return task_id + 1

main()