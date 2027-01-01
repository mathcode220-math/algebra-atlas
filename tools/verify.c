/* verify.c - independent certificate checker for the two-operation atlas.
   Modes:
     verify countermodel <n> <plus-table> <times-table> <hyp-l> <hyp-r> <goal-l> <goal-r>
       Tables: n*n digits 0..n-1, row-major, no spaces.
       Checks hypothesis for all assignments and goal failure for one.
     verify chain <hyp-l> <hyp-r> <step0> <step1> ... <stepK>
       Each consecutive pair must differ by one hypothesis rewrite.
   Exit 0 and print OK when the certificate is valid. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXE 256
static int n; static int plus_t[64][64], times_t[64][64];
static int eval(const char *s, int env[3]) {
    if (s[0]=='x'||s[0]=='y'||s[0]=='z') return env[s[0]-'x'];
    /* s = (A op B) */
    int d=0, i, op=-1;
    for (i=0;s[i];i++){ if(s[i]=='(')d++; else if(s[i]==')')d--; else if(d==1&&(s[i]=='+'||s[i]=='*')) op=i; }
    char left[MAXE], right[MAXE];
    memcpy(left,s+1,op-1); left[op-1]=0;
    strcpy(right,s+op+1); right[strlen(right)-1]=0;
    int a=eval(left,env), b=eval(right,env);
    return s[op]=='+' ? plus_t[a][b] : times_t[a][b];
}
static int sub_len(const char *t){ int d=0,i=0; if(t[0]!='(') return 1; do{ if(t[i]=='(')d++; else if(t[i]==')')d--; i++; }while(d>0); return i; }
static int match_at(const char *pat, const char *t, char env[3][MAXE], int bound[3], int *consumed) {
    int tl=sub_len(t);
    if (pat[0]=='x'||pat[0]=='y'||pat[0]=='z') {
        int v=pat[0]-'x';
        if (bound[v]) { if ((int)strlen(env[v])!=tl || strncmp(env[v],t,tl)) return 0; }
        else { bound[v]=1; memcpy(env[v],t,tl); env[v][tl]=0; }
        *consumed=tl; return 1;
    }
    if (t[0]!='(') return 0;
    int pl_len=sub_len(pat+1), tl_len=sub_len(t+1);
    if (pat[1+pl_len]!=t[1+tl_len]) return 0;
    char pl[MAXE],pr[MAXE];
    memcpy(pl,pat+1,pl_len); pl[pl_len]=0;
    strcpy(pr,pat+2+pl_len); pr[strlen(pr)-1]=0;
    int c1,c2;
    if (!match_at(pl,t+1,env,bound,&c1)) return 0;
    if (!match_at(pr,t+2+tl_len,env,bound,&c2)) return 0;
    *consumed=tl; return 1;
}
static void subst(const char *pat, char env[3][MAXE], char *out) {
    int o=0;
    for (int i=0;pat[i];i++){
        if (pat[i]=='x'||pat[i]=='y'||pat[i]=='z'){ int l=strlen(env[pat[i]-'x']); memcpy(out+o,env[pat[i]-'x'],l); o+=l; }
        else out[o++]=pat[i];
    }
    out[o]=0;
}
static int one_step(const char *a, const char *b, const char *pl, const char *pr) {
    /* try every subterm position of a, rewrite by pl->pr or pr->pl, compare to b */
    int len=strlen(a);
    for (int dir=0;dir<2;dir++){
        const char *pat=dir?pr:pl, *rep=dir?pl:pr;
        for (int pos=0;pos<len;pos++){
            if (!(a[pos]=='('||a[pos]=='x'||a[pos]=='y'||a[pos]=='z')) continue;
            char env[3][MAXE]; int bound[3]={0,0,0}; int cons=0;
            if (!match_at(pat,a+pos,env,bound,&cons)) continue;
            char r[MAXE]; subst(rep,env,r);
            char cand[MAXE]; int o=0;
            memcpy(cand,a,pos); o=pos;
            strcpy(cand+o,r); o+=strlen(r);
            strcpy(cand+o,a+pos+cons);
            if (!strcmp(cand,b)) return 1;
        }
    }
    return 0;
}
int main(int argc,char**argv){
    if (argc>=2 && !strcmp(argv[1],"countermodel")){
        if (argc!=9){ fprintf(stderr,"usage: verify countermodel n plus times hyp-l hyp-r goal-l goal-r\n"); return 2; }
        n=atoi(argv[2]);
        if (n<1||n>64){ fprintf(stderr,"bad n\n"); return 2; }
        if ((int)strlen(argv[3])!=n*n||(int)strlen(argv[4])!=n*n){ fprintf(stderr,"table size mismatch\n"); return 2; }
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            plus_t[i][j]=argv[3][i*n+j]-'0'; times_t[i][j]=argv[4][i*n+j]-'0';
            if(plus_t[i][j]<0||plus_t[i][j]>=n||times_t[i][j]<0||times_t[i][j]>=n){ fprintf(stderr,"table value out of range\n"); return 2; }
        }
        int goal_fails=0;
        for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<n;z++){
            int env[3]={x,y,z};
            if (eval(argv[5],env)!=eval(argv[6],env)){ printf("FAIL hypothesis at %d %d %d\n",x,y,z); return 1; }
            if (eval(argv[7],env)!=eval(argv[8],env)) goal_fails=1;
        }
        if(!goal_fails){ printf("FAIL goal holds everywhere\n"); return 1; }
        printf("OK countermodel n=%d\n",n); return 0;
    }
    if (argc>=2 && !strcmp(argv[1],"chain")){
        if (argc<6){ fprintf(stderr,"usage: verify chain hyp-l hyp-r step0 step1 ...\n"); return 2; }
        for(int i=5;i<argc;i++){
            if(!one_step(argv[i-1],argv[i],argv[2],argv[3])){
                printf("FAIL step %d: %s -> %s\n",i-4,argv[i-1],argv[i]); return 1;
            }
        }
        printf("OK chain %d steps\n",argc-5); return 0;
    }
    fprintf(stderr,"usage: verify countermodel|chain ...\n"); return 2;
}
