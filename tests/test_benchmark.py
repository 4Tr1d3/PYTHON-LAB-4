import csv

import src.package.benchmark
from src.package.sorting import insertion_sort


def test_sort_time():
    nums = [4, 1, 3, 2, 5]

    result = src.package.benchmark.sort_time(insertion_sort, nums)

    assert isinstance(result, float)
    assert result >= 0


def test_benchmark_result():
    result = src.package.benchmark.benchmark(insertion_sort, 20, seed=8)

    assert result["type_of_sort"] == "insertion_sort"
    assert result["size"] == 20
    assert result["final_time"] >= 0


def test_benchmark_reproducibility():
    result1 = src.package.benchmark.benchmark(insertion_sort, 20, seed=8)
    result2 = src.package.benchmark.benchmark(insertion_sort, 20, seed=8)

    assert result1["size"] == result2["size"]
    assert result1["type_of_sort"] == result2["type_of_sort"]


def test_save_result(tmp_path):
    result = {
        "type_of_sort": "insertion_sort",
        "size": 20,
        "final_time": 0.001
    }

    filename = tmp_path / "results.csv"

    src.package.benchmark.save_result(result, filename)

    with open(filename, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["type_of_sort"] == "insertion_sort"
    assert rows[0]["size"] == "20"