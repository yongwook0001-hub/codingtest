def solution(s):
    stack = []

    for l in s:
        # 스택이 비어 있지 않고(안전 검사를 왼쪽에), 맨 위가 지금 문자와 같으면 짝 -> 제거
        # 지금 문자는 스택에 넣기 "전에" 비교해야 함
        if stack and stack[-1] == l:
            stack.pop()
        else:
            stack.append(l)

    # 전부 짝지어 제거되면 스택이 비어 있음
    return 1 if not stack else 0
