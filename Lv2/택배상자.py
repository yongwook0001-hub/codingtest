def solution(order):
    idx = 0             # 지금 트럭에 실어야 할 상자가 order의 몇 번째인지 (= 실은 개수)
    n = len(order)
    stack = []          # 보조 컨테이너 벨트 (맨 위만 꺼낼 수 있음)

    # 메인 벨트는 1번부터 순서대로 나오므로 리스트 없이 range로 충분
    for box in range(1, n + 1):
        stack.append(box)   # 일단 보조 벨트에 올림 (바로 싣는 것과 결과가 같음)

        # 맨 위가 지금 실어야 할 상자면 연달아 꺼내서 싣기
        # pop하다 스택이 비면 stack[-1]에서 에러가 나므로 stack 검사를 먼저
        while stack and stack[-1] == order[idx]:
            stack.pop()
            idx += 1

    return idx
