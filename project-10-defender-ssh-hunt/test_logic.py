# Independent model of the time and identity checks. Seconds from midnight UTC.
from collections import defaultdict
def match(failures, successes):
    groups = defaultdict(list)
    for t, key in failures:
        groups[key, t // 900].append(t)
    return [s for (key, window), times in groups.items() if len(times) >= 10
            for s, other in successes if key == other and 0 < s - max(times) <= 1800]

key = ('lab-host', 'lab/user', '192.0.2.1', 'Network')
def check(label, times, success, expected, other=key):
    actual = match([(t,key) for t in times], [(s,other) for s in success])
    if actual != expected:
        raise ValueError((label, actual, expected))
    print('PASS',label)

check('two distinct successes',range(14),[20,25],[20,25])
check('below threshold',range(9),[20],[])
check('inclusive 30 minute limit',range(10),[1809],[1809])
check('one second late',range(10),[1810],[])
check('same instant or earlier',range(10),[8,9],[])
check('known blind spot across a window boundary',range(895,905),[910],[])
for i,field in enumerate(['device','account','source','logon type']):
    check('different '+field,range(10),[20],[],key[:i]+('different',)+key[i+1:])
