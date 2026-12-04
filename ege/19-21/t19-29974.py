# 29974
def check_moves(s, moves_left):
    moves = [s - 3, s - 7, s // 4]

    if moves_left == 1:
        return any(a <= 15 for a in moves)

    if moves_left == 2:
        if any(a <= 15 for a in moves):
            return False
        return all(check_moves(a, moves_left - 1) for a in moves)

    if moves_left == 3:
        if any(a <= 15 for a in moves):
            return True
        return any(check_moves(a, moves_left - 1) for a in moves)

    if moves_left == 4:
        if any(a <= 15 for a in moves):
            return False
        return all(check_moves(a, moves_left - 1) for a in moves)


print('19:')
for i in range(256, 15,-1):
    if check_moves(i, 2):
        print(i)

print('20:')
for i in range(256, 15,-1):
    if check_moves(i, 3) and not check_moves(i, 1):
        print(i)

print('21:')
for i in range(300, 15, -1):
    if check_moves(i, 4) and not check_moves(i, 2):
        print(i)
