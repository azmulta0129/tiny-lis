from glob import*
from bisect import*
f=glob('/input/*')[0];a=map(int,open(f).read().split());next(a);o=[]
for n in a:
 d=[]
 for x in map(next,[a]*n):i=bisect_left(d,x);d[i:i+1]=[x]
 o+=len(d),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(map(str,o)))