from lib import count_common_elements

print(count_common_elements([1, 2, 3], [2, 3, 4], [2, 3, 5]))  # 2
print(count_common_elements([1, 2], [3, 4], [5, 6]))           # 0
print(count_common_elements([1, 1, 2], [1, 2, 2], [2, 1]))     # 2
print(count_common_elements())                                  # 0