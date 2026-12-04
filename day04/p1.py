def fill_instrs(code):
  for n in range(1, len(code)):
    if fill_instrs_spl(code, n):
      return n
  return len(code)

def fill_instrs_spl(code, n):
  splits = []
  while code:
    splits.append(code[:n])
    code = code[n:]
  mask = ["?"] * n
  for spl in splits:
    for i, ch in enumerate(spl):
      if ch == "?": continue
      if mask[i] == "?":
        mask[i] = ch
      if mask[i] != ch:
        return False
  return True

def solve(inp: list[str]):
  sm = 0
  for ln in inp:
    sm += fill_instrs(ln)
  return sm
