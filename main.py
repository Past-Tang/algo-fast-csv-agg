import os
import re
import csv
import json
e = os.environ.get
m = re.compile('-?[0-9]+').fullmatch
for name in os.listdir(i := e('MAKEFUN_INPUT_DIR', '/input')):
    d = {}
    for row in csv.reader(open(i + '/' + name, encoding='utf-8').read().split('\n')[1:]):
        if len(row) == 3 and row[1] and m(row[2]):
            n, s = d.get(row[1], (0, 0))
            d[row[1]] = n + 1, s + int(row[2])
    open(e('MAKEFUN_OUTPUT_DIR', '/output') + '/' + name[:-2] + 'out', 'w', encoding='utf-8').write('\n'.join(f'{{"group":{json.dumps(key)},"count":{n},"sum":{s}}}' for key, (n, s) in sorted(d.items())))
