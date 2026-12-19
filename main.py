import os
import re
import csv
import json
from collections import defaultdict
valid = re.compile('-?[0-9]+').fullmatch
for name in os.listdir('/input'):
    counts = defaultdict(int)
    totals = defaultdict(int)
    for row in csv.reader(open('/input/' + name).read().split('\n')[1:]):
        if len(row) == 3 and row[1] and valid(row[2]):
            counts[row[1]] += 1
            totals[row[1]] += int(row[2])
    open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(f'{{"group":{json.dumps(value)},"count":{counts[value]},"sum":{totals[value]}}}' for value in sorted(counts)))