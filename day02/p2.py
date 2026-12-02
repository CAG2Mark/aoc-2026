import itertools
from collections import defaultdict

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

def all_permutations():
  return itertools.permutations("roygbv")

# can be done more efficinetly, but I am lazy
def dist_all(str):
  tot = 0
  cur = "r"
  for c in str:
    tot += dist(cur, c)
    cur = c
  return tot

def solve(inp: list[str]):
  cnts = defaultdict(lambda: 0)
  ans = 0
  for c in inp[0]: cnts[c] += 1
  for p in all_permutations():
    res = ""
    for c in p:
      res += c * cnts[c]
      ans = max(ans, dist_all(res))
  return ans