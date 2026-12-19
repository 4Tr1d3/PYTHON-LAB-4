import csv
import random
import time
from pathlib import Path
from typing import Callable

from . import generation


def sort_time(sort: Callable[[list[int]], list[int]], nums: list[int]) -> float:
    """ВРЕМЯ СОРТИРОВКИ"""
    new_nums = nums.copy()
    start_time = time.time()
    sort(new_nums)
    end_time = time.time()
    return end_time - start_time


def benchmark(sort: Callable[[list[int]], list[int]],
              size: int, seed: int = None) -> dict[str, float]:
    """БЕНЧМАРК"""

    if seed is not None and (not isinstance(seed, int) or isinstance(seed, bool)):
        raise TypeError("Seed должен быть целым числом")
    elif seed is None:
        seed = random.randint(0, 1000000)

    times = []
    for i in range(5):
        nums = generation.generate_random(size, seed + i)
        duration = sort_time(sort, nums)
        times.append(duration)
    final_time = sum(times) / len(times)
    return {
        "type_of_sort": sort.__name__,
        "size": size,
        "final_time": final_time
    }


def save_result(result: dict[str, float], filename: str = "results.csv") -> None:
    """СОХРАНЕНИЕ В CSV"""
    with open(filename, "a", newline="", encoding="utf-8") as file:
        write = csv.DictWriter(
            file, fieldnames=["type_of_sort", "size", "final_time"])
        if not Path(filename).exists() or Path(filename).stat().st_size == 0:
            write.writeheader()
        write.writerow(result)
