// Walk the rendered campus grid, including slab landings and directional stairs.
// The scene may have two independent ways through a cell, e.g. a bridge and the path underneath.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <limits>
#include <queue>
#include <vector>
using namespace std;
struct Next {
    uint32_t cost;
    int at;
    bool operator <(const Next& b)const {return cost>b.cost || (cost==b.cost && at>b.at);}
};
int main(int argc,char**argv){
    if(argc<3)return 1;
    ifstream in(argv[1],ios::binary);
    int header[6];in.read(reinterpret_cast<char*>(header),sizeof(header));
    if(!in)return 2;
    int h=header[0],w=header[1],layers=header[2];
    int N=h*w, size=layers*N, source=header[3]+header[4]*w+header[5]*N;
    vector<uint8_t> state(size),parent(size,0);
    in.read(reinterpret_cast<char*>(state.data()),size);
    if(!in || !state.at(source))return 3;
    vector<uint32_t> dist(size,numeric_limits<uint32_t>::max());
    priority_queue<Next> fringe;
    uint64_t count=0;
    parent[source]=255;dist[source]=0;fringe.push(Next{0,source});
    // East, north, west, south are identical to walk.py. Upper three bits carry shape information.
    const int shift[4]={1,-w,-1,w};
    while(!fringe.empty()){
        auto item=fringe.top();fringe.pop();
        int p=item.at;
        if(item.cost!=dist[p])continue;
        ++count;
        int row=p%N, z=row/w,x=row%w, a=state[p],ta=a>>5;
        for(int d=0;d<4;++d){
            if((d==0&&x==w-1)||(d==1&&!z)||(d==2&&!x)||(d==3&&z==h-1))continue;
            int base=p+shift[d];
            for(int dh=-1;dh<=1;++dh){
                int to=base+dh*N;
                if(to<0||to>=size)continue;
                int b=state[to];
                if(!b)continue;
                int tb=b>>5,delta=2*dh+int(ta==1)-int(tb==1);
                if(delta>1 || delta<-1){
                    // A stair rises from its low side, then exits at the top.
                    if(!((delta==2&&tb==d+2)||(delta==-2&&ta==((d+2)%4)+2)))continue;
                }
                if(delta==1 && ta==6)continue;
                if(delta==-1 && tb==6)continue;
                auto nd=item.cost+(a&31)+(b&31)+(delta?6:0);
                if(nd>=dist[to])continue;
                dist[to]=nd;parent[to]=1+((d+2)%4)*3+(1-dh);
                fringe.push(Next{nd,to});
            }
        }
    }
    ofstream out(argv[2],ios::binary);
    out.write(reinterpret_cast<char*>(parent.data()),size);
    cout<<"Footways reached "<<count<<" standing cells."<<endl;
    return out?0:4;
}
