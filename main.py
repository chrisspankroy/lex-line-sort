import os
p,=os.listdir('/input');open('/output/'+p[:-2]+'out','wb').write(b'\n'.join(sorted(open('/input/'+p,'rb').read().split(b'\n'))[1:]+[b'']))