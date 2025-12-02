def solution(text):
    if len(text) == 0:
        return 0
    strings = text.split(" ")
    res = 0
    for string in strings:
        if len(string) == 1:
            res += 1
        else:
            l, r = 0, len(string) - 1
            if string[l].lower() == string[r].lower():
                res += 1
    return res

if __name__ == "__main__":
    print(solution("Level dEmaND noNe"))
    print(solution(""))
    print(solution("b Bb aAa"))