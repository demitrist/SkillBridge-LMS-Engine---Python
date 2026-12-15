import heapq #Heap queue for priority scheduling
from datetime import datetime #Date handling
import csv #CSV file handling
import os #File existence check

#Tasks Class and Scheduler Class
class Task:
    def __init__(self, description: str, due_date: datetime.date, priority: int, estimated_time_hours: float): #Task representation
        self.description = description
        self.due_date = due_date
        self.priority = int(priority)
        self.estimated_time_hours = float(estimated_time_hours)

    def display(self): #Display task details
        print(f"Description: {self.description}")
        print(f"Due Date: {self.due_date.isoformat()}")
        print(f"Priority: {self.priority}")
        print(f"Estimated Time (hours): {self.estimated_time_hours}")

    def to_row(self):
        return [self.description, self.due_date.isoformat(), str(self.priority), str(self.estimated_time_hours)]

    @staticmethod
    def from_row(row):
        description, due_str, priority_str, est_str = row
        due_date = datetime.strptime(due_str, "%Y-%m-%d").date()
        priority = int(priority_str)
        est = float(est_str)
        return Task(description, due_date, priority, est)


class Scheduler:
    def __init__(self):
        self._heap = []
        self._counter = 0

    def add_task(self, task: Task):
        heapq.heappush(self._heap, (-task.priority, self._counter, task))
        self._counter += 1

    def get_next_task(self):
        if not self._heap:
            return None
        return heapq.heappop(self._heap)[2]

    def peek_next_task(self):
        if not self._heap:
            return None
        return self._heap[0][2]

    def list_tasks(self):
        items = list(self._heap)
        items.sort()  #heap order: (-priority, counter, task); smallest tuple = highest priority, earliest
        return [t for _, __, t in items]

    def print_tasks(self):
        tasks = self.list_tasks()
        if not tasks:
            print("No tasks in scheduler.")
            return
        for i, t in enumerate(tasks, 1):
            print(f"Task #{i}")
            t.display()
            print("-")

    def save_to_file(self, filepath: str):
        tasks = self.list_tasks()
        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["description", "due_date", "priority", "estimated_time_hours"])
            for t in tasks:
                writer.writerow(t.to_row())
        print(f"Saved {len(tasks)} task(s) to {filepath}")

    def load_from_file(self, filepath: str):
        if not os.path.exists(filepath):
            print("File not found.")
            return
        self._heap.clear()
        self._counter = 0
        with open(filepath, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            for row in reader:
                if not row:
                    continue
                task = Task.from_row(row)
                self.add_task(task)
        print(f"Loaded tasks from {filepath}")

#Helper functions for input
def prompt_date(prompt_text: str):
    while True:
        s = input(prompt_text).strip()
        try:
            return datetime.strptime(s, "%Y-%m-%d").date()
        except ValueError:
            print("Enter date in YYYY-MM-DD format.")

#Prompt for integer input
def prompt_int(prompt_text: str):
    while True:
        s = input(prompt_text).strip()
        try:
            return int(s)
        except ValueError:
            print("Enter a whole number.")

#rompt for float input
def prompt_float(prompt_text: str):
    while True:
        s = input(prompt_text).strip()
        try:
            return float(s)
        except ValueError:
            print("Enter a number (e.g., 1.5).")

#Main menu loop
def main_menu():
    scheduler = Scheduler() #Task Scheduler
    while True:
        print("\nTask Scheduler")
        print("1) Add task")
        print("2) Peek next task")
        print("3) Retrieve next task")
        print("4) List all tasks")
        print("5) Save tasks to file")
        print("6) Load tasks from file")
        print("7) Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1": #Add task
            description = input("Task description: ").strip()
            due_date = prompt_date("Due date (YYYY-MM-DD): ")
            priority = prompt_int("Priority (higher number = higher priority): ")
            estimated = prompt_float("Estimated time in hours: ")
            task = Task(description, due_date, priority, estimated)
            scheduler.add_task(task)
            print("Task added.")
        elif choice == "2":
            t = scheduler.peek_next_task()
            if t is None:
                print("No tasks available.")
            else:
                print("Next task:")
                t.display()
        elif choice == "3":
            t = scheduler.get_next_task()
            if t is None:
                print("No tasks to retrieve.")
            else:
                print("Retrieved task:")
                t.display()
        elif choice == "4":
            scheduler.print_tasks()
        elif choice == "5":
            path = input("Enter filepath to save (e.g., tasks.csv): ").strip()
            if not path:
                print("Invalid filepath.")
            else:
                scheduler.save_to_file(path)
        elif choice == "6":
            path = input("Enter filepath to load (e.g., tasks.csv): ").strip()
            if not path:
                print("Invalid filepath.")
            else:
                scheduler.load_from_file(path)
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu() 