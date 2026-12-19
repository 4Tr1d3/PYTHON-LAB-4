def gcd_iterative(first_num: int, second_num: int) -> int:
    """АЛГОРИТМ ЕВКЛИДА ЧЕРЕЗ ЦИКЛ"""
    if (not isinstance(first_num, int) or not isinstance(second_num, int)
        or isinstance(first_num, bool) or isinstance(second_num, bool)):
        raise TypeError("Число должно быть типа int")
    
    first_num = abs(first_num)
    second_num = abs(second_num)
    
    #АЛГОРИТМ ЕВКЛИДА ТАКОЙ ЖЕ ДЛЯ -N , Т.К. ИЩЕМ НОД
    while second_num != 0:
        remain = first_num % second_num
        first_num = second_num
        second_num = remain

    #В НЕМ ОСТАНЕТСЯ НОД ПОСЛЕ ЦИКЛА
    return first_num


def gcd_recursive(first_num: int, second_num: int) -> int:
    """АЛГОРИТМ ЕВКЛИДА РЕКУРСИВНО"""
    if (not isinstance(first_num, int) or not isinstance(second_num, int)
        or isinstance(first_num, bool) or isinstance(second_num, bool)):
        raise TypeError("Число должно быть типа int")

    first_num = abs(first_num)
    second_num = abs(second_num)

    if second_num == 0:
        return first_num
    else:
        remain = first_num % second_num
        first_num = second_num
        second_num = remain
        return gcd_recursive(first_num, second_num)
