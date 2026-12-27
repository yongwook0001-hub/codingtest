def solution(m, n, board):

    grid = [list(row) for row in board]     # 문자열은 수정이 안 되므로 2차원 리스트로
    answer = 0

    while True:
        # 1) 지울 칸 찾기: 겹치는 2x2가 있으므로 바로 지우지 않고 좌표를 set에 모음
        remove = set()
        for i in range(m - 1):              # 아래 칸을 봐야 하니까 m-1까지
            for j in range(n - 1):          # 오른쪽 칸을 봐야 하니까 n-1까지
                b = grid[i][j]
                if b and (b == grid[i][j + 1] and b == grid[i + 1][j] and b == grid[i + 1][j + 1]):
                    remove.add((i, j))
                    remove.add((i, j + 1))
                    remove.add((i + 1, j))
                    remove.add((i + 1, j + 1))

        # 2) 지울 게 없으면 끝
        if not remove:
            break

        # 3) 한꺼번에 지우기 (set이라 겹친 칸은 한 번만 셈)
        answer += len(remove)
        for i, j in remove:
            grid[i][j] = ''

        # 4) 블록 떨어뜨리기 (열마다)
        for j in range(n):
            block = []
            for i in range(m):
                if grid[i][j] != '':        # 남은 블록만 위에서부터 모으기
                    block.append(grid[i][j])

            block = [''] * (m - len(block)) + block     # 모자란 만큼 위쪽을 빈칸으로

            for i in range(m):              # 다시 넣기 -> 블록이 아래로 몰림
                grid[i][j] = block[i]

    return answer
