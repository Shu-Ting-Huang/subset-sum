def extend(path, bits, start, target):
    if len(path) == target:
        return path

    # pruning: not enough numbers left
    if len(path) + (100 - start) < target:
        return None

    for x in range(start + 1, 101):
        shifted = bits << x

        # collision check (only within bounds)
        if (shifted & bits) != 0:
            continue

        new_bits = bits | shifted

        res = extend(path + [x], new_bits, x, target)
        if res:
            return res

    return None


def solve(target):
    return extend([], 1, 0, target)  # bit 0 = sum 0


if __name__ == "__main__":
    for k in [8, 9]:
        print(f"\nSearching k={k}")
        ans = solve(k)
        print("Result:", ans)