def solution(x, y, n):
    # dp[v] = x에서 v를 만드는 최소 연산 횟수 (인덱스 = 숫자, 값 = 횟수)
    INF = 1000001                   # "아직 못 만듦" 표시 (실제 연산 횟수보다 무조건 큼)
    dp = [INF] * (y + 1)            # 인덱스 0 ~ y 를 쓰기 위해 y + 1 칸
    dp[x] = 0

    # 세 연산 모두 숫자를 키우기만 하므로 작은 숫자부터 채우면 됨
    for i in range(x, y + 1):
        if dp[i] == INF:            # x에서 만들 수 없는 숫자는 건너뜀
            continue
        for j in (i + n, i * 2, i * 3):
            if j <= y:
                # i까지 온 횟수 + 연산 1번, 이미 더 적게 왔으면 유지
                dp[j] = min(dp[j], dp[i] + 1)

    if dp[y] == INF:
        return -1
    return dp[y]
