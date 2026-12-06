from collections import defaultdict
import math

def bfs(src: int, dest: int, edges):
  i = 1
  ret = {src: 0}
  buf = set([src])
  prevs = {}
  buf_next = set()
  while buf:
    for x in buf:
      for e in edges[x]:
        if e in ret: continue
        ret[e] = i
        prevs[e] = x
        buf_next.add(e)
    if dest in prevs: break
    i += 1
    buf = buf_next
    buf_next = set()
  path = []
  cur = dest
  while cur != src:
    path.append(cur)
    cur = prevs[cur]
  path.append(src)
  path.reverse()
  return path

def try_orient(topleft: int, topright: int, edges):
  coords = {}
  N = int(math.sqrt(len(edges)))
  seen = set()
  for row in range(N):
    path = bfs(topleft, topright, edges)
    if len(path) != 41: return
    for i, x in enumerate(path):
      coords[x] = (row, i)
      assert(not(x in seen))
      seen.add(x)
    for y in edges[topleft]:
      if y in seen: continue
      topleft = y
    for y in edges[topright]:
      if y in seen: continue
      topright = y
  # calibrate
  diff_x = 47 - coords[1][0]
  diff_y = 30 - coords[1][1]
  for x in coords:
    coords[x] = (coords[x][0] + diff_x, coords[x][1] + diff_y)
  if coords[1] != (47, 30): return
  if coords[2] != (29, 59): return
  if coords[3] != (56, 35): return
  return coords[2026]

def solve(inp: list[str]):
  edges = defaultdict(lambda: set())
  for ln in inp:
    ln = ln.split("-")
    edges[int(ln[0])] = set([int(x) for x in ln[1].split(",")])
  for x in list(edges.keys()):
    for y in edges[x]:
      edges[y].add(x)
  for x in edges:
    edges[x] = list(edges[x])
  corners = []
  for x in edges:
    if len(edges[x]) == 2:
      corners.append(x)
  assert(len(corners) == 4)
  try_orient(1648, 530, edges)
  for c1 in corners:
    for c2 in corners:
      if c1 == c2: continue
      ans = try_orient(c1, c2, edges)
      if ans: return ans
