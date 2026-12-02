mp = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5
}
N = 6

def dist(cur, c):
  cur_i = mp[cur]
  c_i = mp[c]
  dist = c_i - cur_i
  if dist <= 0:
    dist += N
  assert(dist >= 1)
  return dist  

def solve(inp: list[str]):
  tot = 0
  cur = "r"
  for c in inp[0]:
    tot += dist(cur, c)
    cur = c
  return tot