from collections import Counter


def intersect(nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    counts = Counter(nums1)
    result = []
    for number in nums2:
        if counts[number] > 0:
            result.append(number)
            counts[number] -= 1
    return result


