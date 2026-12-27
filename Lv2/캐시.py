def solution(cacheSize, cities):
    answer = 0
    cache = []      # 앞 = 가장 오래전에 사용, 뒤 = 가장 최근에 사용 (LRU)

    for city in cities:
        city = city.lower()     # 대소문자 구분 없음 (결과를 다시 받아야 함)

        if city in cache:       # cache hit
            answer += 1
            cache.remove(city)  # 옛날 자리를 지우고 아래에서 맨 뒤로 다시 추가 -> 최신으로
        else:                   # cache miss
            answer += 5

        cache.append(city)

        # 캐시 크기를 넘으면 가장 오래된 것(맨 앞) 버리기
        # cacheSize가 0이면 넣자마자 버려져서 전부 miss로 처리됨
        if len(cache) > cacheSize:
            cache.pop(0)

    return answer
