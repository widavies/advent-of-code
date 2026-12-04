from collections import Counter

with open('input.txt') as f:
    lines = map(int, f.read().splitlines())
    result = Counter(lines)
    common = result.most_common()

    print('P1', common[0][0] * common[1][0] * common[1][0])
    print('P2', common[-1][0] * common[-2][0] * common[-3][0])
