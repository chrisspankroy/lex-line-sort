import os
p=os.listdir('/input')[0];open('/output/'+p[:-3]+'.out','wb').write(b'\n'.join(sorted(open('/input/'+p,'rb').read().split(b'\n'))[1:]+[b'']))