/* بحث ثنائي الاتجاه عن سلسلة إعادة كتابة، نسخة C سريعة
   التعبير سلسلة مقوسة كاملة، والبحث بمهلة عقد لكل علاقة */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXE 256
#define MAXN 20000
typedef struct { char s[MAXE]; int dist; } Node;
static Node front_f[MAXN], front_b[MAXN], next_f[MAXN], next_b[MAXN];
static char seen_f[MAXN][MAXE], seen_b[MAXN][MAXE];
static int dist_f[MAXN], dist_b[MAXN];
static int nf, nb;
/* مطابقة نمط قانون على تعبير عند موضع، مع بيئة متغيرات */
static int match_at(const char *pat, const char *t, char env[3][MAXE], int bound[3], int *consumed) {
    if (pat[0]=='x'||pat[0]=='y'||pat[0]=='z') {
        int v=pat[0]-'x';
        /* طول التعبير الفرعي عند t */
        int d=0,i=0;
        if (t[0]=='(') { do { if(t[i]=='(')d++; else if(t[i]==')')d--; i++; } while(d>0); }
        else i=1;
        if (bound[v]) {
            if ((int)strlen(env[v])!=i || strncmp(env[v],t,i)) return 0;
        } else { bound[v]=1; memcpy(env[v],t,i); env[v][i]=0; }
        *consumed=i; return 1;
    }
    if (t[0]!='(') return 0;
    /* pat = (A op B) */
    int d=0,i=0,op=-1;
    for (i=0;pat[i];i++){ if(pat[i]=='(')d++; else if(pat[i]==')')d--;
        else if(d==1&&(pat[i]=='+'||pat[i]=='*')){op=i;break;} }
    if (op<0) return 0;
    char left[MAXE],right[MAXE];
    memcpy(left,pat+1,op-1); left[op-1]=0;
    strcpy(right,pat+op+1); right[strlen(right)-1]=0;
    int c1=0,c2=0;
    if (!match_at(left,t+1,env,bound,&c1)) return 0;
    if (t[1+c1]!=pat[op]) return 0;
    if (!match_at(right,t+1+c1+1,env,bound,&c2)) return 0;
    if (t[1+c1+1+c2]!=')') return 0;
    *consumed=1+c1+1+c2+1; return 1;
}
static void subst(const char *pat, char env[3][MAXE], int bound[3], char *out) {
    int o=0;
    for (int i=0;pat[i];i++){
        if ((pat[i]=='x'||pat[i]=='y'||pat[i]=='z') && bound[pat[i]-'x']) {
            int l=strlen(env[pat[i]-'x']); memcpy(out+o,env[pat[i]-'x'],l); o+=l;
        } else out[o++]=pat[i];
    }
    out[o]=0;
}
/* كل إعادة كتابة واحدة في أي موضع */
static int rewrites(const char *t, const char *pl, const char *pr, char out[][MAXE], int maxout) {
    int n=0, len=strlen(t);
    for (int pos=0;pos<len && n<maxout;pos++){
        if (t[pos]==')'||t[pos]=='+'||t[pos]=='*') continue;
        char env[3][MAXE]; int bound[3]={0,0,0}; int cons=0;
        if (match_at(pl,t+pos,env,bound,&cons)) {
            char rep[MAXE]; subst(pr,env,bound,rep);
            if (pos+(int)strlen(rep)+(len-pos-cons) < 64) {
                memcpy(out[n],t,pos); strcpy(out[n]+pos,rep); strcat(out[n],t+pos+cons); n++;
            }
        }
    }
    return n;
}
/* جدول تجزئة للمرئي: نفس منطق البحث تماما، بحث أسرع فقط */
#define HSIZE 65536
static int hash_f[HSIZE], hash_b[HSIZE];
static unsigned hash_str(const char *s){ unsigned h=2166136261u; while(*s){h^=(unsigned char)*s++; h*=16777619u;} return h&(HSIZE-1); }
static int in_seen(char seen[][MAXE], int dist[], int *table, const char *s, int *d) {
    unsigned h=hash_str(s);
    while (table[h]>=0){ int i=table[h]; if(!strcmp(seen[i],s)){*d=dist[i];return 1;} h=(h+1)&(HSIZE-1); }
    return 0;
}
static void seen_insert(char seen[][MAXE], int *table, int idx){
    unsigned h=hash_str(seen[idx]);
    while(table[h]>=0) h=(h+1)&(HSIZE-1);
    table[h]=idx;
}
static int prove(const char *pl,const char *pr,const char *tl,const char *tr,int max_nodes){
    if (!strcmp(tl,tr)) return 0;
    nf=1; nb=1;
    for(int i=0;i<HSIZE;i++){hash_f[i]=-1;hash_b[i]=-1;}
    strcpy(seen_f[0],tl); dist_f[0]=0; strcpy(front_f[0].s,tl); front_f[0].dist=0; seen_insert(seen_f,hash_f,0);
    strcpy(seen_b[0],tr); dist_b[0]=0; strcpy(front_b[0].s,tr); front_b[0].dist=0; seen_insert(seen_b,hash_b,0);
    int cf=1, cb=1, nodes=0;
    static char neigh[64][MAXE];
    while (cf>0 && cb>0) {
        if (nodes>max_nodes) return -1;
        if (cf<=cb) {
            int nn=0;
            for (int i=0;i<cf;i++){
                int m=rewrites(front_f[i].s,pl,pr,neigh,64);
                m+=rewrites(front_f[i].s,pr,pl,neigh+m,64-m);
                for (int k=0;k<m;k++){ nodes++; int d;
                    if (in_seen(seen_b,dist_b,hash_b,neigh[k],&d)) return front_f[i].dist+1+d;
                    if (!in_seen(seen_f,dist_f,hash_f,neigh[k],&d) && nf<MAXN){
                        strcpy(seen_f[nf],neigh[k]); dist_f[nf]=front_f[i].dist+1; seen_insert(seen_f,hash_f,nf); nf++;
                        strcpy(next_f[nn].s,neigh[k]); next_f[nn].dist=front_f[i].dist+1; nn++;
                    }
                }
            }
            memcpy(front_f,next_f,sizeof(Node)*nn); cf=nn;
        } else {
            int nn=0;
            for (int i=0;i<cb;i++){
                int m=rewrites(front_b[i].s,pl,pr,neigh,64);
                m+=rewrites(front_b[i].s,pr,pl,neigh+m,64-m);
                for (int k=0;k<m;k++){ nodes++; int d;
                    if (in_seen(seen_f,dist_f,hash_f,neigh[k],&d)) return front_b[i].dist+1+d;
                    if (!in_seen(seen_b,dist_b,hash_b,neigh[k],&d) && nb<MAXN){
                        strcpy(seen_b[nb],neigh[k]); dist_b[nb]=front_b[i].dist+1; seen_insert(seen_b,hash_b,nb); nb++;
                        strcpy(next_b[nn].s,neigh[k]); next_b[nn].dist=front_b[i].dist+1; nn++;
                    }
                }
            }
            memcpy(front_b,next_b,sizeof(Node)*nn); cb=nn;
        }
    }
    return -1;
}
int main(int argc,char**argv){
    int r=prove("(x+y)","(y+x)","((x+y)+z)","(z+(y+x))",20000);
    printf("اختبار معروف %d\n",r); fflush(stdout);
    if (argc<2) return 0;
    FILE *f=fopen(argv[1],"r"); if(!f){perror("open");return 1;}
    FILE *out=NULL;
    if(argc>=3){ out=fopen(argv[2],"w"); if(!out){perror("out");return 1;} }
    char line[2048];
    long total=0,solved=0; struct timespec a,b;
    clock_gettime(CLOCK_MONOTONIC,&a);
    while (fgets(line,sizeof line,f)){
        char *tok[16]; int nt=0; char *save=NULL;
        for(char *t=strtok_r(line," \t\r\n",&save); t && nt<16; t=strtok_r(NULL," \t\r\n",&save)) tok[nt++]=t;
        if(nt<4) continue;
        const char *id = nt>=7 ? tok[0] : "-";
        int o = nt>=7 ? 3 : 0;
        total++;
        int d=prove(tok[o],tok[o+1],tok[o+2],tok[o+3],20000);
        if (d>=0){ solved++; if(out){fprintf(out,"%s %ld %d\n",id,total,d); fflush(out);} }
    }
    clock_gettime(CLOCK_MONOTONIC,&b);
    double dt=(b.tv_sec-a.tv_sec)+(b.tv_nsec-a.tv_nsec)/1e9;
    printf("علاقات %ld حسمت %ld في %.2f ثانية\n",total,solved,dt);
    if(out) fclose(out);
    fclose(f);
    return 0;
}
