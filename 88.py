def solution(heights, viewingGap):
    n = len(heights)
    min_diff = float('inf')

    for i in range(n):
        for j in range(i+viewingGap, n):
            diff = abs(heights[j] - heights[i])
            min_diff = min(min_diff, diff)
            if min_diff == 0:
                break
    return min_diff



if __name__ == "__main__":
    print(solution([1, 5, 4, 10, 9], 3))  # Expected: 4
    print(solution([3, 10, 5, 8], 1))      # Expected: 2