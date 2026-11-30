def two_sum(nums, target):
    indices = {}
    for index, num in enumerate(nums):
        other_index = indices.get(target - num)
        if other_index is not None:
            return other_index, index
        indices[num] = index



