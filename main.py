from bisect import*
import os
n=os.listdir('/input')[0]
a=''
for s in open('/input/'+n).readlines()[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect_left(t,x);t[i:i+1]=[x]
 a+=f'{len(t)}\n'
open('/output/'+n,'w').write(a)