import pytest

import src.package.generation


def test_generate_random_size():
    nums = src.package.generation.generate_random(20, seed=8)

    assert len(nums) == 20


def test_generate_random_same_seed():
    nums1 = src.package.generation.generate_random(20, seed=8)
    nums2 = src.package.generation.generate_random(20, seed=8)

    assert nums1 == nums2


def test_generate_sorted():
    nums = src.package.generation.generate_sorted(20)

    assert nums == sorted(nums)


def test_generate_reverse():
    nums = src.package.generation.generate_reverse(20)

    assert nums == sorted(nums, reverse=True)


def test_generate_nearly_sorted_size():
    nums = src.package.generation.generate_nearly_sorted(20, seed=8)

    assert len(nums) == 20


def test_generate_nearly_sorted_same_seed():
    nums1 = src.package.generation.generate_nearly_sorted(20, seed=8)
    nums2 = src.package.generation.generate_nearly_sorted(20, seed=8)

    assert nums1 == nums2


def test_generate_duplicate():
    nums = src.package.generation.generate_duplicate(20, seed=8)

    assert len(nums) == 20
    assert len(set(nums)) < len(nums)


def test_generate_empty():
    assert src.package.generation.generate_random(0) == []
    assert src.package.generation.generate_sorted(0) == []
    assert src.package.generation.generate_reverse(0) == []
    assert src.package.generation.generate_nearly_sorted(0) == []
    assert src.package.generation.generate_duplicate(0) == []




def test_generate_random_negative_size():
    with pytest.raises(ValueError):
        src.package.generation.generate_random(-1)


def test_generate_sorted_negative_size():
    with pytest.raises(ValueError):
        src.package.generation.generate_sorted(-1)


def test_generate_reverse_negative_size():
    with pytest.raises(ValueError):
        src.package.generation.generate_reverse(-1)


def test_generate_nearly_sorted_negative_size():
    with pytest.raises(ValueError):
        src.package.generation.generate_nearly_sorted(-1)


def test_generate_duplicate_negative_size():
    with pytest.raises(ValueError):
        src.package.generation.generate_duplicate(-1)


def test_generate_random_invalid_size():
    with pytest.raises(TypeError):
        src.package.generation.generate_random(0.5)


def test_generate_sorted_invalid_size():
    with pytest.raises(TypeError):
        src.package.generation.generate_sorted("20")