def solution(k, tangerine):
    answer = 0

    # 1) 크기별 개수 세기 (딕셔너리 = Java의 HashMap)
    count = {}
    for v in tangerine:
        if v in count:
            count[v] += 1
        else:
            count[v] = 1

    # 2) 개수만 꺼내서 많은 순으로 정렬 (sorted는 새 리스트를 돌려주므로 변수에 받기)
    sizes = sorted(count.values(), reverse=True)

    # 3) 많은 크기부터 고르면 종류 수가 최소 (그리디)
    for i in sizes:
        k -= i
        answer += 1
        if k <= 0:
            return answer

    return answer
