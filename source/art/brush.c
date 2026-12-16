
#include <math.h>
#include <stdlib.h>
static unsigned s=1; static float rf(){s=s*1664525u+1013904223u;return (s>>8)/16777216.f;}
// src,ang: w*h ; cv: canvas rgb ; hm: height ; strokes of length L width B (px), n strokes
void strokes(int w,int h,const float*src,const float*ang,const float*msk,float*cv,float*hm,int n,float L,float B,float jit,float jc,float op,float bend,unsigned seed,float thr){
  s=seed; int nb=64; float br[64];
  for(int i=0;i<n;i++){ float x=rf()*w,y=rf()*h; int ix=x,iy=y; int q=iy*w+ix; if(msk&&rf()>msk[q])continue;
    float r=src[q*3],g=src[q*3+1],b=src[q*3+2]; float e=fabsf(cv[q*3]-r)+fabsf(cv[q*3+1]-g)+fabsf(cv[q*3+2]-b); if(e<thr)continue;
    float v=(rf()-.5f)*jc; r+=v+(rf()-.5f)*jc*.6f; g+=v+(rf()-.5f)*jc*.6f; b+=v+(rf()-.5f)*jc*.6f;
    for(int k=0;k<nb;k++)br[k]=.55f+.45f*rf(); for(int k=1;k<nb;k++)br[k]=br[k]*.6f+br[k-1]*.4f;
    float l=L*(.6f+.8f*rf()),bw=B*(.7f+.6f*rf()),a=ang[q]+(rf()-.5f)*jit; float cx=x-cosf(a)*l*.5f,cy=y-sinf(a)*l*.5f; int steps=(int)(l/ .7f)+1; float hh=.35f+.65f*rf();
    float lx=-1e9,ly=0;
    for(int t=0;t<steps;t++){ float u=t/(float)steps; int jx=cx,jy=cy; if(jx>=0&&jy>=0&&jx<w&&jy<h&&bend>0){float ta=ang[jy*w+jx];float da=atan2f(sinf(ta-a),cosf(ta-a)); if(da>1.5708f)da-=3.14159f; if(da<-1.5708f)da+=3.14159f; a+=da*bend;}
      cx+=cosf(a)*.7f; cy+=sinf(a)*.7f; float nx=-sinf(a),ny=cosf(a); float tw=bw*.5f*(u<.12f?.55f+u*3.75f:(u>.8f?1.f-(u-.8f)*2.2f:1.f)); float dry=u>.6f?(u-.6f)*1.6f:0;
      for(float d=-tw;d<=tw;d+=.6f){ int px=(int)(cx+nx*d+.5f),py=(int)(cy+ny*d+.5f); if(px<0||py<0||px>=w||py>=h)continue; int k=(int)((d/tw*.5f+.5f)*(nb-1)); float al=br[k]-dry; if(al<=0)continue; al=al*1.3f; if(al>1)al=1; al*=op; float ed=1.f-fabsf(d)/tw; if(ed<.15f)al*=ed/.15f;
        int z=py*w+px; float sh=.90f+.2f*br[k]; cv[z*3]+=(r*sh-cv[z*3])*al; cv[z*3+1]+=(g*sh-cv[z*3+1])*al; cv[z*3+2]+=(b*sh-cv[z*3+2])*al; hm[z]+=((hh*br[k]+(ed<.25f?.25f:0))-hm[z])*al*.8f; } } } }
