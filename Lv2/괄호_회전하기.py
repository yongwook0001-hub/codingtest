def solution(s):

    # 스택으로 올바른 괄호인지 검사
    def is_valid(t):
        pair = {')': '(', ']': '[', '}': '{'}   # 닫는 괄호 -> 짝이 되는 여는 괄호
        stack = []

        for c in t:
            # 스택이 비어 있지 않고(안전 검사 먼저), 맨 위가 c의 짝이면 제거
            if stack and c in pair and stack[-1] == pair[c]:
                stack.pop()
            else:
                stack.append(c)

        # 전부 짝이 맞으면 스택이 비어 있음
        return not stack

    answer = 0
    for x in range(len(s)):
        rotated = s[x:] + s[:x]     # x칸 왼쪽으로 회전
        if is_valid(rotated):
            answer += 1

    return answer
