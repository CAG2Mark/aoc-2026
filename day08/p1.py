def solve(inp: list[str]):
  seed = inp[0].split()[1]
  start = int(inp[1].split()[2])
  length = int(inp[2].split()[2])
  step = 1
  pw = seed
  while len(pw) < start + length:
    pw += pw[step - 1 : step - 1 + step][::-1]
    step += 1
  return pw[start - 1 : start - 1 + length]
