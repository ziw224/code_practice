def solution(laps):
    if not laps:
        return []
    best_times = {} # {[name, time]}
    is_active = {} # {[name, is_active]}
    result = []
    # initilize
    for entry in laps[0]:
        name = entry.split()[0]
        best_times[name] = float('inf')
        is_active[name] = True

    for lap in laps:
        if sum(is_active.values()) <= 1:
            break
        # update the best time
        for entry in lap:
            name, time = entry.split()[0], int(entry.split()[1])
            if is_active[name]:
                best_times[name] = min(best_times[name], time)
        
        # find the slowest one in this lap
        max_time = max(
            best_times[name]
            for name in best_times
            if is_active[name]
        )

        to_eliminate = sorted(
            name
            for name in best_times
            if is_active[name] and best_times[name] == max_time
        )

        for name in to_eliminate:
            result.append(name)
            is_active[name] = False
    survivors = sorted(
        name
        for name in is_active
        if is_active[name]
    )
    result.extend(survivors)
    return result


# 测试
if __name__ == "__main__":
    laps = [["Gina 155", "Eddie 160", "Joy 161", "Harold 163"],
            ["Harold 151", "Gina 153", "Joy 160", "Eddie 160"],
            ["Harold 149", "Joy 150", "Gina 152", "Eddie 154"],
            ["Harold 148", "Gina 150", "Eddie 151", "Joy 155"]]
    
    print(solution(laps))