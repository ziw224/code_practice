from collections import defaultdict
def solution(text):
    left = 0
    vowel = ['a', 'e', 'i', 'o', 'u']
    res = 0
    while left + 2 < len(text):
        cnt = 0
        a, b, c = text[left], text[left+1], text[left+2]
        if a in vowel:
            cnt += 1
        if b in vowel:
            cnt += 1
        if c in vowel:
            cnt += 1
        if cnt == 2:
            res += 1
        left += 1
    return res

if __name__ == "__main__":
    print(solution("aeiobe"))
    print(solution("banana"))
