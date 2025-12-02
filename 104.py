def solution(readings):
    if len(readings) == 0:
        return 0
    digit_mp = [0] * 10
    for reading in readings:
        if reading == 0:
            sum = 0
        else:
            sum = 1 + (reading - 1) % 9
        digit_mp[sum] += 1
    best_digit = 0
    best_cnt = 0
    for digit in range(1,10):
        if digit_mp[digit] >= best_cnt:
            best_digit = digit
            best_cnt = digit_mp[digit]
    return best_digit



if __name__ == "__main__":
    print(solution([123, 456, 789, 101]))  # Expected: 6
    print(solution([6]))                    # Expected: 6
    print(solution([3, 12, 23, 32, 0]))    # Expected: 5