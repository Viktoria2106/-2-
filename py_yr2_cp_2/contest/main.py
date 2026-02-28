def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""
    return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"
    pass

def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    text_lower = text.lower()
    result = []
    
    for char in text_lower:
        if text_lower.count(char) > 1:
            result.append(')')
        else:
            result.append('(')
    
    return ''.join(result)
    pass

def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3"""
    if len(walk) != 10:
        return False
    north = walk.count('n')
    south = walk.count('s')
    east = walk.count('e')
    west = walk.count('w')
    return north == south and east == west
    pass

def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    result = lst.copy()
    pos = 0
    for i in range(len(result)):
        if result[i] != 0:
            result[pos] = result[i]
            pos += 1
    for i in range(pos, len(result)):
        result[i] = 0
    
    return result
    pass

def find_uniq(lst: list):
    """Решение для Задачи 5"""
    if lst[0] != lst[1]:
        if lst[0] == lst[2]:
            return lst[1]
        else:
            return lst[0]
    else:
        common = lst[0]
        for num in lst:
            if num != common:
                return num
    pass
