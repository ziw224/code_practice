def solution(target):
    result = []
    for i, num in enumerate(target):
        if i == 0 or i == len(target) - 1:
            result.append(num)
        elif num > max(target[i-1], target[i+1]):
            result.append(num)
        else:
            continue
    return result


if __name__ == "__main__":
    print(solution([1,3,1,3,2]))
    print(solution([1,3,3,3]))
    print(solution([1,2,1]))