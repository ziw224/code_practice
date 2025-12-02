def solution(forest, bird):
    direction = 1 #right
    sum = 0
    res = []
    while sum < 100:
        if direction == 1:
            i = bird + 1
            while forest[i] == 0:
                i += 1
        else:
            i = bird - 1
            while forest[i] == 0:
                i -= 1
        sum += forest[i]
        forest[i] = 0
        res.append(i)
        direction = -direction
    return res

if __name__ == "__main__":
    forest = [25, 0, 50, 0, 0, 0, 0, 15, 0, 0, 45]
    bird = 4
    print(solution(forest, bird))