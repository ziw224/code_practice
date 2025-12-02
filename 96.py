def solution(symbolPairs):
    """
    重建环形序列
    """
    if not symbolPairs:
        return []
    
    from collections import defaultdict
    
    # 构建邻接表
    graph = defaultdict(list)
    for a, b in symbolPairs:
        graph[a].append(b)
        graph[b].append(a)
    
    # 从第一个符号开始
    start = symbolPairs[0][0]
    path = [start]
    visited_edges = set()
    
    def find_path(current):
        # 如果所有边都访问过，返回True
        if len(visited_edges) == len(symbolPairs):
            return True
        
        # 尝试访问每个邻居
        for neighbor in graph[current]:
            edge = tuple(sorted([current, neighbor]))
            if edge not in visited_edges:
                visited_edges.add(edge)
                path.append(neighbor)
                
                if find_path(neighbor):
                    return True
                
                # 回溯
                path.pop()
                visited_edges.remove(edge)
        
        return False
    
    find_path(start)
    
    # 移除最后一个元素（环的终点等于起点）
    if len(path) > 1 and path[-1] == start:
        path.pop()
    
    return path


# 测试
if __name__ == "__main__":
    symbolPairs = [[3, 5], [1, 4], [2, 4], [1, 5], [2, 3]]
    print(solution(symbolPairs))  # [3, 5, 1, 4, 2] 或其他有效答案