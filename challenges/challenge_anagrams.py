def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half, right_half = map(merge_sort, (arr[:mid], arr[mid:]))

    return merge(left_half, right_half)


def merge(left, right):
    result = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] < right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result


def is_anagram(first_string, second_string):
    if not first_string and not second_string:
        return "", "", False

    sorted_first_string = "".join(merge_sort(first_string.lower()))
    sorted_second_string = "".join(merge_sort(second_string.lower()))

    is_same = sorted_first_string == sorted_second_string
    return sorted_first_string, sorted_second_string, is_same
