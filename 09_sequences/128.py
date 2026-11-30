def longest_consecutive(nums):
    unique_numbers = set(nums)
    longest = 0
    for number in unique_numbers:
        if number - 1 in unique_numbers:
            continue
        end = number
        while end + 1 in unique_numbers:
            end += 1
        longest = max(longest, end - number + 1)
    return longest


