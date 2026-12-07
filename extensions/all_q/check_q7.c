#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#define CAP (6*759375)
static uint64_t masks[CAP];
static size_t len;
static int field[6],label[6],id[15][7];
static int w[3]={1,2,4};
static void enumerate(int i,uint64_t mask){
    if(i==6){masks[len++]=mask;return;}
    for(int a=0;a<15;a++){
        uint64_t m=mask;int ok=1;
        for(int j=0;j<i;j++){
            int d=(a-label[j]+15)%15;
            int z=w[(3-label[j]%3)%3]*(field[i]-field[j]+7)%7;
            uint64_t b=1ull<<id[d][z];
            if(m&b){ok=0;break;}m|=b;
        }
        if(ok){label[i]=a;enumerate(i+1,m);}
    }
}
static int cmp(const void *x,const void *y){
    uint64_t a=*(const uint64_t*)x,b=*(const uint64_t*)y;
    return (a>b)-(a<b);
}
int main(void){
    int n=0;
    for(int d=0;d<15;d++)for(int z=1;z<7;z++)id[d][z]=-1;
    for(int d=0;d<15;d++)for(int z=1;z<7;z++){
        if(id[d][z]>=0)continue;
        int dd=(15-d)%15, zz=(7-w[(3-d%3)%3]*z%7)%7;
        id[d][z]=id[dd][zz]=n++;
    }
    // Normalize a point to the identity, instead of normalizing the missing field coordinate.
    for(int missing=1;missing<=6;missing++){
        int k=0;for(int z=0;z<7;z++)if(z!=missing)field[k++]=z;
        label[0]=0;enumerate(1,0);
    }
    size_t raw=len;
    qsort(masks,len,sizeof(masks[0]),cmp);
    size_t k=0;for(size_t i=0;i<len;i++)if(!i||masks[i]!=masks[i-1])masks[k++]=masks[i];
    len=k;
    printf("Raw admissible blocks: %zu; distinct masks: %zu\n",raw,len);
    fflush(stdout);
    uint64_t full=(1ull<<45)-1;
    uint64_t pairs=0,solutions=0;
    for(size_t i=0;i<len;i++)if(masks[i]&1){
        for(size_t j=0;j<len;j++){
            if(masks[i]&masks[j])continue;
            pairs++;
            uint64_t target=full^masks[i]^masks[j];
            if(bsearch(&target,masks,len,sizeof(masks[0]),cmp))solutions++;
        }
    }
    printf("Disjoint pairs considered: %llu; ordered completions: %llu\n",(unsigned long long)pairs,(unsigned long long)solutions);
    return solutions!=0;
}
