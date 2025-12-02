def solution(n, m, figures):
    """
    在 n×m 网格上按顺序放置图形
    
    Args:
        n: 网格行数
        m: 网格列数
        figures: 图形类型列表，如 ['D', 'B', 'A', 'C']
    
    Returns:
        n×m 矩阵，用数字表示每个图形的索引
    """
    # 初始化网格
    grid = [[0] * m for _ in range(n)]
    
    # 图形定义（1表示占用，0表示不占用）
    shapes = {
        'A': [[1]],
        'B': [[1, 1, 1]],
        'C': [[1, 1], [1, 1]],
        'D': [[1, 0], [1, 1], [1, 0]],
        'E': [[0, 1, 0], [1, 1, 1]]
    }
    
    # 遍历每个图形
    for idx, figure_type in enumerate(figures):
        shape = shapes[figure_type]
        height = len(shape)
        width = len(shape[0])
        figure_id = idx + 1  # 1-based 索引
        placed = False
        
        # 尝试在网格上找位置（从左上到右下）
        for row in range(n - height + 1):
            if placed:
                break
            
            for col in range(m - width + 1):
                # 检查是否可以放置
                can_place = True
                for r in range(height):
                    for c in range(width):
                        if shape[r][c] == 1 and grid[row + r][col + c] != 0:
                            can_place = False
                            break
                    if not can_place:
                        break
                
                # 如果可以放置，就放置图形
                if can_place:
                    for r in range(height):
                        for c in range(width):
                            if shape[r][c] == 1:
                                grid[row + r][col + c] = figure_id
                    placed = True
                    break
    
    return grid


# 测试
def print_grid(grid):
    """美化输出网格"""
    for row in grid:
        print(row)
    print()


# 测试用例
print("测试1: solution(4, 4, ['D', 'B', 'A', 'C'])")
result1 = solution(4, 4, ['D', 'B', 'A', 'C'])
print_grid(result1)

print("测试2: solution(3, 5, ['A', 'D', 'E'])")
result2 = solution(3, 5, ['A', 'D', 'E'])
print_grid(result2)