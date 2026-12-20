import os,re
f=os.listdir('/input')[0]
print(sum(map(int,re.findall(r"took=(\d+)ms",open('/input/'+f).read()))),file=open('/output/%sout'%f[:-2],'w'))