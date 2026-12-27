from pathlib import Path
import json,sys,subprocess,csv
import math
def read(t):return json.loads(Path('work',t+'.json').read_text(encoding='utf8'))
labels=read('model')['labels'];eyes={int(a[0][1:]):list(map(float,a[4:7]))for line in Path('work/fronts.txt').read_text().splitlines() if (a:=line.split())}
sights=[];sets={};db={}
for i,nm,title,kind,why,x,y,z,d in read('facades'):
 if not title or i not in eyes:continue
 matches=[(abs(lx-x)+abs((ly+63)-y)+abs(lz-z),j)for j,(lx,ly,lz,s,*_) in enumerate(labels) if s==title]
 k=min(matches)[1];options=[eyes[i]]
 ang=math.radians({'east':-90,'west':90,'north':180,'south':0}.get(d,d))
 dx,dz=-math.sin(ang),math.cos(ang)
 for a,b,h in [(0,6,2.62),(0,10,2.62),(-4,8,2.62),(4,8,2.62),(0,6,y-62.7),(0,3,y-62.7),(-2,4,y-63.6),(2,4,y-63.6)]:
    options.append([x+dx*b+a*dz,h,z+dz*b-a*dx])
 for pos in options:sights.append(str(i)+' '+str(k)+' '+' '.join(map(str,pos)))
 sets[i]=[];db[i]=[nm,title,kind,options]
Path('work/sights.tsv').write_text('\n'.join(sights)+'\n',encoding='ascii')
rows=subprocess.run(['work/sight.exe'],capture_output=True,text=True,check=True).stdout.splitlines()
for row in rows:
 i,l,n,c,d=row.split()
 sets[int(i)].append([round(100*int(c)/max(1,int(n)),2),round(float(d),3)])
bad=[];picks={}
with open('audit/题字可见性.csv','w',encoding='utf-8-sig',newline='')as fp:
 w=csv.writer(fp);w.writerow(['建筑索引','名称','墙面文字','类型','当前视角抽样可见%','街面四视角最高%','全部视角最高%','遮挡平均前距米','观测X','观测Y','观测Z'])
 for i,ls in sets.items():
    if not ls:continue
    best=max(t[0] for t in ls);ground=max(t[0]for t in ls[1:5])
    j=next(j for j,t in enumerate(ls) if t[0]>=max(0,best-1))
    nm,title,kind,options=db[i];xx,yy,zz=options[j]
    w.writerow([i,nm,title,kind,ls[0][0],ground,best,ls[0][1],xx,round(yy+63,2),zz])
    if ls[0][0]<96 and best<97:bad.append((i,nm,ls[0],best))
    if ls[0][0]<96 and best>ls[0][0]:picks[i]=options[j]
print('Subjects',len(sets),'alternate views',len(picks),'needs adjustment',len(bad))
print('Hidden',bad[:32])
Path('work/cameraFix.json').write_text(json.dumps(picks),encoding='utf8')
