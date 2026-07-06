def extend(path, bits, start, target, N):
    if len(path) == target:
        return True

    for x in range(start + 1, N + 2 - target + len(path)):
        shifted = bits << x

        # collision check (only within bounds)
        if (shifted & bits) != 0:
            continue

        new_bits = bits | shifted

        res = extend(path + [x], new_bits, x, target, N)
        if res:
            return res

    return False


def solve(target, N):
    return extend([], 1, 0, target, N)  # bit 0 = sum 0


if __name__ == "__main__":
    i = 3
    for k in range(3,15):
        j = 2**(k - 1)
        while j - i >= 2:
            c = (i + j) // 2
            if solve(k, c):
                j = c
            else:
                i = c
        print(f"Found {j} works for k={k}")