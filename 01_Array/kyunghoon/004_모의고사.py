def solution(answers):
    patterns = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5],
    ]
    scores = [0] * len(patterns)
    
    for i, a in enumerate(answers):
        for j, p in enumerate(patterns):
            if a == p[i % len(p)]:
                scores[j] += 1
                
    m = max(scores)
    return [j + 1 for j, s in enumerate(scores) if s == m]

print(solution([1,2,3,4,5]))