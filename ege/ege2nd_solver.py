import itertools

VARS = 'xyzw'
X = None

def impl(a, b):
    if a and not b:
        return False
    return True

def F(x, y, z, w):
    # return (w == z) or not impl(y, w) or not x # 25341
    # return impl(x or y, z) or (y == w) or z # 23548
    # return (x or y) and not(y == z) and not w  # 23739 
    return not (not impl(z, y) or (x == w) or x) # 22421
    # return (w or y) and impl(x, not z) and not w # 2695

table = [
    # ([X, 0, 1, 0], 0), # 25341
    # ([X, 1, 1, X], 0),
    # ([0, X, X, 0], 0),
    # ([0, 1, X, X], 0), # 23548
    # ([1, X, 1, 0], 0),
    # ([X, 1, 1, 0], 0),
    # ([1, X, 1, X], 1), # 23739
    # ([0, 1, X, 0], 1),
    # ([X, 1, 1, 0], 1),
    ([0, 0, X, X], 1), # 22421
    ([X, X, 1, X], 1),
    ([X, 1, 0, X], 1),
    # ([X, 0, X, 0], 1), # 2695
    # ([1, X, X, X], 1),
    # ([1, 1, 0, 0], 1),
]


solutions = []
for perm in itertools.permutations(range(4)):
    inv_perm = [0] * 4
    for i in range(4):
        inv_perm[perm[i]] = i

    # будем подбирать строки таблицы в разном порядке
    for table_variant in itertools.permutations(table):
        used_vars = set()
        for table_args, res in table_variant:
            # ищем подходящую строку в табл истинности функции с учетом перестановки
            for xyzw in itertools.product([0, 1], repeat=4):
                if xyzw in used_vars:
                    continue
                perm_args = [xyzw[i] for i in inv_perm]
                f = F(*perm_args)
                if f != res:
                    continue
                if all(table_arg is None or table_arg == arg for table_arg, arg in zip(table_args, xyzw)):
                    used_vars.add(xyzw)
                    break
            else:
                # не нашли ни одной подходящей строки
                break
        else:
            # bingo, для каждой строки из таблицы нашли подходящую строку из табл истинности
            sol = ''.join([VARS[i] for i in perm])
            solutions.append(sol)
            print(f'Bingo! {perm}, {sol}')
            break

print(f'Solutions: {solutions}')
