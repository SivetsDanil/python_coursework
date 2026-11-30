def contains_nearby_duplicate(nums, k):
    last_index = {}
    for index, number in enumerate(nums):
        previous = last_index.get(number)
        if previous is not None and index - previous <= k:
            return True
        last_index[number] = index
    return False


