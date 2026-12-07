#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#define CAP (1<<22)
static uint64_t keys[CAP];
static uint32_t values[CAP];
static uint64_t masks[CAP];
static uint32_t codes[CAP];
static int n;
static int id[15][7],w[3]={1,2,4},t[6];
static uint64_t masklookup(int a,int b,int x,int y){
 int d=(b-a+15)%15,z=w[(3-a%3)%3]*(y-x+7)%7;
 return 1ull<<id[d][z];
}
static void add(uint64_t m,uint32_t c){
 unsigned h=(unsigned)((m*0x9e3779b97f4a7c15ull)>>(64-22));
 while(keys[h]&&keys[h]!=m)h=(h+1)&(CAP-1);
 if(!keys[h]){keys[h]=m;values[h]=c;masks[n]=m;codes[n++]=c;}
}
static int lookup(uint64_t m,uint32_t *c){
 unsigned h=(unsigned)((m*0x9e3779b97f4a7c15ull)>>(64-22));
 while(keys[h]&&keys[h]!=m)h=(h+1)&(CAP-1);
 if(keys[h]){*c=values[h];return 1;}return 0;
}
static void rec(int i,uint64_t mask,uint32_t code){
 if(i==6){add(mask,code);return;}
 for(int a=0;a<15;a++){
   if(!i&&a%5!=0)continue; // common Z5 translation
   uint64_t m=mask;int ok=1;
   for(int j=0;j<i;j++){uint64_t b=masklookup(t[j],a,j+1,i+1);if(m&b){ok=0;break;}m|=b;}
   if(ok){t[i]=a;rec(i+1,m,code*15+a);}
 }
}
static void printcode(uint32_t code){
 int a[6];for(int i=5;i>=0;i--){a[i]=code%15;code/=15;}
 for(int i=0;i<6;i++)printf("(%d,%d) ",a[i],i+1);puts("");
}
int main(void){
 for(int d=0;d<15;d++)for(int z=1;z<7;z++)id[d][z]=-1;
 int k=0;
 for(int d=0;d<15;d++)for(int z=1;z<7;z++){
   if(id[d][z]>=0)continue;
   int e=(15-d)%15,v=(7-w[(3-d%3)%3]*z%7)%7;
   id[d][z]=id[e][v]=k++;
 }
 rec(0,0,0);
 printf("catalogue %d\n",n);fflush(stdout);
 uint64_t full=(1ull<<45)-1;
 for(int i=0;i<n;i++){
   if(!(masks[i]&1))continue;
   for(int j=i+1;j<n;j++){
     if(masks[i]&masks[j])continue;
     uint32_t c;
     if(lookup(full^masks[i]^masks[j],&c)){
       printcode(codes[i]);printcode(codes[j]);printcode(c);return 0;
     }
   }
   // The second block can precede the first in the enumeration.
   for(int j=0;j<i;j++){
     if(masks[i]&masks[j])continue;
     uint32_t c;
     if(lookup(full^masks[i]^masks[j],&c)){
       printcode(codes[i]);printcode(codes[j]);printcode(c);return 0;
     }
   }
 }
 puts("No exact cover");
}
