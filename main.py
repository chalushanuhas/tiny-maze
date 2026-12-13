import glob;f,=glob.glob('/input/*')
o=open(f.replace('in','out'),'w')
a=open(f).read().split()[1:]
while a:
 R,C=map(int,a[:2]);W=C+1;g='#'.join(a[2:R+2])+'#'*W;a=a[R+2:];v={g.find('S'):0};q=[*v]
 for x in q:
  for y in x+1,x-1,x+W,x-W:
   if(y in v)<(g[y]!='#'):v[y]=v[x]+1;q+=[y]
 print(v.get(g.find('E'),-1),file=o)