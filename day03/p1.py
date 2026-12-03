def solve(inp: list[str]):
  N = len(inp)
  assert(len(inp[0])) == N
  print(N)
  cnt = 0
  for i in range(N):
    for j in range(N):
      for k in range(1, min(i, j) + 1):
        if inp[i][j] == inp[i][j - k] == inp[i - k][j] == inp[i - k][j - k] == "#":
          print(i, j, k)
          cnt += 1
  return cnt
