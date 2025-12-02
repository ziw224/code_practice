def solution(alienCode):
    cnt = 0
    for i in range(len(alienCode)):
        if alienCode[i] == 0:
            cnt += 1
            continue
        sum = 0
        for j in range(i, len(alienCode)):
            sum = (sum * 10 + int(alienCode[j])) % 3
            if sum == 0:
                cnt += 1
    return cnt

if __name__ == "__main__":
    print(solution("456"))