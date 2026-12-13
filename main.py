import os
f=os.listdir('/input')[0];L=open('/input/'+f).read().splitlines();o=[];i=1
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());g='#'.join(L[i+1:i+R+1]);i+=R+1;w=C+1;s=g.index('S');e=g.index('E');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if 0<=y<len(g)and g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=[str(d.get(e,-1))]
os.makedirs('/output',exist_ok=1);open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
