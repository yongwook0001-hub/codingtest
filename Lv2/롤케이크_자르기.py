from collections import Counter

def solution(topping):
    answer = 0

    left = set()                 # 철수: 지금까지 받은 토핑 종류 (넣기만 하므로 set)
    right = Counter(topping)     # 동생: 처음엔 전부 -> {토핑: 개수} (빼야 하므로 개수를 셈)

    # 매번 양쪽을 새로 만들면 O(n^2) -> 토핑을 하나씩 왼쪽으로 옮기며 갱신 O(n)
    for t in topping:
        left.add(t)

        right[t] -= 1
        if right[t] == 0:        # 개수가 0이 되면 그 종류가 사라진 것 -> 키 삭제
            del right[t]         # 안 지우면 len(right)가 사라진 종류까지 셈

        if len(left) == len(right):
            answer += 1

    return answer
