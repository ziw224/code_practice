def solution(numbers):
    res = 0
    n = len(numbers)
    while True:
        i = 0
        while i < n and numbers[i] == 0:
            i += 1
        if i == n:
            break
        x = numbers[i]
        for j in range(i, n):
            if numbers[j] < x:
                break
            numbers[j] -= x
        res += x

    return res

# 测试
if __name__ == "__main__":
    print(solution([3, 3, 5, 2, 3]))  # 6
    print(solution([5, 5, 5, 5]))     # 5