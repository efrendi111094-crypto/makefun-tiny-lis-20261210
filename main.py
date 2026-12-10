import os
from bisect import bisect_left as b
f = os.listdir('/input')[0]
s = open('/input/' + f).read().split()
o = []
i = 1
for _ in range(int(s[0])):
    n = int(s[i])
    i += 1
    a = []
    for x in map(int, s[i:i + n]):
        j = b(a, x)
        if j < len(a):
            a[j] = x
        else:
            a.append(x)
    i += n
    o.append(str(len(a)))
os.makedirs('/output', exist_ok=True)
open('/output/' + f[:-3] + '.out', 'w').write('\n'.join(o) + '\n')
