def solution(typedText):
    count_up = 0
    count_low = 0
    for c in typedText:
        if c >= 'a' and c <= 'z':
            count_low += 1
        else:
            count_up += 1
    return count_up - count_low

if __name__ == "__main__":
    print(solution("CodeSignal"))
    print(solution("a"))
    print(solution("AbCdEf"))