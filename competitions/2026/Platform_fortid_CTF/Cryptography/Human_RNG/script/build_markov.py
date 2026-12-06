import numpy as np,re
s=open('script/block_data.h').read()
arr={name:np.array([float(x.strip().rstrip('f')) for x in re.search(r'B0_%s\[344\] = \{(.*?)\}'%name,s).group(1).split(',')]) for name in ['MASKS','CTS','FS']}
pairs=np.load('script/b0_pairs.npy');off=(arr['MASKS']+arr['CTS']).astype(int)%2
# Arrays for scoring all data and parity bytes, plus pairs crossing bytes.
with open('script/markov_data.h','w') as out:
 for name,a in [('OFF',off),('PA',pairs[:,0]),('PB',pairs[:,1])]:out.write('static const int H_%s[%d]={%s};\n'%(name,len(a),','.join(map(str,a))))
s=open('script/b0_all_nibbles.cu').read();s=s.replace('#include "block_data.h"','#include "block_data.h"\n#include "markov_data.h"')
a=s.index('    float score = 0.0f;');b=s.index('\n    return score;',a)
s=s[:a]+'''    uint8_t vals[43];
    for(int i=0;i<15;i++)vals[i]=data[i];
    for(int i=0;i<28;i++)vals[i+15]=ecc[i];
    float score=0;
    for(int i=0;i<43;i++)score+=d_table[i*256+vals[i]];
    for(int i=0;i<28;i++) {
      int a=d_pa[i], b=d_pb[i];
      int ka=((vals[a/8]>>(7-a%8))&1)^d_off[a];
      int kb=((vals[b/8]>>(7-b%8))&1)^d_off[b];
      score+= d_pairweight*(ka!=kb);
    }
''' +s[b:]
s=s.replace('__constant__ char d_alpha[27];','__constant__ char d_alpha[27];\n__constant__ float d_table[43*256],d_pairweight;\n__constant__ int d_pa[28],d_pb[28],d_off[344];')
s=s.replace('int main() {','int main(int argc, char **argv) {')
pos=s.index('    int max_out =')
s=s[:pos]+'''    float table[43*256]={0};
    float scale=argc>1?atof(argv[1]):0.5;
    float weight=argc>2?atof(argv[2]):0.85;
    for(int i=0;i<43;i++)for(int val=0;val<256;val++) {
      for(int k=0;k<8;k++) {
        int key=((val>>(7-k))&1)^H_OFF[8*i+k];
        table[i*256+val]+=scale*(2*key-1)*B0_FS[8*i+k];
      }
      for(int j=0;j<228;j++) {
        int a=H_PA[j],b=H_PB[j];
        if(a/8!=i)continue;
        int ka=((val>>(7-a%8))&1)^H_OFF[a];
        if(b>=344)table[i*256+val]+=weight*(ka!=b-344);
        else if(b/8==i) {
          int kb=((val>>(7-b%8))&1)^H_OFF[b];
          table[i*256+val]+=weight*(ka!=kb);
        }
      }
    }
    int pa[28],pb[28],nn=0;
    for(int j=0;j<228;j++)if(H_PB[j]<344 && H_PA[j]/8!=H_PB[j]/8) {
      pa[nn]=H_PA[j];pb[nn++]=H_PB[j];
    }
    cudaMemcpyToSymbol(d_table,table,sizeof(table));
    cudaMemcpyToSymbol(d_pa,pa,sizeof(pa));cudaMemcpyToSymbol(d_pb,pb,sizeof(pb));
    cudaMemcpyToSymbol(d_off,H_OFF,sizeof(H_OFF));cudaMemcpyToSymbol(d_pairweight,&weight,sizeof(weight));
''' +s[pos:]
s=s.replace('float min_thresh = 168.0f;', 'float min_thresh = argc>3?atof(argv[3]):215.0f;')
open('script/b0_markov.cu','w').write(s)
