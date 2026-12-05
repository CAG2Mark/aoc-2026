def solve(inp: list[str]):
  btns = [x[1:-1] for x in inp[0].split()]
  seen = set([0])
  cont = True
  while cont:
    cont = False
    new_seen = seen.copy()
    for s in seen:
      for b in btns:
        new = simulate(s, b)
        assert(new < 10000)
        if not (new in seen): cont = True
        new_seen.add(simulate(s, b))
    seen = new_seen
  return sum(seen)
def simulate(cur: int, p: str):
  if p[0] == "/":
    cur //= int(p[1:])
  elif p[0] == "*":
    next = cur * int(p[1:])
    if next < 10000: cur = next
  elif p == "oct":
    next = int(oct(cur)[2:])
    if next < 10000: cur = next
  elif p == "bksp":
    cur //= 10
  elif "->" in p:
    spl = p.split("->")
    cur = int(str(cur).replace(spl[0], spl[1]))
  else:
    if cur < 1000:
      cur = int(str(cur) + p)
  return cur
