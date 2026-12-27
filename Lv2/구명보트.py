def solution(people, limit):
    answer = 0                 # 필요한 보트 수
    people.sort()              # 가벼운 순으로 정렬

    i = 0                      # 앞 포인터: 아직 안 탄 사람 중 가장 가벼운 사람
    j = len(people) - 1        # 뒤 포인터: 아직 안 탄 사람 중 가장 무거운 사람

    # i와 j 사이에 있는 사람 = 아직 안 탄 사람, 한 번 반복할 때마다 보트 한 대 출발
    # 두 포인터가 조건에 따라 따로 움직이므로 for문이 아니라 while문
    while i <= j:
        # 가장 가벼운 사람 + 가장 무거운 사람이 같이 탈 수 있으면
        if people[i] + people[j] <= limit:
            i += 1             # 가벼운 사람도 이번 보트에 탔으니 다음 사람으로

        # 무거운 사람은 (혼자든 같이든) 이번 보트에 무조건 탐
        j -= 1

        answer += 1

    return answer
