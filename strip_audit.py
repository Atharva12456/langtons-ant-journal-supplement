from collections import deque
# Heading at arrival: north, east, south, west.
X = (0, 1, 0, -1)
T = (1, 1, -1, -1)
def audit(w,c):
    def entries(side,b=0,seen=0):
        if side < 0:
            return [(b,seen,0,t,1) for t in range(2,w+1,2)]
        return [(b,seen,c-1,t,3) for t in range(0,w,2)]
    queue=deque(entries(-1))
    visited=set(queue)
    counts={"left":0,"right":0,"returns":0,"cycles":0,"repeat_rail":0,"escape_strip":0}
    while queue:
        bits,rails,x,t,h=queue.popleft()
        local=set()
        while 0<=x<c and 0<=t<=w:
            state=bits,rails,x,t,h
            if state in local:
                counts["cycles"]+=1
                break
            local.add(state)
            bit=1<<(x*(w+1)+t)
            if t in (0,w):
                if rails&bit:
                    counts["repeat_rail"]+=1
                    break
                rails|=bit
            h=(h+(-1 if bits&bit else 1))%4
            bits^=bit
            x+=X[h]
            t+=T[h]
        else:
            if not 0<=t<=w:
                counts["escape_strip"]+=1
                continue
            left=x<0
            counts["left" if left else "right"]+=1
            for nxt in entries(-1 if left else 1,bits,rails):
                counts["returns"]+=1
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
    return len(visited), counts
for w,c in [(4,3),(4,4),(6,5),(6,6),(8,7),(8,8)]:
    print(w,c,audit(w,c),flush=True)
