# same question as 103.py, but shorter version of code
def solution(text):
    cnt = 0
    for word in text.split():
        if word[0].lower() == word[-1].lower():
            cnt += 1
    return cnt
if __name__ == "__main__":
    print(solution("Level dEmaND noNe"))
    print(solution(""))
    print(solution("b Bb aAa"))