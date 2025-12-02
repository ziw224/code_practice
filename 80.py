def solution(lamps, points):
    """
    计算每个查询点被多少盏灯覆盖
    
    Args:
        lamps: 灯的区间列表，每个元素是 [start, end]
        points: 查询点列表
    
    Returns:
        每个查询点的覆盖次数
    """
    # 1. 找到最大位置
    max_position = 0
    for lamp in lamps:
        max_position = max(max_position, lamp[1])
    for point in points:
        max_position = max(max_position, point)

    # 2. 构建差分数组
    coverage_diff = [0] * (max_position + 2)
    for start, end in lamps:
        coverage_diff[start] += 1      # 区间开始 +1
        coverage_diff[end + 1] -= 1    # 区间结束后 -1
    
    # 3. 前缀和还原覆盖次数
    for i in range(1, max_position + 1):
        coverage_diff[i] += coverage_diff[i - 1]
    
    # 4. 查询结果
    result = [coverage_diff[point] for point in points]
    
    return result

# 测试用例
if __name__ == "__main__":
    # 测试1
    l1 = [[1, 7], [5, 11], [7, 9]]
    p1 = [7, 1, 5, 10, 9, 15]
    print(solution(l1, p1))  # [3, 1, 2, 1, 2, 0]
    
    # 测试2
    l2 = [[2, 4], [3, 6], [5, 8], [1, 2]]
    p2 = [1, 2, 3, 5, 7, 9]
    print(solution(l2, p2))  # [1, 2, 2, 2, 1, 0]