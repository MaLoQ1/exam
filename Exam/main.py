import argparse


def arrange(a, start, end, step, keep_negative=False):
    res = a[:]
    pos = [i for i in range(start, end, step)
           if not keep_negative or res[i] >= 0]
    vals = [res[i] for i in pos]

    for i in range(1, len(vals)):
        key = vals[i]
        j = i - 1
        while j >= 0 and vals[j] > key:
            vals[j + 1] = vals[j]
            j -= 1
        vals[j + 1] = key

    for i, v in zip(pos, vals):
        res[i] = v

    return res


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        print(*values)


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--values", nargs="+", type=int, required=True)
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--end", type=int, required=True)
    p.add_argument("--step", type=int, default=1)
    p.add_argument("--keep-negative", action="store_true")
    return p.parse_args()


def main():
    args = parse_args()
    result = arrange(args.values, args.start, args.end,
                     args.step, keep_negative=args.keep_negative)
    print_list(result)

    if args.keep_negative:
        changed = [i for i in range(len(args.values))
                   if args.values[i] != result[i]]
        print_list(changed)


if __name__ == "__main__":
    main()