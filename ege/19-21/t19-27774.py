def vic(s, t): return s + t >= 207

def go(s, t, mleft):
    moves = [(s + 1, t), (s, t + 1), (s * 2, t), (s, t * 2)]

    if mleft == 1:
        return any(vic(ss, tt) for ss, tt in moves)

    if mleft == 2 or mleft == 4:
        if any(vic(ss, tt) for ss, tt in moves):
            return False
        # 19 only: all -> any
        return all(go(ss, tt, mleft - 1) for ss, tt in moves)

    if mleft == 3:
        if any(vic(ss, tt) for ss, tt in moves):
            return True
        return any(go(ss, tt, mleft - 1) for ss, tt in moves)

# П - В
print('19:')
for t in range(1, 190):
    if go(17, t, 2):
        print(t)

# П - В - П
print('20:')
for t in range(1, 190):
    if go(17, t, 3) and not go(17, t, 1):
        print(t)

# П - В - П - В
print('21:')
for t in range(85, 190):
    if go(17, t, 4) and not go(17, t, 2):
        print(t)
