def find_common_elements(list1, list2):
    result = []
    set2 = set(list2)
    for item in list1:
        if item in set2 and item not in result:
            result.append(item)
    return result