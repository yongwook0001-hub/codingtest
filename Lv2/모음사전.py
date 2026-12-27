def solution(word):
    vowels = ['A', 'E', 'I', 'O', 'U']
    count = 0
    answer = 0
    found = False

    def dfs(current):
        nonlocal count, answer, found

        # 이미 답을 찾았거나 길이가 5를 넘으면 더 진행하지 않음
        if found or len(current) > 5:
            return

        # 빈 문자열("")은 사전에 없으므로 제외하고, 생성된 단어마다 순서 증가
        if current != "":
            count += 1
            if current == word:
                answer = count
                found = True
                return

        # 'A' -> 'E' -> 'I' -> 'O' -> 'U' 순으로 한 글자씩 뒤에 붙이기
        # 재귀가 끝나면 호출한 함수의 for문으로 돌아가 다음 글자를 시도 (백트래킹)
        for ch in vowels:
            dfs(current + ch)

    dfs("")
    return answer
