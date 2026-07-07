def extend(path, bits, target, N):
    # bits is the bitmask of sums that can be formed with path
    # e.g. if path = [1, 3], then bits = 0b11011 = 27. Here the 1s in the 0th, 1st, 3rd, and 4th positions indicate that [1, 3] can form the sums 0, 1, 3, and 4.
    # position 5 4 3 2 1 0
    # bit      0 1 1 0 1 1
    if len(path) == target:
        return path
    
    if len(path) == 0:
        x0 = 1
    else:
        x0 = path[-1] + 1

    for x in range(x0, N + 2 - target + len(path)):
        shifted = bits << x # shifted represents new sums that can be formed by adding x to path

        # collision check (only within bounds)
        if (shifted & bits) != 0:
            continue

        new_bits = bits | shifted

        res = extend(path + [x], new_bits, target, N)
        if res:
            return res

    return None


def solve(target, N):
    return extend([], 1, target, N)


if __name__ == "__main__":
    N = 100
    for k in [8, 9]:
        print(f"\nSearching k={k}")
        ans = solve(k,N)
        print("Result:", ans)