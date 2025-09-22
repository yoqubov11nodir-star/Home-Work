def find_top_three_numbers_sorted(data: list) -> list:
    result = []

    for number in data:
        unique_number = sorted(number, reverse=True)
        top_tree = unique_number[:3]
        result.append(tuple(top_tree))

    return result

data = [(10, 20, 30, 11), (5, 15), (40,), (7, 8, 50, 3)]

print(find_top_three_numbers_sorted(data))