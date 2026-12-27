def solution(numbers):
    answer = []

    # 숫자가 최대 10^15라 하나씩 올려 보며 비교하면 시간 초과 -> 규칙으로 바로 계산
    for x in numbers:
        if x % 2 == 0:
            # 짝수: 맨 끝 비트가 0 -> 1로 바꾸면 1개만 다르고 가장 작은 수
            answer.append(x + 1)
        else:
            # 홀수: 가장 오른쪽 '0'을 찾아서 "01" -> "10" 으로 바꾸기
            b = '0' + bin(x)[2:]          # 앞에 0을 붙여서 1111 같은 수도 0이 있게
            i = b.rfind('0')              # 가장 오른쪽 '0'의 위치
            b = b[:i] + '10' + b[i + 2:]  # 그 0을 1로, 바로 오른쪽 1을 0으로
            answer.append(int(b, 2))      # 2진수 문자열 -> 정수

    return answer
