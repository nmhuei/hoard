#include <bits/stdc++.h>
using namespace std;
using u64=uint64_t;
static constexpr int W=512,H=116,NWORD=8;
using Grid=array<u64,H*NWORD>;
using Mask=vector<int>;
Grid makezero(){Grid a{};return a;}
void addmask(Grid &g,const Mask &m,bool toggle=false){
 for(int p:m){int y=p/W,x=p%W; if(toggle)g[y*NWORD+x/64]^=1ULL<<(x%64);else g[y*NWORD+x/64]|=1ULL<<(x%64);}
}
Grid step(const Grid &s){
 Grid t{};
 for(int y=1;y<H-1;y++){
  const u64 *u=&s[(y-1)*NWORD],*c=&s[y*NWORD],*d=&s[(y+1)*NWORD];
  for(int x=0;x<NWORD;x++){
   u64 a=u[x],b=c[x],z=d[x];
   u64 au=(a<<1)|(x?u[x-1]>>63:0),ad=(a>>1)|(x<NWORD-1?u[x+1]<<63:0);
   u64 bu=(b<<1)|(x?c[x-1]>>63:0),bd=(b>>1)|(x<NWORD-1?c[x+1]<<63:0);
   u64 zu=(z<<1)|(x?d[x-1]>>63:0),zd=(z>>1)|(x<NWORD-1?d[x+1]<<63:0);
   u64 one=0,two=0,tooMany=0;
#define ADD(q) {u64 temp=(q);u64 cy=one&temp;one^=temp;u64 cy2=two&cy;two^=cy;tooMany|=cy2;}
   ADD(au);ADD(a);ADD(ad);ADD(bu);ADD(bd);ADD(zu);ADD(z);ADD(zd);
#undef ADD
   u64 v=(~tooMany)&two&(one|b);
   t[y*NWORD+x]=v;
  }
 }
 return t;
}
Grid simulate(Grid g){for(int n=0;n<18;n++)g=step(g);return g;}
Grid obs;
int error(const Grid &g,int stop){
 int cnt=0;
 for(int y=32;y<68;y++){
  for(int x=41;x<41+stop;x++){
   if(((g[y*NWORD+x/64]^obs[y*NWORD+x/64])>>(x%64))&1)cnt++;
  }
 }
 return cnt;
}
int firstMismatch(const Grid &g,int stop){
 for(int x=41;x<41+stop;x++)for(int y=32;y<68;y++)
  if(((g[y*NWORD+x/64]^obs[y*NWORD+x/64])>>(x%64))&1)return x-41;
 return stop;
}
Mask loadmask(istream &in){int n;in>>n;Mask m(n);for(int &p:m)in>>p;return m;}
int main(int argc,char**argv){
 ifstream in("83_data.txt");int w,h,az,np,stop1,stop2,stop3;in>>w>>h>>az>>np>>stop1>>stop2>>stop3;
 if(w!=W||h!=H){cerr<<"size error\n";return 1;}
 vector<char> abc(az);for(auto &c:abc){int v;in>>v;c=(char)v;}
 Mask base=loadmask(in);
 vector<vector<Mask>> single(3,vector<Mask>(az));
 for(int pos=0;pos<3;pos++)for(int i=0;i<az;i++)single[pos][i]=loadmask(in);
 vector<vector<vector<Mask>>> pair(2,vector<vector<Mask>>(az,vector<Mask>(az)));
 for(int pos=0;pos<2;pos++)for(int i=0;i<az;i++)for(int j=0;j<az;j++)pair[pos][i][j]=loadmask(in);
 obs=makezero();addmask(obs,loadmask(in));
 Grid root=makezero();addmask(root,base);
 auto pre=simulate(root);
 cerr<<"Loaded glyphs "<<az<<" known-prefix-first-mismatch "<<firstMismatch(pre,382)<<"\n";
 int n1=0,n2=0,n3=0;
 vector<tuple<int,int,int,string>> good;
 for(int a=0;a<az;a++){
  Grid A=root;addmask(A,single[0][a]);
  if(error(simulate(A),stop1))continue;
  n1++;
  for(int b=0;b<az;b++){
   Grid B=A;addmask(B,single[1][b]);addmask(B,pair[0][a][b],true);
   if(error(simulate(B),stop2))continue;
   n2++;
   for(int c=0;c<az;c++){
    Grid C=B;addmask(C,single[2][c]);addmask(C,pair[1][b][c],true);
    auto fin=simulate(C);
    if(error(fin,stop3))continue;
    n3++;
    string s;s+=abc[a];s+=abc[b];s+=abc[c];
    good.emplace_back(-firstMismatch(fin,382),error(fin,min(382,stop3+18)),error(fin,min(382,stop3+28)),s);
   }
  }
  if(a%10==0)cerr<<"progress "<<a<<" branch counts "<<n1<<" "<<n2<<" "<<n3<<"\n";
 }
 cerr<<"FINAL COUNTS first="<<n1<<" second="<<n2<<" third="<<n3<<"\n";
 sort(good.begin(),good.end());
 for(auto &[f,e130,e140,s]:good)cout<<s<<" first="<<-f<<" errors130="<<e130<<" errors140="<<e140<<"\n";
}
