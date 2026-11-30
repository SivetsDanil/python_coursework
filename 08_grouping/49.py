from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    first_letter = ord("a")
    for word in words:
        counts = [0] * 26
        for letter in word:
            counts[ord(letter) - first_letter] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


