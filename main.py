import os as o;i=o.listdir('/input')[0][:-3];l=open(f'/input/{i}.in','rb').read().split(b'\n');l[-1]==b''and l.pop();open(f'/output/{i}.out','wb').write(b'\n'.join(sorted(l))+b'\n'if l else b'')
