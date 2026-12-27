def solution(n, a, b):
    answer = 0              # 지금까지 진행한 라운드 수

    # 몇 라운드 만에 만날지 미리 모르므로 while
    # a와 b가 같은 경기를 하면 다음 라운드에서 같은 번호를 받음
    while a != b:
        # 이기면 다음 라운드 번호: 1,2 -> 1 / 3,4 -> 2 / ...
        a = (a + 1) // 2
        b = (b + 1) // 2
        answer += 1

    return answer
