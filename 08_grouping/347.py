from collections import Counter


def top_k_frequent(nums, k):
    counts = Counter(nums)
    numbers_by_frequency = [[] for _ in range(max(counts.values()) + 1)]
    for number, frequency in counts.items():
        numbers_by_frequency[frequency].append(number)
    result = []
    for numbers in reversed(numbers_by_frequency):
        result.extend(numbers)
        if len(result) >= k:
            break
    return result[:k]


