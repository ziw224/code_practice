def solution(symbolPairs):
    """
    重建环形序列
    """
    if not symbolPairs:
        return []
    from collections import defaultdict
    graph = defaultdict(list)
    for a, b in symbolPairs:
        graph[a].append(b)
        graph[b].append(a)
    
    start = symbolPairs[0][0]
    path = [start]
    visited_edges = set()

    def find_path(current):
        if len(visited_edges) == len(symbolPairs):
            return True
        for neighbor in graph[current]:
            edge = tuple(sorted([current, neighbor]))
            if edge not in visited_edges:
                visited_edges.add(edge)
                path.append(neighbor)

                if find_path(neighbor):
                    return True

                path.pop()
                visited_edges.remove(edge)
        return False
    find_path(start)
    if len(path) > 1 and path[-1] == start:
        path.pop()
    return path

# 测试
if __name__ == "__main__":
    symbolPairs = [[3, 5], [1, 4], [2, 4], [1, 5], [2, 3]]
    print(solution(symbolPairs))  # [3, 5, 1, 4, 2] 或其他有效答案