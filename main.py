import re,glob
f,=glob.glob('/input/*')
open('/output/%s.out'%f[7:-3],'w').write(str(sum(map(int,re.findall('took=(\\d+)ms',open(f).read())))))