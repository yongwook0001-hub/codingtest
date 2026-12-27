def solution(triangle):
    n = len(triangle)

    # triangle 자체를 dp 표로 사용
    # triangle[r][c] = 꼭대기에서 (r, c)까지 내려오는 경로의 최대 합
    # 꼭대기(0줄)는 위가 없으니 원래 값 그대로 -> 1줄부터 시작
    for r in range(1, n):
        for c in range(r + 1):              # r줄에는 칸이 r+1개
            if c == 0:
                # 왼쪽 끝: 바로 위(c)에서만 내려올 수 있음
                triangle[r][c] += triangle[r - 1][c]
            elif c == r:
                # 오른쪽 끝: 왼쪽 위(c-1)에서만 내려올 수 있음
                triangle[r][c] += triangle[r - 1][c - 1]
            else:
                # 가운데: 왼쪽 위(c-1), 바로 위(c) 중 더 큰 쪽에서 내려옴
                triangle[r][c] += max(triangle[r - 1][c - 1], triangle[r - 1][c])

    # 맨 아랫줄의 최댓값이 정답
    return max(triangle[-1])
