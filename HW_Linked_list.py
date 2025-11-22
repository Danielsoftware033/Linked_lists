from Linked_list import LinkedList, Node

class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"


class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()  



    def add_task(self, task_name):
        task = Task(task_name)
        self.tasks.append(task)
        print(f"Added Task: {task_name}")



    def complete_task(self, position):
        index = position - 1  
        try:
            task = self.tasks.get_at_position(index)
            task.complete = "complete"
            print(f"Completed Task: {task.name}")
            return True
        except:
            return False



    def remove_task(self, position):
        if position < 1:
            return False
        index = position - 1
        try:
            removing = self.tasks.delete_at_position(index)
            print(f"Removed Task: {removing.data.name}")
            return True
        except:
            return False
        


    def view_all_tasks(self):
        print("========" + self.list_name + "========")

        current = self.tasks.head
        counter = 1
        while current:
            print(f"{counter}.) {current.data.name} - {current.data.complete}")
            current = current.next
            counter += 1
