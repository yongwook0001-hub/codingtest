def solution(n, t, m, p):
    # n진법(2~16), 미리 구할 숫자 개수 t, 인원 m, 튜브의 순서 p
    digits = "0123456789ABCDEF"     # 나머지 10~15 -> A~F (대문자)

    # 10진수 -> n진수 문자열
    def convert(num, n):
        if num == 0:
            return "0"
        result = ''
        while num > 0:
            rest = num % n                  # 가장 작은 자리부터 나옴
            result = digits[rest] + result  # 앞에 붙이면 거꾸로 읽기가 자동으로 됨
            num //= n
        return result

    # 게임에서 나오는 숫자를 한 줄로 이어 붙이기 (t x m 글자면 충분)
    game = ""
    num = 0
    while len(game) < t * m:
        game += convert(num, n)
        num += 1

    # p번째(인덱스 p-1)부터 m칸씩 건너뛰면 튜브 차례 -> 그중 앞에서 t개
    return game[p - 1::m][:t]
