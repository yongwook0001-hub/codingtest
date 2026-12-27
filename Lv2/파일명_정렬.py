def solution(files):
    # 정렬 기준: 1. HEAD (대소문자 구분 없음) 2. NUMBER (숫자 크기) 3. 둘 다 같으면 입력 순서
    answer = []

    # 파일을 HEAD, NUMBER, TAIL로 분리
    for file in files:
        for c in file:
            if c.isdigit():
                i = file.index(c)       # 첫 숫자 위치 = NUMBER 시작
                j = i
                # 범위 검사를 먼저, NUMBER는 최대 5글자
                while j < len(file) and file[j].isdigit() and j - i < 5:
                    j += 1              # 반복이 끝나면 j는 숫자 바로 다음 칸

                Head, Number, Tail = file[:i], file[i:j], file[j:]
                answer.append([Head, Number, Tail])
                break

    # (소문자 HEAD, 정수 NUMBER) 튜플로 1순위, 2순위 비교
    # 파이썬 정렬은 안정 정렬이라 둘 다 같으면 원래 순서가 유지됨
    answer.sort(key=lambda x: (x[0].lower(), int(x[1])))

    # HEAD + NUMBER + TAIL 을 다시 이어서 원래 파일명으로
    return [h + num + t for h, num, t in answer]
