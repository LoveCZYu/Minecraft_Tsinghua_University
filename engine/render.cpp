// Local architectural preview of the project's saved voxel grid. No game textures are extracted.
#include <bits/stdc++.h>
#include <omp.h>
#include <fcntl.h>
#include <io.h>
using namespace std;
using u16=uint16_t;
const int W=2176,H=2560,Y=112,A=W*H;
const float PI=3.14159265f;
struct vec {
 float x,y,z;
 float& operator[](int i){return (&x)[i];}
 vec operator-()const{return {-x,-y,-z};}
 vec operator+(vec b)const{return{x+b.x,y+b.y,z+b.z};}
 vec operator-(vec b)const{return{x-b.x,y-b.y,z-b.z};}
 vec operator*(vec b)const{return{x*b.x,y*b.y,z*b.z};}
 vec operator*(float t)const{return{x*t,y*t,z*t};}
 vec operator/(float t)const{return *this*(1/t);}
 float dot(vec b)const{return x*b.x+y*b.y+z*b.z;}
 vec cross(vec b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 vec norm()const{return *this*(1.f/sqrtf(dot(*this)+1e-18f));}
 float length()const{return sqrtf(dot(*this));}
};
istream &operator>>(istream& in,vec& a){return in>>a.x>>a.y>>a.z;}
vec mix(vec a,vec b,float u){return a*(1-u)+b*u;}
const vec shift={896,15,1472};
inline float frac(float a){return a-floorf(a);}
inline float clamp1(float x){return max(0.f,min(1.f,x));}
inline float dusk(float t){return t*t*(3-2*t);}
struct RNG{unsigned n;float rnd(){n=n*1664525u+1013904223u; return (float)(n>>8)*(1.0f/16777216.f);}};
struct Piece{vec lo,hi,rot;float ca,sa;int axis,color;};
struct Material{vec col;int kind;vector<Piece> pieces;};
struct Label{vec origin,n,u;float w,h;int nx,ny,id,offset;};
struct Detail{int id;vec lo,hi;};
struct RotBox{vec offset,size,u,v,w;int id;};
vector<RotBox> rotBoxes;
struct Extra{vector<Detail> cubes;vector<int> labels;vector<int> angled;};
struct Hit{int id=0;float t=1.0e7;vec n={0,0,0};vec p;};
vector<Material> materials;
vector<Label> labels;
vector<unsigned char> glyphs;
vector<u16> vol;
unordered_map<int,Extra> extra;
vec sun={-.54f,.8f,.44f};
vec sunlight={1.f,.919f,.79f};
int phase=0;
float fog=540;
float ntable[65536];
inline float noise(int x,int y,int z){
 unsigned v=unsigned(x)*457u+unsigned(y)*6187u+unsigned(z)*12817u;
 return ntable[v&65535];
}
inline int cell(int x,int y,int z){return y*A+z*W+x;}
inline bool valid(int x,int y,int z){return (unsigned)x<W&&(unsigned)y<Y&&(unsigned)z<H;}
inline bool solid(int x,int y,int z){
 if(!valid(x,y,z))return 0;
 int id=vol[cell(x,y,z)]&32767;
 if(id==0)return 0;
 int kind=materials[id].kind;return kind!=2 && kind!=3 && kind!=5 && kind!=7;
}
inline bool intersect(vec o,vec d,vec lo,vec hi,float minT,float maxT,float &t,vec &n){
 float farT=maxT,nearT=-1e6f;int side=0;
 for(int i=0;i<3;i++){
  float inv=(fabsf(d[i])>1e-9f)?1.f/d[i]:1e9f;
  float a=(lo[i]-o[i])*inv,b=(hi[i]-o[i])*inv;
  if(a>b)swap(a,b);
  if(a>nearT){nearT=a;side=i;}
  farT=min(farT,b);
  if(farT<nearT)return false;
 }
 if(nearT>maxT||farT<minT||nearT<minT-.003f)return false;
 t=max(minT,nearT);n={0,0,0};n[side]=d[side]>0?-1:1;return true;
}
vec turn(vec v,int ax,float c,float s){
 if(ax==1)return {v.x,v.y*c-v.z*s,v.y*s+v.z*c};
 if(ax==2)return {v.x*c+v.z*s,v.y,-v.x*s+v.z*c};
 if(ax==3)return {v.x*c-v.y*s,v.x*s+v.y*c,v.z};return v;
}
bool trace(vec o,vec d,float maxlen,Hit &hit,bool shadow=false,bool ignoreglass=false){
 float start=.0008f;
 if(o.y>Y-.01f && d.y<0)start=(Y-.01f-o.y)/d.y;
 vec p=o+d*start;
 int x=int(floorf(p.x)),y=int(floorf(p.y)),z=int(floorf(p.z));
 if(!valid(x,y,z))return false;
 int sx=d.x<0?-1:1,sy=d.y<0?-1:1,sz=d.z<0?-1:1;
 float fx=1.f/max(1e-10f,fabsf(d.x)),fy=1.f/max(1e-10f,fabsf(d.y)),fz=1.f/max(1e-10f,fabsf(d.z));
 float tx=start+(sx>0?x+1-p.x:p.x-x)*fx, ty=start+(sy>0?y+1-p.y:p.y-y)*fy,tz=start+(sz>0?z+1-p.z:p.z-z)*fz;
 vec side={0,1,0};
 int k=cell(x,y,z);
 for(float t=start;t<maxlen;){
    int code=vol[k];
    if(code){
      int id=code&32767;Material const& m=materials[id];int kind=m.kind;
      float end=min(tx,min(ty,tz));
      bool check=id!=0;
      if((kind==2||kind==3)&&(shadow||ignoreglass))check=false;
      if(kind==5||kind==7){
        vec v=o+d*(t+.005f);
        float val=noise(int(v.x*13),int(v.y*13),int(v.z*13));
        if(val<(kind==5?(shadow?.21f:.106f):.39f))check=false;
      }
      if(check){
        if(m.pieces.empty()){hit.id=id;hit.t=t;hit.n=side;}
        else {
          vec q=o-vec{float(x),float(y),float(z)};
          for(const Piece& box:m.pieces){
            float u;vec n;
            vec origin=q,dir=d;
            if(box.axis){
                origin=turn(q-box.rot,box.axis,box.ca,-box.sa)+box.rot;
                dir=turn(d,box.axis,box.ca,-box.sa);
            }
            if(intersect(origin,dir,box.lo,box.hi,t,min(end+.0001f,hit.t),u,n)){
              hit.id=box.color>=0?box.color:id;hit.t=u;hit.n=box.axis?turn(n,box.axis,box.ca,box.sa):n;
            }
          }
        }
      }
      if(code&32768){
        auto &a=extra.at(k);
        for(auto& box:a.cubes){
            vec n;float u;
            if(intersect(o,d,box.lo,box.hi,t,min(end+.001f,hit.t),u,n)){hit.id=box.id;hit.t=u;hit.n=n;}
        }
        for(int j:a.angled){
            const auto &r=rotBoxes[j];vec q=o-r.offset,n;float u;
            vec ro={q.dot(r.u),q.dot(r.v),q.dot(r.w)},rd={d.dot(r.u),d.dot(r.v),d.dot(r.w)};
            if(intersect(ro,rd,{0,0,0},r.size,t,min(end+.003f,hit.t),u,n)){
                hit.id=r.id;hit.n=r.u*n.x+r.v*n.y+r.w*n.z;hit.t=u;
            }
        }
        if(!shadow)for(int j:a.labels){
          auto& l=labels[j];float f=d.dot(l.n);if(f>-.0001f)continue;
          float dt=(l.origin-o).dot(l.n)/f;
          if(dt<t-.001f||dt>end+.002f||dt>hit.t+.004f)continue;
          vec r=o+d*dt-l.origin;
          float ix=r.dot(l.u)/l.w+.5f,iy=1.f-r.y/l.h;
          if(ix<0||ix>=1||iy<0||iy>=1)continue;
          if(glyphs[l.offset+int(iy*l.ny)*l.nx+int(ix*l.nx)]>91){
            hit.id=l.id;hit.n=l.n;hit.t=dt;
          }
        }
      }
      if(hit.id){hit.p=o+d*hit.t;return true;}
    }
    if(tx<ty && tx<tz){
        x+=sx;if((unsigned)x>=W)return false;
        t=tx;tx+=fx;k+=sx;side={-float(sx),0,0};
    }else if(ty<tz){
        y+=sy;if((unsigned)y>=Y)return false;
        t=ty;ty+=fy;k+=sy*A;side={0,-float(sy),0};
    }else{
        z+=sz;if((unsigned)z>=H)return false;
        t=tz;tz+=fz;k+=sz*W;side={0,0,-float(sz)};
    }
 }
 return false;
}
float valnoise(float x,float y){
 int a=floorf(x),b=floorf(y);float fx=dusk(frac(x)),fy=dusk(frac(y));
 return (noise(a,b,21)*(1-fx)+noise(a+1,b,21)*fx)*(1-fy)+(noise(a,b+1,21)*(1-fx)+noise(a+1,b+1,21)*fx)*fy;
}
vec sky(vec d){
 float f=clamp1(d.y);
 vec zenith=phase?vec{79,119,165}:vec{73,148,211}, low=phase?vec{255,200,144}:vec{225,239,244};
 vec co=mix(low,zenith,powf(f,.55f));
 float x=d.x/(f+.016f)*3.4f,y=d.z/(f+.016f)*3.4f;
 if(f>.025f){
    float u=valnoise(x,y)*.55f+valnoise(x*2.4,y*2.4)*.25f+valnoise(x*6.1,y*6.1)*.15f+valnoise(x*13,y*13)*.05f;
    co=mix(co,phase?vec{255,222,187}:vec{255,255,250},clamp1((u-.56f)*6.0f)*clamp1(f*6.f)*.82f);
 }
 float a=clamp1(sun.dot(d));
 return co+vec{255,207,138}*(.35f*powf(a,12)+.65f*powf(a,340));
}
float occlusion(vec p,vec n){
 vec q=p+n*.035f;
 int x=int(q.x),y=int(q.y),z=int(q.z);
 float k=0;
 for(int i=0;i<3;i++){
    if(fabsf(n[i])>.72f)continue;
    int a=int(floorf(q[i]));float w=frac(q[i]);
    int sx=i==0,sy=i==1,sz=i==2;
    if(solid(x-sx,y-sy,z-sz))k+=.26f*(1-w)*(1-w);
    if(solid(x+sx,y+sy,z+sz))k+=.26f*w*w;
 }
 if(solid(x,y+1,z))k+=.13f;
 return 1-clamp1(k)*.84f;
}
vec surf(Hit h){
 auto &a=materials[h.id];vec c=a.col,p=h.p+h.n*(-.014f);
 if(a.kind==11)return c;
 float coarse=noise(int(p.x),int(p.y),int(p.z));
 float r=noise(int(p.x*16),int(p.y*16),int(p.z*16));
 float u=fabsf(h.n.x)>.6f?p.z:p.x,v=fabsf(h.n.y)>.6f?p.z:p.y;
 if(a.kind==1 || a.kind==6){
    float cols=a.kind==1?2.f:1.f;
    float rows=a.kind==1?4.f:2.f;
    float dv=v*rows;float du=u*cols+.5*(int(floorf(dv))%2);
    float mortar=frac(dv)<.077f||frac(du)<.038f;
    if(mortar)c=mix(c,vec{201,187,160},.62f);
    else c=c*(.88f+.18f*noise(int(du),int(dv),4));
 }
 if(a.kind==4){
    float m=.94f+.12f*valnoise(p.x*.32f,p.z*.32f);
    c=c*(m*(.94f+.13f*r));
 }
 if(a.kind==5)c=c*(.74f+.32f*coarse+.22f*r);
 if(a.kind==8)c=c*(.78f+.29f*noise(int(u*16),int(v*3),0));
 if(a.kind==12){
    float tt=frac(u*6.0f);
    c=c*(.91f+.14f*sin(tt*6.28)+.05f*r);
 }
 if(a.kind==13){
    float tt=frac(v*3);
    c=c*(tt<.22f?1.12f:.9f);
 }
 return c*(.94f+.055f*coarse+.07f*r);
}
vec shade(Hit h,vec dir,RNG& rng,bool quality){
 int k=materials[h.id].kind;vec col=surf(h);
 if(k==9)return col*1.23f;
 if(k==11)return col;
 auto n=h.n;float dif=clamp1(n.dot(sun)),ao=occlusion(h.p,n);
 if(k==5)dif=clamp1(dif*.7f+.35f);
 vec dd={rng.rnd()-.5f,rng.rnd()-.5f,rng.rnd()-.5f};
 float lum=.0f;
 vec q=h.p+n*.009f;
 if(dif>.01f){
    Hit b;if(!trace(q,sun+dd*.037f,155,b,true))lum=powf(dif,.76f);
    else if(materials[b.id].kind==5)lum=dif*.27f;
 }
 float ambient=.50f+.095f*n.y;
 if(quality){
    vec e=(dd*2.f+vec{0,.5,0}+n*.82f).norm();
    if(e.dot(n)<0)e=e*-1;
    Hit test;
    if(trace(q,e,8.f,test,true))ambient*=.74f+.26f*test.t/8.f;
    else ambient+=.057f;
 }
 if(k==5)ambient+=.08f;
 if(n.y<-.1f)ambient*=.89f;
 vec result=col*(vec{.86f,.95f,1.06f}*(ambient*(phase?.8f:1.f))+sunlight*(lum*(phase?.98f:.72f)))*ao;
 if(k==2){
    float rim=frac(fabs(n.x)>.8f?h.p.z:h.p.x);
    vec mirror=(dir-n*(2*n.dot(dir))).norm();
    float f=powf(1-clamp1(-dir.dot(n)),3);
    vec ref=mix(sky(mirror),vec{60,88,94},mirror.y<.05f?.63f:.12f);
    result=mix(result,ref,.27f+.4f*f);
    if(rim<.044f || frac(h.p.y)<.042f)result=result*.61f;
 }
 return result;
}
vec ray(vec o,vec d,RNG& rng){
 Hit h;
 if(!trace(o,d,fog*1.48f,h))return sky(d);
 int k=materials[h.id].kind;
 vec col=shade(h,d,rng,true);
 if(k==3){
    vec normal=vec{.025f*(rng.rnd()-.5f),1.f,.023f*sinf(h.p.x*5+h.p.z)+.017f*(rng.rnd()-.5f)}.norm();
    vec mirror=d-normal*(2*d.dot(normal));
    Hit r;vec refl=sky(mirror);
    if(trace(h.p+normal*.067f,mirror,162,r))refl=shade(r,mirror,rng,false);
    col=mix(col,refl,.46f+.45f*powf(1-clamp1(-d.dot(normal)),4));
    col=col+sunlight*(powf(clamp1(mirror.dot(sun)),260)*161.0f);
 }else if(k==2&&h.t<95.f){
    Hit b;vec op=h.p+d*.055f;
    if(trace(op,d,24,b,false,true))col=mix(col,shade(b,d,rng,false),.24f);
 }
 float haze=(h.t/fog);
 float f=1-expf(-haze*haze*1.15f-haze*.19f);
 return mix(col,phase?vec{239,191,151}:vec{212,227,236},f);
}
void load(){
 ifstream src("work/reopened.npy",ios::binary);
 if(!src)src.open("work/volume.npy",ios::binary);
 vol.resize(size_t(A)*Y);
 src.seekg(-streamoff(vol.size()*2),ios::end);src.read((char*)vol.data(),vol.size()*2);
 ifstream f("work/shape.txt");int n;f>>n;
 for(int i=0;i<n;i++){
    Material m;int s;f>>m.col>>m.kind>>s;
    for(int j=0;j<s;j++){
        Piece b;float a;f>>b.lo>>b.hi>>b.rot>>b.axis>>a>>b.color;
        b.ca=cosf(a*PI/180);b.sa=sinf(a*PI/180);m.pieces.push_back(b);
    }
    materials.push_back(m);
 }
 auto reg=[](vec a,vec b,auto func){
    for(int z=floorf(a.z);z<=int(b.z);z++)
    for(int y=floorf(a.y);y<=int(b.y);y++)
    for(int x=floorf(a.x);x<=int(b.x);x++){
      if(!valid(x,y,z))continue;
      int idx=cell(x,y,z);vol[idx]|=32768;func(extra[idx]);
    }
 };
 int nn;f>>nn;
 for(int j=0;j<nn;j++){
    Detail a;f>>a.lo>>a.hi>>a.id;a.lo=a.lo+shift;a.hi=a.hi+shift;
    reg(a.lo,a.hi,[a](Extra& e){e.cubes.push_back(a);});
 }
 f>>nn;
 for(int j=0;j<nn;j++){
    Label l;float angle;
    f>>l.origin>>angle>>l.w>>l.h>>l.nx>>l.ny>>l.id>>l.offset;
    l.origin=l.origin+shift;angle*=PI/180;
    l.n={-sinf(angle),0,cosf(angle)};l.u={l.n.z,0,-l.n.x};
    vec s={fabsf(l.u.x)*l.w*.5f+.01f,0,fabsf(l.u.z)*l.w*.5f+.01f};
    reg(l.origin-s,l.origin+s+vec{0,l.h,0},[j](Extra& e){e.labels.push_back(j);});
    labels.push_back(l);
 }
 f>>nn;
 for(int j=0;j<nn;j++){
    RotBox a;f>>a.offset>>a.size>>a.u>>a.v>>a.w>>a.id;
    a.offset=a.offset+shift;rotBoxes.push_back(a);
    vec lo=a.offset,hi=lo;
    for(int mask=1;mask<8;mask++){
      vec t=a.offset;
      if(mask&1)t=t+a.u*a.size.x;
      if(mask&2)t=t+a.v*a.size.y;
      if(mask&4)t=t+a.w*a.size.z;
      for(int i=0;i<3;i++){lo[i]=min(lo[i],t[i]);hi[i]=max(hi[i],t[i]);}
    }
    reg(lo,hi,[j](Extra& e){e.angled.push_back(j);});
 }
 ifstream g("work/glyphs.raw",ios::binary);glyphs.assign(istreambuf_iterator<char>(g),{});
 if(!f||!src)throw runtime_error("Missing render input");
 RNG rnd={121};for(auto& i:ntable)i=rnd.rnd();
}
int main(int argc,char** argv){
 load();bool film=argc>1;omp_set_num_threads(film?12:14);if(film)_setmode(_fileno(stdout),_O_BINARY);
 ifstream jobs(film?argv[1]:"work/shots.txt");string name;vec pos,to;float fovy;int width,height,spp;
 while(jobs>>name>>width>>height>>spp>>pos>>to>>fovy>>fog>>sun>>phase){
    double begin=omp_get_wtime();sun=sun.norm();sunlight=phase?vec{1.13f,.85f,.54f}:vec{1.f,.954f,.841f};
    vec dir=(to-pos).norm(),right=dir.cross({0,1,0}).norm(),up=right.cross(dir).norm();pos=pos+shift;
    float w=fovy==-360.f?1.f:2*tanf(fovy*PI/360.f)/height;
    vector<unsigned char> pixels(width*height*3);
    #pragma omp parallel for schedule(dynamic,4)
    for(int j=0;j<height;j++){
        RNG rng={unsigned(j+1)*6173u};
        for(int i=0;i<width;i++){
            if(film)rng.n=(unsigned)(i*85283u+j*1639u+5713u);
            vec sum={0,0,0};
            for(int k=0;k<spp;k++){
                float fx=(i+(spp==1?.5f:rng.rnd())-width*.5f)*w,fy=(height*.5f-j-(spp==1?.5f:rng.rnd()))*w;
                if(film&&spp>=4){
                    int nx=spp%2==0?spp/2:spp,ny=spp%2==0?2:1;
                    fx=(i+(k%nx+.29f+.42f*rng.rnd())/nx-width*.5f)*w;
                    fy=(height*.5f-j-(k/nx+.29f+.42f*rng.rnd())/ny)*w;
                }
                vec d;
                if(fovy==-360.f){
                    float lon=(fx/(w*width))*2*PI,lat=(fy/(w*height))*PI;
                    d={sinf(lon)*cosf(lat),sinf(lat),-cosf(lon)*cosf(lat)};
                }else d=(dir+right*fx+up*fy).norm();
                sum=sum+ray(pos,d,rng);
            }
            sum=sum/(float)spp;
            for(int k=0;k<3;k++){
                float c=(sum[k]-105)*1.048f+109;
                if(c>226)c=226+29*(1-expf(-(c-226)*.03448f));
                pixels[(j*width+i)*3+k]=uint8_t(min(255.f,max(0.f,c)));
            }
        }
    }
    if(film){cout.write((char*)pixels.data(),pixels.size());cout.flush();continue;}
    ofstream out("work/"+name+".ppm",ios::binary);out<<"P6\n"<<width<<" "<<height<<"\n255\n";out.write((char*)pixels.data(),pixels.size());
    cout<<name<<" "<<(omp_get_wtime()-begin)<<" s"<<endl;
 }
 return 0;
}
