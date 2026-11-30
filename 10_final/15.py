def three_sum(nums):
    numbers = sorted(nums)
    triplets = []
    for i in range(len(numbers) - 2):
        first = numbers[i]
        if first > 0:
            break
        if i > 0 and first == numbers[i - 1]:
            continue
        left, right = i + 1, len(numbers) - 1
        while left < right:
            total = first + numbers[left] + numbers[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([first, numbers[left], numbers[right]])
                left += 1
                right -= 1
                while left < right and numbers[left] == numbers[left - 1]:
                    left += 1
                while left < right and numbers[right] == numbers[right + 1]:
                    right -= 1
    return triplets



