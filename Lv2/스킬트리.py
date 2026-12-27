def solution(skill, skill_trees):
    answer = 0

    for tree in skill_trees:
        # 선행 스킬에 해당하는 글자만 배운 순서대로 남기기
        t = ''
        for c in tree:
            if c in skill:
                t += c

        # 남긴 문자열이 skill의 앞부분과 같으면 순서대로 배운 것
        # ("CBD"에서 "CB"는 OK, "BD"나 "CD"는 순서가 틀림, ""는 하나도 안 배운 경우로 OK)
        if skill.startswith(t):
            answer += 1

    return answer
