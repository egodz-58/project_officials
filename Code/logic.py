from models import MinistryTree, Official
from data_structures import LinkedList
from exceptions import EmptyMinistryError


class MinistryLogic:
    """Класс, инкапсулирующий алгоритмы работы с деревом министерства."""

    @staticmethod
    def calculate_min_bribe_path(node: Official) -> tuple:
        """Рекурсивно вычисляет минимальную сумму взятки и путь от корня к листу."""
        if node.subordinates.is_empty():
            path = LinkedList()
            path.append(node.name)
            return node.bribe, path

        min_cost = float('inf')
        best_path = None

        for subordinate in node.subordinates:
            sub_cost, sub_path = MinistryLogic.calculate_min_bribe_path(subordinate)
            if sub_cost < min_cost:
                min_cost = sub_cost
                best_path = sub_path

        best_path.append(node.name)
        return node.bribe + min_cost, best_path


class Controller:
    """Прослойка между пользовательским вводом и логикой."""

    def __init__(self):
        self.ministry = MinistryTree()

    def add_chief(self, name: str, bribe: float):
        self.ministry.set_chief(name, bribe)

    def add_official(self, name: str, bribe: float, boss_name: str):
        self.ministry.add_official(name, bribe, boss_name)

    def get_license_strategy(self) -> tuple:
        if self.ministry.chief is None:
            raise EmptyMinistryError("Министерство пусто. Расчет невозможен.")

        cost, path_list = MinistryLogic.calculate_min_bribe_path(self.ministry.chief)

        # Для удобного вывода
        path_str = " -> ".join([name for name in path_list])
        return cost, path_str
