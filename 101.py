def solution(structures):
    n = len(structures)
    S = sum(structures)
    M = float('-inf')
    M2 = float('-inf')
    for i, num in enumerate(structures):
        M = max(M, num - i)
        M2 = max(M2, num + i)
    c1 = M * n + n * (n - 1) // 2 - S
    c2 = M2 * n - n * (n - 1) // 2 - S

    return min(c1, c2)


# ==================== 测试代码 ====================

if __name__ == "__main__":
    print(solution([1,4,3,2])) 
    print(solution([5,7,9,4,11]))
    print(solution([1,1])) 
    print(solution([10**9,10**9-2,10**9-4]))