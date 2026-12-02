# find the three most and least common integer IDs

from collections import Counter
import math
import sys

ids = []
for line in sys.stdin:
    ids.append(int(line.strip()))

c = Counter(ids)
mc = [a[0] for a in c.most_common()]
print(f"Part 1 (most common): {math.prod(mc[:3])}")
print(f"Part 2 (least common): {math.prod(mc[-3:])}")
