import pytest
from task_manager.task import TaskManager

@pytest.fixture
def manager():
    """Создаем новый TaskManager для каждого теста"""
    return TaskManager()

def test_add_task(manager):
    manager.add_task('Написать тесты')
    assert len(manager.tasks) == 1
    assert manager.tasks[0].title == 'Написать тесты'
    assert manager.tasks[0].completed is False

def test_complete_task(manager):
    manager.add_task('Пройти логирование')
    manager.complete_task('Пройти логирование')
    assert manager.tasks[0].completed is True

def test_remove_task(manager):
    manager.add_task('Удалить задачу')
    manager.remove_task('Удалить задачу')
    assert len(manager.tasks) == 0

def test_remove_nonexistent_task(manager, caplog):
    caplog.set_level("WARNING")
    manager.remove_task('Не существует')
    assert 'Попытка удалить несуществующую задачу' in caplog.text

def test_list_tasks(manager, capsys):
    manager.add_task("Список задач")
    manager.list_tasks()
    captured = capsys.readouterr()
    assert "Список задач" in captured.out