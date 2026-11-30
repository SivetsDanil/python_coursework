def find_disappeared_numbers(nums):
    for number in nums:
        index = abs(number) - 1
        nums[index] = -abs(nums[index])
    missing = []
    for index, number in enumerate(nums):
        if number > 0:
            missing.append(index + 1)
        else:
            nums[index] = -number
    return missing


