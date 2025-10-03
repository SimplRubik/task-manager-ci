from datetime import datetime
from .logger import logger

class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False
        self.created_at = datetime.now()

class TaskManager:
    def __init__(self):
        self.tasks = []
        logger.info('TaskManager создан')

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        logger.info(f'Добавлена задача: {title}')
    
    def remove_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                logger.info(f'Удалена задача: {title}')
                return
        logger.warning(f"Попытка удалить несуществующую задачу: {title}")

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                task.completed = True
                logger.info(f'Задача выполнена: {title}')
                return
        logger.warning(f'Попытка завершить несуществующую задачу: {title}')

    def list_tasks(self):
        logger.debug('Список задач запрошен')
        for task in self.tasks:
            status = "✔" if task.completed else "✘"
            print(f"{status} {task.title} (создано {task.created_at.strftime('%Y-%m-%d %H:%M:%S')})")


        