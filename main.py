import os as o
i=o.listdir('/input')[0][:-3];l=open(f'/input/{i}.in','rb').read().split(b'\n');l.pop();l.sort();open(f'/output/{i}.out','wb').write(b'\n'.join(l+[b'']))