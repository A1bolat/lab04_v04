"""
Было: k от 1 до N; возвращаются первые места всех свободных блоков длины k по возрастанию.
Стало: k — любое целое; при k < 1 или k > N возвращается None, при допустимом k без блоков — [].
Если подходящих мест нет, возвращается пустой список [] (при недопустимом k — None).
"""


def solve(N, occupied, k):
    if k < 1 or k > N:
        return None

    blocked = set(occupied)
    result = []

    for start in range(1, N - k + 2):
        if all(seat not in blocked for seat in range(start, start + k)):
            result.append(start)

    return result


def check(name, call_repr, expected, actual):
    verdict = "совпало" if actual == expected else "не совпало"
    print(f"{name}: {call_repr}")
    print(f"Ожидаемый: {expected}")
    print(f"Фактический: {actual}")
    print(f"Итог: {verdict}")


if __name__ == "__main__":
    # Проверка А (прежний результат)
    check("А", "solve(7, [3, 7], 2)", [1, 4, 5], solve(7, [3, 7], 2))

    # Проверка Б (новое условие)
    check("Б", "solve(4, [], 5)", None, solve(4, [], 5))

    # Проверка В (недопустимое k и допустимое k без свободного блока)
    check("В1", "solve(4, [], 0)", None, solve(4, [], 0))
    check("В2", "solve(4, [2, 3], 3)", [], solve(4, [2, 3], 3))
