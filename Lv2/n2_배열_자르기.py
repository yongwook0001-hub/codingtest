def solution(n, left, right):
    answer = []

    # n이 최대 1천만이라 n x n 배열을 만들면 메모리, 시간 초과
    # -> 필요한 칸(left ~ right)만 규칙으로 바로 계산
    for k in range(left, right + 1):
        i = k // n      # 펼친 인덱스 k의 원래 행
        j = k % n       # 펼친 인덱스 k의 원래 열

        # (i, j) 칸의 값 = 행과 열 중 큰 쪽 + 1
        answer.append(max(i, j) + 1)

    return answer
