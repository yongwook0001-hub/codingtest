def solution(want, number, discount):
    answer = 0

    # 가입일 i를 하루씩 옮겨 가며 검사
    for i in range(len(discount)):
        # 남은 날이 10일 미만이면 이후 가입일도 전부 10일 미만 -> 종료
        if len(discount) - i < 10:
            break

        # 이번 가입일 전용 "남은 수량" (원본 number가 줄어들지 않게 [:]로 복사)
        remain = number[:]

        # i일부터 10일 동안의 할인 상품을 하나씩 확인
        for item in discount[i:i + 10]:
            if item in want:
                wh = want.index(item)     # want에서의 위치 = remain에서도 같은 위치
                remain[wh] -= 1

        # 10일을 다 본 뒤, 원하는 수량을 전부 채웠으면 가입 가능한 날
        if max(remain) <= 0:
            answer += 1

    return answer
