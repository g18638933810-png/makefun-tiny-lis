# Tiny LIS: patience sorting with bisect, one answer length per case.
import os
from bisect import*
os.makedirs('/output',exist_ok=1)
for x in os.listdir('/input'):
 d=list(map(int,open('/input/'+x).read().split()));i=1;o=[]
 for _ in range(d[0]):
  n=d[i];i+=1;t=[]
  for v in d[i:i+n]:
   j=bisect_left(t,v)
   if j==len(t):t+=[v]
   else:t[j]=v
  i+=n;o+=[str(len(t))]
 open('/output/'+x.replace('.in','.out'),'w').write('\n'.join(o))
