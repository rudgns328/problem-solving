def solution(k, dungeons):
    visited = [False] * len(dungeons)
    answer = 0
    
    def dfs(left, count):
        nonlocal answer
        answer = max(answer, count)

        for i in range(len(dungeons)):
            need, cost = dungeons[i]
            if left >= need and visited[i] == False:
                visited[i] = True
                dfs(left - cost, count + 1)
                visited[i] = False
                
    dfs(k, 0)
    return answer