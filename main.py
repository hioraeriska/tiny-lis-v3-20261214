from bisect import*
from glob import*
p=glob('/input/*')[0]
a=''
for s in open(p).readlines()[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect_left(t,x);t[i:i+1]=[x]
 a+=f'{len(t)}\n'
open('/output/'+p[7:],'w').write(a)