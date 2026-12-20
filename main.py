import re, glob
a, = glob.glob('/input/*');
print(sum(map(int, re.findall(r'took=(\d{1,30})ms', open(a).read()))), file = open('/out%s.out'%a[3: -3],'w'))