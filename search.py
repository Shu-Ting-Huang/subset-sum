def extend(path, bits, target, N):
    if len(path) == target:
        return path
    
    if len(path) == 0:
        x0 = 1
    else:
        x0 = path[-1] + 1

    for x in range(x0, N + 2 - target + len(path)):
        shifted = bits << x

        # collision check (only within bounds)
        if (shifted & bits) != 0:
            continue

        new_bits = bits | shifted

        res = extend(path + [x], new_bits, target, N)
        if res:
            return res

    return None


def solve(target, N):
    return extend([], 1, target, N)  # bit 0 = sum 0


if __name__ == "__main__":
    N = 100
    for k in [8, 9]:
        print(f"\nSearching k={k}")
        ans = solve(k,N)
        print("Result:", ans)