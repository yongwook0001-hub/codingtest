def solution(n):
    MOD = 1000000007

    # dp[i] = 2 x i 를 채우는 방법의 수
    # 맨 오른쪽이 세로 타일 1개면 2 x (i-1), 가로 타일 2개를 쌓았으면 2 x (i-2)
    # -> dp[i] = dp[i-1] + dp[i-2]  (멀리 뛰기와 같은 점화식)
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = (dp[i - 1] + dp[i - 2]) % MOD

    return dp[n]
