import math

def solution(fees, records):
    b_time, b_fee, unit_time, unit_fee = fees   # 기본 시간, 기본 요금, 단위 시간, 단위 요금

    # "HH:MM" -> 분 단위 숫자
    def to_min(t):
        hour, m = map(int, t.split(":"))
        return hour * 60 + m

    in_time = {}    # 지금 주차 중인 차: {차량번호: 입차 시각(분)}
    total = {}      # 차량별 누적 주차 시간: {차량번호: 분}

    # 1) 기록을 하나씩 처리
    for r in records:
        time, car, kind = r.split()       # "05:34 5961 IN" -> "05:34", "5961", "IN"
        now = to_min(time)

        if kind == "IN":
            in_time[car] = now
        else:
            # 같은 차가 여러 번 들어왔다 나갈 수 있으므로 누적 (get: 없으면 0)
            total[car] = total.get(car, 0) + (now - in_time[car])
            del in_time[car]

    # 2) 나가는 기록이 없는 차 -> 23:59에 나간 것으로 처리
    end = to_min("23:59")
    for car in in_time:
        total[car] = total.get(car, 0) + end - in_time[car]

    # 3) 차량 번호 순으로 요금 계산
    answer = []
    for car in sorted(total):
        t = total[car]
        if t <= b_time:
            fee = b_fee
        else:
            # 초과 시간을 단위 시간으로 나눈 "단위 개수"만 올림
            fee = b_fee + math.ceil((t - b_time) / unit_time) * unit_fee
        answer.append(fee)

    return answer
