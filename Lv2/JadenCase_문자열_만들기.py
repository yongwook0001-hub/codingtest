def solution(s):
    words = []

    # split(' '): 공백이 여러 개 연속돼도 빈 문자열('')로 남겨서 공백 개수를 유지
    # (split()을 쓰면 연속 공백이 사라져서 틀림)
    case = s.split(' ')

    for v in case:
        # 첫 글자는 대문자, 나머지는 소문자
        # v[0] 대신 v[:1] 을 쓰면 빈 문자열이어도 에러가 나지 않음
        words.append(v[:1].upper() + v[1:].lower())

    # 단어들 "사이에만" 공백을 넣어서 원래 공백 구조 그대로 복원
    return " ".join(words)
