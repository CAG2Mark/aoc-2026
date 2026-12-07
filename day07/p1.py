import functools

def solve(inp: list[str]):
  info = {}
  for ln in inp:
    ln = ln.split()
    if ln[2] == "between":
      info[ln[0]] = ("b", ln[3], ln[5])
    elif ln[3] == "from":
      nums = ln[2].split(",")
      info[ln[0]] = ("f", ln[4], int(nums[0]), int(nums[1]))
    else:
      nums = ln[3].split(",")
      info[ln[0]] = ("a", int(nums[0]), int(nums[1]))
  print(len(info))
  @functools.cache
  def pos(loc):
    loc = info[loc]
    if loc[0] == "a":
      return (loc[1], loc[2])
    if loc[0] == "f":
      a, b = pos(loc[1])
      return (a + loc[2], b + loc[3])
    a1, b1 = pos(loc[1])
    a2, b2 = pos(loc[2])
    return ((a1 + a2) // 2, (b1 + b2) // 2)
  
  return pos("SHOVEL")
