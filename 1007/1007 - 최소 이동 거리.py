from heapq import heappop, heappush

T = int(input())

for tc in range(1, T + 1):
    N, E = map(int, input().split())

    G = [[] for _ in range(N + 1)]

    for _ in range(E):
        s, e, w = map(int, input().split())
        G[s].append((e, w))

    INF = 1e9
    D = [INF] * (N + 1)

    def dijkstra(s):
        heap = []
        heappush(heap, (0, s))
        D[s] = 0

        while heap:
            w, v = heappop(heap)

            if w > D[v]:
                continue

            for nv, nw in G[v]:
                new_distance = w + nw

                if new_distance < D[nv]:
                    D[nv] = new_distance
                    heappush(heap, (new_distance, nv))

    dijkstra(0)

    print(f"#{tc} {D[N]}")