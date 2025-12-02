def solution(inputText):
    result = ""
    for c in inputText:
        if not c.isalpha():
            result += "".join(c)
        else:
            if c.islower():
                result += "".join(c.upper())
            else:
                result += "".join(c.lower())
    return result
# or just return inputText.swapcase()

if __name__ == "__main__":
    print(solution("Hello, World!"))