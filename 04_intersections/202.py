def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        sum_of_squares = 0
        remaining = n
        while remaining:
            remaining, digit = divmod(remaining, 10)
            sum_of_squares += digit * digit
        n = sum_of_squares
    return n == 1



