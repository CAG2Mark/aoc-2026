def solve(inp: list[str]):
  N = len(inp)
  assert(len(inp[0])) == N
  print(N)
  cnt = 0
  seen = set()
  def good(p): return 0 <= p[0] < N and 0 <= p[1] < N
  def get(p): return inp[p[0]][p[1]]
  for i in range(N):
    for j in range(N):
      for x in range(N):
        for y in range(N):
          if x == 0 and y == 0: continue
          A = (i, j)
          B = (i + x, j + y)
          C = (i - y, j + x)
          D = (i + x - y, j + y + x)
          if good(A) and good(B) and good(C) and good(D):
            if get(A) == get(B) == get(C) == get(D) == "#":
              seen.add(tuple(sorted([A, B, C, D])))
  return len(seen)
