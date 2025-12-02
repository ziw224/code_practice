def solution(a,b):
    if len(a) > len(b):
        return solution(b,a)
    prefix_set = set()
    res = 0
    for num in a:
        while num > 0:
            prefix_set.add(num)
            num //= 10
    for num in b:
        temp = num
        while temp > 0:
            if temp in prefix_set:
                res = max(res, digit(temp))
                break
            temp //= 10
    return res

def digit(temp):
    c = 0
    while temp > 0:
        c += 1
        temp //= 10
    return c


# 测试
if __name__ == "__main__":
    # 示例1
    print(solution([25, 288, 2655, 54546, 54, 555], 
                   [2, 255, 266, 244, 26, 5, 54547]))  # 4
    
    # 示例2
    print(solution([25, 288, 2655, 544, 54, 555], 
                   [2, 255, 266, 244, 26, 5, 5444444]))  # 3
    
    # 示例3
    print(solution([817, 99], [1999, 1909]))  # 0