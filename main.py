import os
p=os.listdir('/input')[0];l=open('/input/'+p,'rb').read().split(b'\n');open('/output/'+p[:-3]+'.out','wb').write(b'\n'.join(sorted(l[:-1])+[b'']))