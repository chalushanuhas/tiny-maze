import re,glob;f,=glob.glob('/i*/*');o=open('/out'+f[3:-2]+'out','w')
for b in re.split('\d.*',open(f).read())[2:]:
 W=b.find('\n',1);b+='#'*W;v={b.find('S'):0};q=[*v]
 for x in q:
  for y in x+1,x+W,x-W,x-1:
   if(y in v)<(b[y]>'#'):v[y]=v[x]+1;q+=y,
 print(v.get(b.find('E'),-1),file=o)