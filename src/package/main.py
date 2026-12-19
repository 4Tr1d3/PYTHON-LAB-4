import generation
import recurrent
import structure_type
from benchmark import benchmark, save_result
from sorting import insertion_sort, merge_sort


def main():
    print("-" * 80)
    print("1. ДЕМОНСТРАЦИЯ НОД")
    print("-" * 80)
    print()
    first_num = 1411
    second_num = 1710

    gcd_iter = recurrent.gcd_iterative(first_num, second_num)
    gcd_rec = recurrent.gcd_recursive(first_num, second_num)

    print(f"НОД для {first_num} и {second_num} (через цикл): {gcd_iter}")
    print(f"НОД для {first_num} и {second_num} (через рекурсию): {gcd_rec}")
    print()
    print("-" * 80)
    print("2. ДЕМОНСТРАЦИЯ СОРТИРОВКИ")
    print("-" * 80)
    print()
    nums = generation.generate_random(25, 8)
    sorted_nums_insertion = insertion_sort(nums.copy())
    sorted_nums_merge = merge_sort(nums.copy())

    print(f"Исходный список: {nums}")
    print(f"Сортировка вставками: {sorted_nums_insertion}")
    print(f"Сортировка слиянием: {sorted_nums_merge}")
    print()
    print("-" * 80)
    print("3. ДЕМОНСТРАЦИЯ СТЕКА")
    print("-" * 80)
    print()
    stack = structure_type.Stack()
    stack.push(14)
    stack.push(11)
    stack.push(17)
    print(f"Верхний элемент стека: {stack.peek()}")
    print(f"Количество элементов: {len(stack)}")
    print(f"Стек пустой: {not bool(stack)}")
    popped_element = stack.pop()
    print("Удаление элемента")
    print(f"Удаленный элемент: {popped_element}")
    print(f"Верхний элемент стека после удаления: {stack.peek()}")
    print()
    print("-" * 80)
    print("4. ГЕНЕРАЦИЯ ЧИСЕЛ")
    print("-" * 80)
    print()
    random_numbers_8 = generation.generate_random(25, 8)
    print(f"Случайные числа при сиде 8: {random_numbers_8}")
    random_numbers_9 = generation.generate_random(25, 9)
    print(f"Случайные числа при сиде 9: {random_numbers_9}")
    print()
    sorted_numbers = generation.generate_sorted(25)
    print(f"Сортированные числа: {sorted_numbers}")
    reverse_numbers = generation.generate_reverse(25)
    print(f"Обратные числа: {reverse_numbers}")
    nearly_sorted_numbers = generation.generate_nearly_sorted(25, 8)
    print(f"Почти сортированные числа при сиде 8: {nearly_sorted_numbers}")
    nearly_sorted_numbers_9 = generation.generate_nearly_sorted(25, 9)
    print(f"Почти сортированные числа при сиде 9: {nearly_sorted_numbers_9}")
    print()
    duplicate_numbers_8 = generation.generate_duplicate(25, 8)
    print(f"Числа с дубликатами при сиде 8: {duplicate_numbers_8}")
    duplicate_numbers_9 = generation.generate_duplicate(25, 9)
    print(f"Числа с дубликатами при сиде 9: {duplicate_numbers_9}")
    print()
    print("-" * 80)
    print("5. БЕНЧМАРК СОРТИРОВОК")
    print("-" * 80)
    print()
    sizes = [100, 1000, 10000]
    sorts = [merge_sort, insertion_sort]

    for size in sizes:
        for sort in sorts:
            result = benchmark(sort, size)
            save_result(result)
            print(result)
    print()
    print("-" * 80)
    
if __name__ == "__main__":
    main()