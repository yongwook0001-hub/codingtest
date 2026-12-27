def solution(dirs):
    # 방향별 이동량 (순서: U, D, L, R)
    dx = [0, 0, -1, 1]
    dy = [1, -1, 0, 0]
    order = "UDLR"            # order.index('L') -> 2 -> dx[2], dy[2]

    x, y = 0, 0               # 현재 위치
    roads = set()             # 지나간 "길" 저장 (점이 아니라 길을 세는 문제)

    for d in dirs:
        k = order.index(d)
        nx, ny = x + dx[k], y + dy[k]         # 이동할 다음 위치

        # 좌표 평면(-5 ~ 5)을 벗어나는 명령은 무시
        if nx < -5 or nx > 5 or ny < -5 or ny > 5:
            continue

        # (0,0)->(0,1) 과 (0,1)->(0,0) 은 같은 길 -> 양방향 모두 넣고 마지막에 2로 나눔
        roads.add((x, y, nx, ny))
        roads.add((nx, ny, x, y))

        x, y = nx, ny                         # 실제로 이동

    return len(roads) // 2
