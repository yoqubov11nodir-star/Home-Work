def calculate_painting_time(pattern: list) -> int:
    if not pattern:
        return 0
    
    time = 0
    time_count = 0

    for color in range(len(pattern)):
        time += 2
        if pattern[color] !=  pattern[color -1]:
            time_count += 1

    return time + time_count        

pattern = ["Red", "Blue", "Red", "Blue", "Red"]
print(calculate_painting_time(pattern))