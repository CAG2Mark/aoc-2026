import math
from functools import cache

def solve(inp: list[str]):
  seed = inp[0].split()[1]
  start = int(inp[1].split()[2]) + 100000000000000
  length = int(inp[2].split()[2])
  L = len(seed)
  
  def naive(start, length, rev):
    step = 1
    pw = seed
    while len(pw) < start + length:
      pw += pw[step - 1 : step - 1 + step][::-1]
      step += 1
    ans = pw[start - 1 : start - 1 + length]
    if rev: return ans[::-1]
    return ans

  # very unclean lol
  def get_str_at(start, length, rev):
    if start < 100:
      return naive(start, length, rev)
    # solve n(n+1)/2 > start - L
    # n(n+1) >= (c * 2)
    # n^2 + n - (c * 2)
    # a indicates: the end of the nth slice
    # b indicates: the end of the (n+1)th slice
    # [a, b): the (n+1)th slice
    n = int((-1 + math.sqrt(1 + 8 * (start - L))) / 2)
    a = L + n * (n+1) // 2
    b = L + n * (n+1) // 2 + (n + 1)
    if not a <= start <= start + length < b:
      return naive(start, length, rev)
    
    # start and end of the substring within this slice
    start_ = start - a
    end_ = start_ + length
    # this slice is just some previous slice reversed
    # currently: (n+1)th slice ==> seed[n + 2 : n + 2 + (n + 1)]
    # current str: reverse(seed[n + 2 : n + 2 + (n + 1)]) [start_ : end_]
    # = reverse(seed[n + 2 : n + 2 + (n + 1)][n + 1 - end_ : n + 1 - start_])
    prev_start = n + 2 + (n + 1 - end_)
    prev_end = n + 2 + (n + 1 - start_)
    assert(prev_end - prev_start == length)
    return get_str_at(prev_start, length, not rev)
    
  return get_str_at(start, length, False)
