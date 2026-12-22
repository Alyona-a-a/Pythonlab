def divide_elements(numbers, divisor):
    if divisor == 0:
        raise ValueError("На ноль делить нельзя")

    result = []
    for x in numbers:
        result.append(x / divisor)
    return result