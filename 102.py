def solution(total_time, capacity, recharge):
    """
    计算在给定时间内最多能完成多少次充电
    
    Args:
        total_time: 总时间目标
        capacity: 每个充电站的充电时长
        recharge: 每个充电站的恢复时间
    
    Returns:
        充电次数，如果无法达到目标时间则返回 -1
    """
    num_stations = len(capacity)
    
    # 记录每个充电站下次可用的时间
    next_available = [0] * num_stations
    
    current_time = 0      # 当前时间
    charge_count = 0      # 充电次数
    current_station = 0   # 当前检查的充电站索引
    
    while current_time < total_time:
        found_available = False
        
        # 从当前位置开始，循环查找可用的充电站
        for offset in range(num_stations):
            station_index = (current_station + offset) % num_stations
            
            # 检查该充电站是否可用（恢复完成）
            if next_available[station_index] <= current_time:
                found_available = True
                
                charge_duration = capacity[station_index]
                
                # 如果充电后不会超过目标时间
                if current_time + charge_duration <= total_time:
                    # 完成一次充电
                    charge_count += 1
                    
                    # 更新该充电站下次可用时间
                    next_available[station_index] = (
                        current_time + charge_duration + recharge[station_index]
                    )
                    
                    # 更新当前时间
                    current_time += charge_duration
                    
                    # 从下一个充电站开始搜索
                    current_station = (station_index + 1) % num_stations
                else:
                    # 充电会超时，直接跳到目标时间
                    current_time = total_time
                
                break
        
        # 如果所有充电站都在恢复中，无法继续
        if not found_available:
            return -1
    
    return charge_count


# 测试用例
if __name__ == "__main__":
    print(solution(16, [2, 5, 6], [12, 1, 4]))   # 测试1
    print(solution(16, [2, 5, 6], [12, 8, 4]))   # 测试2
    print(solution(10, [3], [2]))                # 测试3
    print(solution(7, [2, 2, 2], [1, 1, 1]))     # 测试4