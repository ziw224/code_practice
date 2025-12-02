def solution(paragraphs, width):
    result = []
    for paragraph in paragraphs:
        current_line = []
        current_length = 0
        for chunk in paragraph:
            chunk_length = len(chunk)
            if current_line:
                needed_length = current_length + 1 + chunk_length
            else:
                needed_length = chunk_length
            if needed_length <= width:
                current_line.append(chunk)
                current_length = needed_length
            else:
                line = center_align(' '.join(current_line), width)
                result.append(line)
                current_line = [chunk]
                current_length = chunk_length
        
        line = center_align(' '.join(current_line), width)
        result.append(line)
    boarder = '*' * (width + 2)
    result.insert(0, boarder)
    result.append(boarder)

    for i in range(1, len(result)-1):
        result[i] = '*' + result[i] + '*'
    
    return result

def center_align(text, width):
    leftover = width - len(text)
    if leftover == 0:
        return text
    left_space = leftover // 2
    right_space = leftover - left_space
    return ' ' * left_space + text + ' ' * right_space

if __name__ == "__main__":
    ps = [
        ["hello", "world"],
        ["How", "areYou", "doing"],
        ["Please look", "and align", "to center"]
    ]
    out = solution(ps, 16)
    for line in out:
        print(line)