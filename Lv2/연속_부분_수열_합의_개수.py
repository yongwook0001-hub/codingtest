def solution(elements):
    n = len(elements)
    s = set()       # 서로 다른 합만 남기기 (중복은 자동으로 버려짐)

    for i in range(n):              # 시작 위치
        c = 0                       # 이번 시작점의 누적합
        for j in range(n):          # j개째 원소 추가 (길이 1 ~ n)
            # 원형 수열: 끝을 넘으면 % n 으로 처음으로 돌아감
            c += elements[(i + j) % n]
            s.add(c)

    return len(s)
