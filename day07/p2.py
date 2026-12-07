import z3
from collections import defaultdict

ctr = 0

def solve(inp: list[str]):
  info = []
  for ln in inp:
    ln = ln.split()
    if ln[2] == "between":
      info.append((ln[0], ("b", ln[3], ln[5])))
    elif ln[3] == "from":
      nums = ln[2].split(",")
      info.append((ln[0], ("f", ln[4], int(nums[0]), int(nums[1]))))
    else:
      nums = ln[3].split(",")
      info.append((ln[0], ("a", int(nums[0]), int(nums[1]))))
  
  def mk_key():
    global ctr
    ctr += 1
    return (z3.Real("x" + str(ctr)), z3.Real("y" + str(ctr)))
  
  vars = defaultdict(mk_key)
  
  def mk_z3(k, loc):
    x, y = vars[k]
    if loc[0] == "a":
      yield x == loc[1]
      yield y == loc[2]
    elif loc[0] == "f":
      a, b = vars[loc[1]]
      yield x == a + loc[2]
      yield y == b + loc[3]
    else:
      a1, b1 = vars[loc[1]]
      a2, b2 = vars[loc[2]]
      yield 2 * x == a1 + a2
      yield 2 * y == b1 + b2
  
  s = z3.Solver()
  
  eqns = []
  for k, loc in info:
    for eqn in mk_z3(k, loc):
      s.add(eqn)
  
  print(s.check())
  return(s.model()[vars["X"][0]], s.model()[vars["X"][1]])
