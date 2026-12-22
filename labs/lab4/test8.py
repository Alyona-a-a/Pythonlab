from Task8 import flatten_list

def test_cases():
    assert flatten_list([11, 22, 33]) == [11, 22, 33]
    assert flatten_list([7, [14, [21, 28], 35], 42]) == [7, 14, 21, 28, 35, 42]
    assert flatten_list([[], [99, []], [[], 88, []]]) == [99, 88]
    assert flatten_list([]) == []