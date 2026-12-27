def solution(record):
    # 메시지에는 그 사람의 "마지막" 닉네임이 들어가므로 두 번 훑기

    # 1) 첫 번째 훑기: uid별 최종 닉네임 (같은 uid면 덮어써서 마지막 값만 남음)
    nick = {}
    for r in record:
        parts = r.split()               # Leave는 단어 2개, Enter/Change는 3개
        if parts[0] in ("Enter", "Change"):
            nick[parts[1]] = parts[2]

    # 2) 두 번째 훑기: Enter, Leave만 메시지로 만들기 (Change는 메시지 없음)
    answer = []
    for r in record:
        parts = r.split()
        uid = parts[1]
        if parts[0] == "Enter":
            answer.append(nick[uid] + "님이 들어왔습니다.")
        elif parts[0] == "Leave":
            answer.append(nick[uid] + "님이 나갔습니다.")

    return answer
