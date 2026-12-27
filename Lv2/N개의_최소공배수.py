def solution(arr):

    # 최대공약수: 유클리드 호제법
    def gcd(a, b):
        while b != 0:               # 나머지가 0이 될 때까지
            a, b = b, a % b         # (a, b) -> (b, a를 b로 나눈 나머지)
        return a                    # b가 0이 됐을 때의 a가 최대공약수

    # 최소공배수: 두 수의 곱 / 최대공약수
    def lcm(a, b):
        return a * b // gcd(a, b)

    answer = 1                      # 1과 어떤 수의 최소공배수는 그 수 자체 -> 시작값
    for x in arr:
        answer = lcm(answer, x)     # 지금까지의 결과와 다음 숫자를 차례로 합침

    return answer
