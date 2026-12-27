def solution(n):
    answer = n

    # n을 2진수로 바꿨을 때 1의 개수 ('0b'에는 1이 없어서 [2:] 없이도 결과 같음)
    ncount = bin(n).count('1')   # count 안에는 정수 1이 아니라 문자열 '1'
    acount = 0                   # while 조건에서 쓰기 전에 미리 초기화

    # n보다 큰 수 중 1의 개수가 같은 첫 번째 수 찾기
    while ncount != acount:
        answer += 1
        acount = bin(answer).count('1')

    return answer
