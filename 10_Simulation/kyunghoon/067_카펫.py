def solution(brown, yellow):
    height = 1
    while True:
        if yellow % height == 0:
            width = yellow // height
            if brown == 2 * (width + height) + 4:
                return [width + 2, height + 2]
        height += 1
