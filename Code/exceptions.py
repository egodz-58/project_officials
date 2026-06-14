class MinistryError(Exception):
    """Базовый класс для исключений предметной области министерства."""
    pass


class BossNotFoundError(MinistryError):
    """Исключение, выбрасываемое при попытке добавить подчиненного
     к несуществующему начальнику."""
    pass


class ChiefAlreadyExistsError(MinistryError):
    """Исключение, выбрасываемое при попытке добавить второго
     главного чиновника."""
    pass


class EmptyMinistryError(MinistryError):
    """Исключение, выбрасываемое при попытке операций с пустым
     министерством."""
    pass


class OfficialAlreadyExistsError(MinistryError):
    """Исключение, выбрасываемое при попытке добавить чиновника
     с уже существующим именем."""
    pass
