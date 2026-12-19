from src.package.sorting import insertion_sort, merge_sort


def test_insertion_sort_empty():
    assert insertion_sort([]) == []


def test_insertion_sort_single():
    assert insertion_sort([1]) == [1]


def test_insertion_sort_sorted():
    assert insertion_sort([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_insertion_sort_reverse():
    assert insertion_sort([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_insertion_sort_duplicates():
    assert insertion_sort([3, 2, 3, 1, 2]) == [1, 2, 2, 3, 3]


def test_insertion_sort_negative():
    assert insertion_sort([-2, 1, -1, 0]) == [-2, -1, 0, 1]


def test_insertion_sort_original_unchanged():
    nums = [5, 2, 3, 1]
    original = nums.copy()

    insertion_sort(nums)

    assert nums == original


def test_merge_sort_empty():
    assert merge_sort([]) == []


def test_merge_sort_single():
    assert merge_sort([1]) == [1]


def test_merge_sort_sorted():
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_merge_sort_reverse():
    assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_merge_sort_duplicates():
    assert merge_sort([3, 2, 3, 1, 2]) == [1, 2, 2, 3, 3]


def test_merge_sort_negative():
    assert merge_sort([-2, 1, -1, 0]) == [-2, -1, 0, 1]


def test_merge_sort_original_unchanged():
    nums = [5, 2, 3, 1]
    original = nums.copy()

    merge_sort(nums)

    assert nums == original