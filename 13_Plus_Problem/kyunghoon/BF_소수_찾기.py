from itertools import permutations

def is_prime(n):
    if n < 2:
        return False
    return all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))

def solution(numbers):
    candidates = {
        int(''.join(p))
        for r in range(1, len(numbers) + 1)
        for p in permutations(numbers, r)
    }
    return sum(map(is_prime, candidates))