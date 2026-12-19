def insertion_sort(nums: list[int]) -> list[int]:
    """СОРТИРОВКА ВСТАВКАМИ"""
    if not isinstance(nums, list):
        raise TypeError("Сортировка происходит только по списку")
    for i in nums:
        if not isinstance(i, int) or isinstance(i, bool):
            raise TypeError("Элементы списка должны быть int")
    new_nums = nums.copy()
    #НЕ МЕНЯЕМ ИСХОДНЫЙ СПИСОК, ПОЭТОМУ COPY
    
#ОСНОВНАЯ ИДЕЯ - ЛЕВАЯ ЧАСТЬ ОТСОРТИРОВАНА, НОВЫЕ ЧИСЛА ИДУТ В НЕГО
    for i in range(1, len(new_nums)):
        insert_num = new_nums[i]
        j = i - 1
        while j >= 0:
            if insert_num >= new_nums[j]:
                break
            new_nums[j + 1] = new_nums[j]
            j -= 1
        new_nums[j + 1] = insert_num
    return new_nums

def merge_sort(nums: list[int]) -> list[int]:
    """СОРТИРОВКА РАЗДЕЛЕНИЕМ"""
    if not isinstance(nums, list):
        raise TypeError("Сортировка происходит только по списку")
    for i in nums:
        if not isinstance(i, int) or isinstance(i, bool):
            raise TypeError("Элементы списка должны быть int")
    
    new_nums = nums.copy()

    if len(new_nums) <= 1:
        return new_nums

    mid = len(new_nums) // 2
    left = merge_sort(new_nums[:mid])
    right = merge_sort(new_nums[mid:])

    result = merge(left, right)
    return result

def merge(left: list[int], right: list[int]) -> list[int]:
    """СЛИЯНИЕ ДВУХ СПИСКОВ"""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        #СРАВНИВАЕМ ПОКА ЕСТЬ ЭЛЕМЕНТЫ
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    #ДОБАВЛЯЕМ ОСТАВШИЕСЯ ЭЛЕМЕНТЫ
    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1
    return result