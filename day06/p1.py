from collections import defaultdict

def bfs(src: int, edges):
  i = 1
  ret = {src: 0}
  buf = set([src])
  buf_next = set()
  while buf:
    for x in buf:
      for e in edges[x]:
        if e in ret: continue
        ret[e] = i
        buf_next.add(e)
    i += 1
    buf = buf_next
    buf_next = set()
  return ret

def solve(inp: list[str]):
  edges = defaultdict(lambda: set())
  for ln in inp:
    ln = ln.split("-")
    edges[int(ln[0])] = set([int(x) for x in ln[1].split(",")])
  for x in list(edges.keys()):
    for y in edges[x]:
      edges[y].add(x)
  mem = []
  for x in edges:
    if len(edges[x]) == 2:
      ans = bfs(x, edges)
      assert(len(ans)) == len(edges)
      mem.append(bfs(x, edges))
  for m in mem:
    for x in m:
      if all([mm[x] == m[x] for mm in mem]):
        return x
