def extend(path, bits, target, N, i):
    if len(path) == target:
        return True
    
    if len(path) == 0:
        x0 = 1
    else:
        x0 = path[-1] + 1
        if len(path) == target - 1:
            x0 = max(x0, i + 1)

    for x in range(x0, N + 2 - target + len(path)):
        shifted = bits << x

        # collision check (only within bounds)
        if (shifted & bits) != 0:
            continue

        new_bits = bits | shifted

        res = extend(path + [x], new_bits, target, N, i)
        if res:
            return res

    return False


def solve(target, N, i):
    return extend([], 1, target, N, i)  # bit 0 = sum 0


if __name__ == "__main__":
    i = 3
    for k in range(3,15):
        j = 2**(k - 1)
        while j - i >= 2:
            c = (i + j) // 2
            if solve(k, c, i):
                j = c
            else:
                i = c
        print(f"Found {j} works for k={k}")