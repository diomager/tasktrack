from dataclasses import dataclass, field
from enum import Enum
import json


class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    
@dataclass
class Task:
    title: str
    priority: Priority = Priority.MEDIUM
    done: bool = False
    
    def complete(self) -> None:
        self.done = True
        
@dataclass
class TaskList:
    tasks: list[Task] = field(default_factory=list)
    
    def add(self, title: str, priority: Priority = Priority.MEDIUM) -> Task:
        task = Task(title=title, priority=priority)
        self.tasks.append(task)
        return task
    
    def pending(self) -> list[Task]:
        return [t for t in self.tasks if not t.done]
    
    def by_priority(self, priority: Priority) -> list[Task]:
        return [t for t in self.tasks if t.priority == priority]
    
    def summary(self) -> int:
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t.done)
        return f"{done}/{total} tasks completed"
    
def main() -> None:
    tracker = TaskList()
    tracker.add("Write README", Priority.HIGH)
    tracker.add("Add tests", Priority.HIGH)
    tracker.add("Update changelog", Priority.LOW)
    
    tracker.tasks[0].complete()
    
    print(tracker.summary())
    print(f"Pending: {len(tracker.pending())}")
    for task in tracker.pending():
        print(f" [{task.priority.value}] {task.title}")
        
if __name__ == "__main__":
    main()