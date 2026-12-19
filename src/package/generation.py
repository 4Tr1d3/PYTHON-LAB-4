import random


def generate_random(size: int, seed: int = None) -> list[int]:
    """СОЗДАНИЕ СЛУЧАЙНОГО СПИСКА"""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")
    rng = random.Random(seed)

    nums = []
    for _ in range(size):
        nums.append(rng.randint(-1000, 1000))
    return nums

def generate_sorted(size: int, seed: int = None) -> list[int]:
    """СОЗДАНИЕ СОРТИРОВАННОГО СПИСКА"""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")

    nums = []
    for i in range(size):
        nums.append(i)
    return nums

def generate_reverse(size: int, seed: int = None) -> list[int]:
    """СОЗДАНИЕ ОБРАТНОГО СПИСКА"""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")

    nums = []
    for i in range(size - 1, -1, -1):
        nums.append(i)
    return nums

def generate_nearly_sorted(size: int, seed: int = None) -> list[int]:
    """СОЗДАНИЕ СОРТИРОВАННОГО СПИСКА С ПЕРЕМЕЩЕНИЯМИ"""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")
    rng = random.Random(seed)

    nums = []
    for i in range(size):
        nums.append(i)

    for _ in range(size // 10):
        left = rng.randint(0, size - 1)
        right = rng.randint(0, size - 1)
        nums[left], nums[right] = nums[right], nums[left]
    return nums

def generate_duplicate(size: int, seed: int = None) -> list[int]:
    """СОЗДАНИЕ СПИСКА ДУБЛИКАТОВ"""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер должен быть целым числом")

    if size < 0:
        raise ValueError("Размер не может быть отрицательным")
    rng = random.Random(seed)

    nums = []
    for _ in range(size):
        nums.append(rng.randint(0, 10))
    return nums