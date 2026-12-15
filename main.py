# Longest strictly increasing subsequence via patience sorting with bisect.
import os
from bisect import bisect_left


def lis_length(values):
    tails = []  # smallest possible tail of an increasing subsequence of each length
    for value in values:
        pos = bisect_left(tails, value)
        if pos == len(tails):
            tails.append(value)
        else:
            tails[pos] = value
    return len(tails)


os.makedirs("/output", exist_ok=True)
for name in sorted(os.listdir("/input")):
    if not name.endswith(".in"):
        continue
    with open(os.path.join("/input", name)) as f:
        numbers = list(map(int, f.read().split()))
    answers, index = [], 1
    for _ in range(numbers[0] if numbers else 0):
        count = numbers[index]
        index += 1
        answers.append(str(lis_length(numbers[index:index + count])))
        index += count
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write("\n".join(answers) + ("\n" if answers else ""))
