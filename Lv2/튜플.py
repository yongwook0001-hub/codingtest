def solution(s):
    # 1) 파싱: "{{2},{2,1},{2,1,3}}" -> [[2], [2,1], [2,1,3]]
    groups = []
    for part in s[2:-2].split("},{"):                   # 바깥 "{{", "}}" 떼고 "},{" 로 자르기
        groups.append(list(map(int, part.split(","))))  # "2,1,3" -> [2, 1, 3]

    # 2) 집합 크기(길이)가 작은 것부터 정렬
    groups.sort(key=len)

    # 3) 작은 집합부터 보면서, 처음 등장하는 숫자를 차례로 추가
    answer = []
    for g in groups:
        for x in g:
            if x not in answer:      # 아직 튜플에 없는 숫자 = 이번에 새로 추가된 원소
                answer.append(x)

    return answer
