from collections import Counter

def solution(str1, str2):

    # 문자열 -> 두 글자씩 끊은 조각 리스트 (영문자로만 된 조각만)
    def make_pairs(s):
        pairs = []
        s = s.lower()                   # 대소문자 구분 없음

        for i in range(len(s) - 1):
            pair = s[i:i + 2]
            if pair.isalpha():
                pairs.append(pair)
        return pairs

    # 중복을 허용하는 다중집합 -> 조각별 개수를 세는 Counter
    A = Counter(make_pairs(str1))
    B = Counter(make_pairs(str2))

    a = sum((A & B).values())   # 교집합 원소 수 (조각별 작은 개수)
    b = sum((A | B).values())   # 합집합 원소 수 (조각별 큰 개수)

    # 둘 다 공집합이면 유사도 1
    if b == 0:
        return 65536

    # 곱하기를 먼저 하고 // 로 나누면 실수 오차 없이 소수점 버림
    return a * 65536 // b
