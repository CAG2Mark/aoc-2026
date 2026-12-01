def solve(inp: list[str]):
  h = {}
  for x in inp:
    i = int(x)
    if i in h: h[i] += 1
    else: h[i] = 1
  l = list(h.items())
  l.sort(key=lambda k: k[1])
  return l[-1][0] * l[-2][0] * l[-3][0]