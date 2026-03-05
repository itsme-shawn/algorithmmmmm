# 곡괭이 하나 당 5개 광물 묶음
# 돌 곡괭이 기준으로 점수를 매김
# 피로도 합이 높은 그룹부터 다이아 -> 철 -> 돌 곡괭이 할당
# 곡괭이 개수 합 * 5 가 최대 광물 개수

import heapq as hq

TYPE = {"diamond": 0, "iron": 1, "stone": 2}
INFO = [
    [1,1,1],
    [5,1,1],
    [25,5,1]
]

def solution(picks, minerals):
    minerals = minerals[:sum(picks)*5]
    print("minerals", minerals)
    answer = 0
    parts_num = len(minerals) // 5 if len(minerals) % 5 == 0 else len(minerals) // 5 + 1
    parts = [0] * parts_num
    scores = []
    for i in range(parts_num):
        parts[i] = minerals[i*5 : i*5+5]
        score = 0
        for m_type in parts[i]:
            if m_type == "diamond": score += 25
            elif m_type == "iron": score += 5
            else: score += 1
    
        hq.heappush(scores, (-score,i)) # score 가 높은 것(=피로도 많이드는 것)부터 정렬
    
    print(parts, scores)
    
    while scores:
        _ , i =hq.heappop(scores)
        if picks[0]:
            for m in parts[i]:
                answer += INFO[0][TYPE[m]]
            picks[0] -= 1
        elif picks[1]:
            for m in parts[i]:
                answer += INFO[1][TYPE[m]]
            picks[1] -= 1
        elif picks[2]:
            for m in parts[i]:
                answer += INFO[2][TYPE[m]]
            picks[2] -= 1
        

    
    return answer