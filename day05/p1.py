def solve(inp: list[str]):
  btns = [x[1:-1] for x in inp[0].split()]
  def choose(i: int):
    if i == 0:
      yield []
    else:
      for y in choose(i - 1):
        for b in btns: 
          a = y.copy()
          a.append(b)
          yield a
  seen = set()
  for i in [1, 2, 3]:
    for x in choose(i):
      seen.add(simulate(x))
  return sum(seen)

def simulate(presses: list[str]):
  cur = 0
  for p in presses:
    if p[0] == "/":
      cur //= int(p[1:])
    elif p[0] == "*":
      cur *= int(p[1:])
    elif p == "oct":
      cur = int(oct(cur)[2:])
    elif p == "bksp":
      cur //= 10
    elif "->" in p:
      spl = p.split("->")
      cur = int(str(cur).replace(spl[0], spl[1]))
    else:
      cur = int(str(cur) + p)
  return cur
