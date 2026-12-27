def solution(s):
    # "1 2 3 4" -> 공백 기준으로 자르고 -> 각 원소를 정수로 변환
    arr = list(map(int, s.split()))

    # 정수끼리 min, max를 구한 뒤 다시 문자열로 바꿔서 공백으로 이어 붙이기
    # (문자열끼리 비교하면 "10" < "9" 처럼 사전 순으로 비교되므로 꼭 int로 변환)
    return str(min(arr)) + ' ' + str(max(arr))
