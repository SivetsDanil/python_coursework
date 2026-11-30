def subarray_sum(nums, k):
    prefix_counts = {0: 1}
    prefix_sum = 0
    count = 0
    for number in nums:
        prefix_sum += number
        count += prefix_counts.get(prefix_sum - k, 0)
        prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1
    return count

