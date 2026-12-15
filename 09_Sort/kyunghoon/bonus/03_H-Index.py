def solution(citations):
    citations.sort(reverse=True)
    for n in range(len(citations), 0, -1):
        if citations[n - 1] >= n:
            return n
    return 0