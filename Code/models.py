from typing import Optional
from data_structures import LinkedList, Queue
from exceptions import (
    BossNotFoundError,
    ChiefAlreadyExistsError,
    EmptyMinistryError,
    OfficialAlreadyExistsError
)


class Official:
    """Узел дерева: чиновник."""

    def __init__(self, name: str, bribe: float):
        self.name = name
        self.bribe = bribe
        self.subordinates = LinkedList()


class MinistryTree:
    """Дерево, представляющее иерархию министерства."""

    def __init__(self):
        self.chief = None

    def set_chief(self, name: str, bribe: float):
        """Устанавливает главного чиновника."""
        if self.chief is not None:
            raise ChiefAlreadyExistsError("Главный чиновник уже назначен.")
        self.chief = Official(name, bribe)

    def find_official(self, name: str) -> Optional[Official]:
        """
        Ищет чиновника по имени с помощью BFS.
        Использует собственную структуру данных Queue.
        """
        if self.chief is None:
            return None

        queue = Queue()
        queue.enqueue(self.chief)

        while not queue.is_empty():
            current: Official = queue.dequeue()
            if current.name == name:
                return current
            for subordinate in current.subordinates:
                queue.enqueue(subordinate)

        return None

    def add_official(self, name: str, bribe: float, boss_name: str):
        """Добавляет нового чиновника в подчинение к указанному начальнику."""
        if self.chief is None:
            raise EmptyMinistryError("Сначала необходимо назначить главного чиновника.")

        if self.find_official(name) is not None:
            raise OfficialAlreadyExistsError(f"Чиновник с именем '{name}' уже"
                                             f" существует в министерстве.")

        boss = self.find_official(boss_name)
        if boss is None:
            raise BossNotFoundError(f"Начальник с именем '{boss_name}' не найден.")

        new_official = Official(name, bribe)
        boss.subordinates.append(new_official)
