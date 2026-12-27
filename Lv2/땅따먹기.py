def solution(land):
    n = len(land)              # 행 수

    # land 자체를 dp 표로 사용
    # land[i][j] = (i행, j열)을 밟았을 때까지의 최대 점수
    # 0행은 위가 없으니 그대로 -> 1행부터
    for i in range(1, n):
        for j in range(4):     # 열은 항상 4개
            # 윗줄에서 같은 열(j)만 빼고 나머지 3칸 중 최댓값
            # [:j] = j 왼쪽, [j+1:] = j 오른쪽 -> + 로 이어 붙여 리스트 하나로
            land[i][j] += max(land[i - 1][:j] + land[i - 1][j + 1:])

    # 마지막 줄의 최댓값이 정답
    return max(land[-1])
