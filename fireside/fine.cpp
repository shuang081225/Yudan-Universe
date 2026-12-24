#include<cmath>
#include<algorithm>
using namespace std;
extern "C" void draw(float* p,int count,float t,unsigned char* out){
 const int W=576;
 static float depth[W*W];
 fill(depth,depth+W*W,-200);
 float a=cos(t),b=sin(t);
 for(int i=0;i<count;i++,p+=9){
 float z=p[2]*a-p[0]*b,X=(p[0]*a+p[2]*b+72)*4,Y=(p[1]*.995+z*.10+72)*4,Z=z*.995-p[1]*.10;
 float n=p[3]*a+p[5]*b,d=p[5]*a-p[3]*b,h=p[4];
 float view=d*.995-h*.10;
 if(view<0){n=-n;d=-d;h=-h;view=-view;}
 float l=-n*.48-h*.64+d*.60;
 float f=.61+.44*max(0.f,l)+.08*min(0.f,l);
 float spec=max(0.f,-n*.26f-h*.41f+d*.874f);
 spec*=spec;spec*=spec;spec*=spec;spec*=spec;spec*=spec;
 float rim=max(0.f,.45f-view);
 float g=spec*32+rim*rim*110;
 float shade=1;
 if(p[1]>-34&&p[1]<-18)shade=.66+.34*(p[1]+34)/16;
 for(int y=int(Y)-1;y<=int(Y)+2;y++)for(int x=int(X)-1;x<=int(X)+2;x++){
 if(x<0 || x>=W || y<0 || y>=W) continue;
 float ds=(x-X)*(x-X)+(y-Y)*(y-Y);
 if(ds>3.8)continue;
 int j=y*W+x;
 float v=Z-.24*ds;
 if(v<=depth[j])continue;
 depth[j]=v;
 for(int k=0;k<3;k++)out[j*4+k]=min(255.f,(p[6+k]*f+g)*shade+3+k*(1-f)*22);
 out[j*4+3]=255;
 }
 }
 for(int i=W*3;i<W*W-3*W;i++)if(depth[i]>-150){
 float delta=0;
 for(int j:{-2,2,-2*W,2*W,-W-1,W+1,W-1,-W+1})delta=max(delta,depth[i]-depth[i+j]);
 float f=delta>16?.24:delta>3?.52:delta>1.4?.78:1;
 for(int k=0;k<3;k++)out[i*4+k]=out[i*4+k]*f+(1-f)*(12+k*14);
 }
}
