// Fraction of sampled lettering visible from an actual, fixed visitor camera.
#define main campus_render_entry
#include "render.cpp"
#undef main
int main(){
 load();int building,label;vec eye;
 ifstream input("work/sights.tsv");
 while(input>>building>>label>>eye){
   if(label<0||label>=int(labels.size()))continue;
   const Label& l=labels[label];eye=eye+shift;
   int count=0,visible=0;float depth=0;
   for(int j=0;j<l.ny;j+=2)for(int i=0;i<l.nx;i+=2){
      if(glyphs[l.offset+j*l.nx+i]<105)continue;
      vec end=l.origin+l.u*(((i+.5f)/l.nx-.5f)*l.w)+vec{0,(1.f-(j+.5f)/l.ny)*l.h,0};
      vec delta=end-eye;float distance=sqrtf(delta.dot(delta));Hit hit;
      bool ok=trace(eye,delta.norm(),distance+.3f,hit,false,false);
      if(ok&&hit.id==l.id&&fabsf(hit.t-distance)<.06f)visible++;
      else if(ok)depth+=max(0.f,distance-hit.t);
      count++;
   }
   cout<<building<<" "<<label<<" "<<count<<" "<<visible<<" "<<depth/max(1,count-visible)<<"\n";
 }
 return 0;
}
