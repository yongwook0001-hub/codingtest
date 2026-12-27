def solution(n, words):
    visited = []    # 지금까지 나온 단어

    for idx, word in enumerate(words):
        # 번호 = idx % n + 1, 차례 = idx // n + 1

        # 1) 이미 나온 단어면 탈락
        if word in visited:
            return [idx % n + 1, idx // n + 1]

        # 2) 첫 단어가 아니고, 앞 단어의 끝 글자와 내 첫 글자가 다르면 탈락
        if idx > 0 and words[idx - 1][-1] != word[0]:
            return [idx % n + 1, idx // n + 1]

        # 3) 통과한 단어만 기록
        visited.append(word)

    # 아무도 탈락하지 않음
    return [0, 0]
