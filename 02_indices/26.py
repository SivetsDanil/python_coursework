def remove_duplicates(nums):
    write_index = 0
    for num in nums:
        if write_index == 0 or num != nums[write_index - 1]:
            nums[write_index] = num
            write_index += 1
    return write_index


