'''
    cache miss:
        실행시간 += 5
        if cache 길이 <= cache size:
            cache append
        else
            cache popleft
            cache append
    cache hit:
        실행시간 += 1
        cache 인덱스 찾기
        나머지 땡기고 마지막에 삽입
'''

def solution(cacheSize, cities):
    answer = 0
    cache = []
    
    
    for city in cities:
        city = city.upper()
        # print("before : ", city, cache)
        if city not in cache:
            answer += 5
            if cache and len(cache) >= cacheSize:
                cache.pop(0)
            if cacheSize > 0:
                cache.append(city)
        else:
            answer += 1
            if len(cache) >= 2:
                idx = cache.index(city)
                cache = cache[:idx] + cache[idx+1:] + [city]
        
        # print("after : ", city, cache)

    return answer


if __name__ == "__main__":
    test_cases = [
        (3, ["Jeju", "Pangyo", "Seoul", "NewYork", "LA", "Jeju", "Pangyo", "Seoul", "NewYork", "LA"],                                50),
        (3, ["Jeju", "Pangyo", "Seoul", "Jeju", "Pangyo", "Seoul", "Jeju", "Pangyo", "Seoul"],                                        21),
        (2, ["Jeju", "Pangyo", "Seoul", "NewYork", "LA", "SanFrancisco", "Seoul", "Rome", "Paris", "Jeju", "NewYork", "Rome"],         60),
        (5, ["Jeju", "Pangyo", "Seoul", "NewYork", "LA", "SanFrancisco", "Seoul", "Rome", "Paris", "Jeju", "NewYork", "Rome"],         52),
        (2, ["Jeju", "Pangyo", "NewYork", "newyork"],                                                                                  16),
        (0, ["Jeju", "Pangyo", "Seoul", "NewYork", "LA"],                                                                             25),
    ]

    for i, (cacheSize, cities, expected) in enumerate(test_cases, 1):
        result = solution(cacheSize, cities)
        status = "O" if result == expected else "X"
        print(f"[{status}] case {i}: {result} (expected {expected})")