from collections import deque

def solution(queue1, queue2):
    q1, q2 = deque(queue1), deque(queue2)
    sum1, sum2 = sum(q1), sum(q2)

    # 전체 합이 홀수면 반으로 나눌 수 없음
    if (sum1 + sum2) % 2 == 1:
        return -1

    limit = 3 * len(q1)              # 이만큼 옮겨도 안 되면 불가능
    for count in range(limit + 1):
        if sum1 == sum2:             # 합이 같아지면 지금까지 옮긴 횟수가 답
            return count

        # 합이 큰 쪽에서 꺼내서 작은 쪽에 넣기 (합은 매번 sum()하지 않고 바뀐 만큼만 갱신)
        if sum1 > sum2:
            x = q1.popleft()
            q2.append(x)
            sum1 -= x
            sum2 += x
        else:
            x = q2.popleft()
            q1.append(x)
            sum2 -= x
            sum1 += x

    return -1                        # 제한 안에 못 맞추면 불가능
