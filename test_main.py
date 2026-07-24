from main import Priority, Task, TaskList


def test_add_task():
    tracker = TaskList()
    task = tracker.add("Write docs")
    assert task.title == "Write docs"
    assert task.priority == Priority.MEDIUM
    assert not task.done


def test_complete_task():
    task = Task(title="Ship it", priority=Priority.HIGH)
    task.complete()
    assert task.done


def test_pending_excludes_done():
    tracker = TaskList()
    tracker.add("Task A")
    tracker.add("Task B")
    tracker.tasks[0].complete()
    assert len(tracker.pending()) == 1
    assert tracker.pending()[0].title == "Task B"


def test_filter_by_priority():
    tracker = TaskList()
    tracker.add("Urgent", Priority.HIGH)
    tracker.add("Routine", Priority.LOW)
    tracker.add("Also urgent", Priority.HIGH)
    high = tracker.by_priority(Priority.HIGH)
    assert len(high) == 2


def test_summary():
    tracker = TaskList()
    tracker.add("A")
    tracker.add("B")
    tracker.tasks[0].complete()
    assert tracker.summary() == "1/2 tasks completed"