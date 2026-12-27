def solution(s):
    delcount = 0    # 지금까지 지운 0의 개수
    ncount = 0      # 이진 변환 횟수

    # s는 문자열이므로 정수 1이 아니라 문자열 "1"과 비교
    while s != "1":
        # 1) 0의 개수를 세고 0을 모두 제거
        delcount += s.count('0')
        s = s.replace('0', '')      # 문자열 메서드는 결과를 변수에 다시 받아야 함

        # 2) 남은 문자열의 길이를 2진수 문자열로 변환 ('0b' 접두사 제거)
        s = bin(len(s))[2:]

        ncount += 1

    return [ncount, delcount]
