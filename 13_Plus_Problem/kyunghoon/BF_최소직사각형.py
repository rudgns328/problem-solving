def solution(sizes):
    arr1 = []
    arr2 = []
    
    for i in range(len(sizes)):
        arr1.append(sizes[i][0])
        arr2.append(sizes[i][1])

    for i in range(len(sizes)):
        if arr1[i] < arr2[i]:
            arr1[i], arr2[i] = arr2[i], arr1[i]
                    
    x = max(arr1)
    y = max(arr2)

    return x * y