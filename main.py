import os
import sys
from _heapq import heappop, heappush, heapify


def solve(data):
    ints = list(map(int, data.split()))
    if not ints:
        return ""
    p = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(ints[0]):
        n = ints[p]
        m = ints[p + 1]
        s = ints[p + 2]
        p += 3
        hubs = ints[p:p + s]
        p += s
        if s == n:
            p += 3 * m
            out.append(f"{n} 0")
            continue
        if m == 0:
            out.append(f"{s} 0")
            continue
        adj = [[] for _ in range(n)]
        seg = ints[p:p + 3 * m]
        p += 3 * m
        for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
            adj[u].append((w << 13) | v)
        inf = 1 << 62
        dist = [inf] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        reach = 0
        total = 0
        while heap:
            key = pop(heap)
            u = key & 8191
            d = key >> 13
            if d == dist[u]:
                reach += 1
                total += d
                for e in adj[u]:
                    v = e & 8191
                    nd = d + (e >> 13)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        out.append(f"{reach} {total}")
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        answer = solve(data)
        stem = name.rsplit(".", 1)[0] if "." in name else name
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        with open("/output/" + stem + ".out", "w") as f:
            f.write(answer)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
