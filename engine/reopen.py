"""Read the saved region files back for the illustrated guide, retaining block states."""
from pathlib import Path
from collections import Counter
import io,json,zlib,struct,sys
from concurrent.futures import ProcessPoolExecutor
import nbtlib as n
import numpy as np
import os
furnished='furniture' in sys.argv
root=Path('work/Furnished' if furnished else 'work/Tsinghua')
outfile='work/furniture_reopened.npy' if furnished else 'work/reopened.npy'
meta=json.loads(Path('work/model.json').read_text(encoding='utf8'))
if furnished:meta['palette']=json.loads(Path('work/furniture_palette.json').read_text(encoding='utf8'))
def key(s):
 name=str(s['Name']).removeprefix('minecraft:')
 props=tuple(sorted((str(k),str(v)) for k,v in s.get('Properties',{}).items()))
 return name,props
def state(s):
 nm,_,s=s.partition('[')
 return nm,tuple(sorted(tuple(x.split('=')) for x in s.strip(']').split(',') if x))
lookup={state(p):i for i,p in enumerate(meta['palette'])}
idx=np.arange(4096,dtype='u8')
def records(path):
 data=path.read_bytes()
 for offset in np.frombuffer(data,'>u4',1024):
    pos=(int(offset)>>8)*4096
    if not pos:continue
    size=struct.unpack_from('>I',data,pos)[0]
    yield n.File.parse(io.BytesIO(zlib.decompress(data[pos+5:pos+4+size])))
def region(path):
 dest=np.load(outfile,mmap_mode='r+')
 count=0;nblocks=0
 for ch in records(path):
    x=int(ch['xPos'])*16+896;z=int(ch['zPos'])*16+1472
    for sect in ch['sections']:
        y=(int(sect['Y'])-3)*16
        if y<0 or y>=112:continue
        b=sect['block_states']
        palette=np.array([lookup[key(a)] for a in b['palette']],dtype='u2')
        if len(palette)==1:
            if palette[0]!=0:
                dest[y:y+16,z:z+16,x:x+16]=palette[0]
                nblocks+=4096
        else:
            bits=max(4,int(len(palette)-1).bit_length()); k=64//bits
            data=np.array(b['data'],dtype='i8').view('u8')
            positions=idx//k;shift=(idx%k)*bits
            voxels=palette[(data[positions]>>shift)&((1<<bits)-1)]
            dest[y:y+16,z:z+16,x:x+16]=voxels.reshape(16,16,16)
            nblocks+=np.count_nonzero(voxels)
    count+=1
 return count,int(nblocks)
if __name__=='__main__':
 np.lib.format.open_memmap(outfile,mode='w+',dtype='u2',shape=(112,2560,2176)).flush()
 with ProcessPoolExecutor(6) as pool:
    totals=np.array(list(pool.map(region,(root/'region').glob('*.mca')))).sum(0)
 ents=Counter()
 for file in (root/'entities').glob('*.mca'):
    for group in records(file):ents.update(str(o['id']) for o in group['Entities'])
 print('Read back from Anvil:',totals.tolist(),ents)
 if furnished:sys.exit(0)
 vol=np.load(outfile,mmap_mode='r')
 top=np.full(vol.shape[1:],-1,'i2')
 mt=np.zeros_like(top)
 for i in range(13,len(vol)):
    layer=vol[i]
    nz=layer>0
    mt[nz]=layer[nz];top[nz]=i-15
 np.save('work/top.npy',np.stack((top,mt)))
 print('Maximum block height above grade:',top.max())
