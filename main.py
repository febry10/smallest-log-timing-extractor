import re,os
i=os.listdir('/input')[0]
print(sum(map(int,re.findall(r"took=(\d+)ms",open('/input/'+i).read()))),file=open('/output/%sout'%i[:-2],'w'))