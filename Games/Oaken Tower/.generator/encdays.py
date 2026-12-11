# Extract day-by-day encounter pools from obj_spawnEncounter_Alarm_1 pseudocode.
import os; W=os.environ.get('OAKEN_WORK',os.path.expanduser('~/tools/oaken-work'))
import re,sys
objs={int(l.split()[0]):l.split()[1] for l in open(W+'/objects.txt')}
t=open(sys.argv[1]).read()
parts=re.split(r'"day"\*/\);',t)
for p in parts[1:]:
    m=re.search(r'(?:FUN_14006c760\(&\w+,|FUN_1404b2cd0\(\w+,)(0x[0-9a-f]+|\d+)',p[:400])
    day=int(m.group(1),0) if m else '?'
    ids=[int(x,16) for x in re.findall(r'0x10000000000(\w{4})\b',p)]+[int(x,0) for x in re.findall(r'FUN_14006c7a0\(&?\w+,(0x[0-9a-f]+|\d+),1\)',p)]
    seen=[]
    for i in ids:
        n=objs.get(i,hex(i))
        if n not in seen: seen.append(n)
    print('day',day,'| pops',len(re.findall(r'@array_pop',p)),'| perk14 check',bool(re.search(r'FUN_14006cd80\(uVar4,0xe\)',p)),'|',', '.join(seen))
