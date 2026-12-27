def solution(n):
    answer = 0

    # 시작 숫자 i를 정하고, i부터 연속된 자연수를 더해 보기
    for i in range(1, n + 1):
        total = 0
        for j in range(i, n + 1):
            total += j

            if total == n:      # 합이 n이면 경우의 수 +1
                answer += 1
                break
            if total > n:       # 자연수 합은 커지기만 하므로 n을 넘으면 더 볼 필요 없음 (가지치기)
                break

    return answer
