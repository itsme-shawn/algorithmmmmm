import heapq as hq

def solution(N, road, K):
    answer = 0
    
    graph = [[] for _ in range(N+1)]

    for s,e,w in road:
        graph[s].append((e,w))
        graph[e].append((s,w))
        
    print(graph)
        
    heap = []
    dist = [float('inf')] * (N+1)
    start = 1
    dist[start] = 0
    heap = [(0,start)]
    
    
    while heap:
        cur_dist, cur = hq.heappop(heap)
        if cur_dist > dist[cur]: # 방문 처리 효과
            continue
        for nxt, nxt_dist in graph[cur]:
            if cur_dist + nxt_dist < dist[nxt]:
                dist[nxt] = cur_dist + nxt_dist
                hq.heappush(heap, (dist[nxt], nxt))
    
    # print(dist)
    for d in dist:
        if d <= K : answer += 1
            
    return answer