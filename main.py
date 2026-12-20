import os,re
f,=os.listdir('/input')
print(sum(map(int,re.findall(rb'took=(\d+)ms',open('/input/'+f,'rb').read()))),file=open('/output/'+f[:-2]+'out','w'))
