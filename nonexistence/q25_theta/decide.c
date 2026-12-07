/* decide.c : complete decision of a theta-symmetric instance whose feasibility vector has one row of type
   (6,3), one of type (4,1), two of type (2,1), two of type (3,3) and ONE free full master (1-rotational
   S(2,6,376) over C5 x (F25:C3) with theta of order 4).

   Step 1: all hexads {0,g1<...<g5} whose 15 differences lie in 15 distinct free columns; the supports go into a
           hash set (the supports of the free full masters).
   Step 2: all choices of the special rows covering the non-free columns exactly, pairwise disjoint on the free
           columns; for every pair of disjoint (3,3) rows inside the residual, look the last 15 columns up.

   usage: decide file [maxsol [short]]   (file written by decide_c.py; a third argument tests the other vector:
          the residual of 25 free columns is covered by five rows of type (3,3) and there is no free master)                                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
typedef uint64_t u64;
#define MAXN 1024
static int N, NF, NN;
static short T[MAXN][MAXN]; static int inv[MAXN], colpos[MAXN];
typedef struct { u64 nm, fm; int b[6]; } Row;
static Row *R63, *R41, *R21, *R33; static int n63, n41, n21, n33;
/* hash set of 64-bit masks (open addressing; 0 = empty) */
static u64 *H; static u64 HM; static u64 hcount;
static inline u64 mix(u64 x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; return x ^ (x >> 33); }
static void hins(u64 k) { u64 i = mix(k) & HM; while (H[i]) { if (H[i] == k) return; i = (i + 1) & HM; } H[i] = k; hcount++; }
static inline int hhas(u64 k) { u64 i = mix(k) & HM; while (H[i]) { if (H[i] == k) return 1; i = (i + 1) & HM; } return 0; }
static u64 leaves;
static int cur[6];
static void rec(int depth, int start, u64 used) {
    if (depth == 5) { leaves++; hins(used); return; }
    for (int g = start; g < N; g++) {
        int c = colpos[g]; if (c < 0) continue;
        u64 u = used; if (u >> c & 1) continue; u |= 1ULL << c;
        int ok = 1;
        for (int j = 0; j < depth; j++) {
            int d = colpos[T[inv[cur[j]]][g]];
            if (d < 0 || (u >> d & 1)) { ok = 0; break; }
            u |= 1ULL << d;
        }
        if (!ok) continue;
        cur[depth] = g; rec(depth + 1, g + 1, u);
    }
}
static int find_master(u64 mask, int *out) {   /* a hexad through 0 with support exactly mask */
    static int c2[6]; int st[6]; u64 us[6];
    int depth = 0; st[0] = 1; us[0] = 0;
    while (depth >= 0) {
        int g = st[depth]; if (g >= N) { depth--; if (depth >= 0) st[depth]++; continue; }
        int c = colpos[g]; u64 u = us[depth]; int ok = (c >= 0) && (mask >> c & 1) && !(u >> c & 1);
        if (ok) { u |= 1ULL << c;
            for (int j = 0; j < depth && ok; j++) { int d = colpos[T[inv[c2[j]]][g]];
                if (d < 0 || !(mask >> d & 1) || (u >> d & 1)) ok = 0; else u |= 1ULL << d; } }
        if (!ok) { st[depth]++; continue; }
        c2[depth] = g;
        if (depth == 4) { out[0] = 0; for (int j = 0; j < 5; j++) out[j + 1] = c2[j]; return 1; }
        depth++; st[depth] = g + 1; us[depth] = u;
    }
    return 0;
}
static void prow(const char *nm, Row *r) { printf("%s", nm); for (int j = 0; j < 6; j++) printf(" %d", r->b[j]); printf("\n"); }
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r"); int maxsol = argc > 2 ? atoi(argv[2]) : 3; int allshort = argc > 3;
    if (!f || fscanf(f, "%d %d %d", &N, &NF, &NN) != 3) return 1;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) { int x; fscanf(f, "%d", &x); T[i][j] = (short)x; }
    for (int i = 0; i < N; i++) fscanf(f, "%d", &inv[i]);
    for (int i = 0; i < N; i++) fscanf(f, "%d", &colpos[i]);
    char tag[8]; int a, b, cnt;
    while (fscanf(f, "%7s %d %d %d", tag, &a, &b, &cnt) == 4) {
        Row *r = malloc(sizeof(Row) * (cnt + 1));
        for (int i = 0; i < cnt; i++) { unsigned long long x, y; fscanf(f, "%llu %llu", &x, &y); r[i].nm = x; r[i].fm = y;
            for (int j = 0; j < 6; j++) fscanf(f, "%d", &r[i].b[j]); }
        if (a == 6 && b == 3) { R63 = r; n63 = cnt; } else if (a == 4 && b == 1) { R41 = r; n41 = cnt; }
        else if (a == 2 && b == 1) { R21 = r; n21 = cnt; } else if (a == 3 && b == 3) { R33 = r; n33 = cnt; }
        else { fprintf(stderr, "unexpected row type (%d,%d)\n", a, b); }
    }
    fclose(f);
    printf("N %d, free columns %d, non-free %d; rows (6,3) %d, (4,1) %d, (2,1) %d, (3,3) %d\n", N, NF, NN, n63, n41, n21, n33);
    clock_t t0 = clock();
    HM = (1ULL << 27) - 1; H = calloc(HM + 1, sizeof(u64));
    if (!allshort) rec(0, 1, 0);
    printf("step 1: %llu hexads through the identity, %llu distinct supports, %.0fs\n", (unsigned long long)leaves,
           (unsigned long long)hcount, (double)(clock() - t0) / CLOCKS_PER_SEC); fflush(stdout);
    u64 ALLN = (NN == 64 ? ~0ULL : (1ULL << NN) - 1), ALLF = (1ULL << NF) - 1;
    u64 nprim = 0, ntest = 0; int nsol = 0;
    int *ks = malloc(sizeof(int) * n33);
    for (int i6 = 0; i6 < n63; i6++) for (int i4 = 0; i4 < n41; i4++) {
        if ((R63[i6].nm & R41[i4].nm) || (R63[i6].fm & R41[i4].fm)) continue;
        u64 rem = ALLN & ~(R63[i6].nm | R41[i4].nm), f64 = R63[i6].fm | R41[i4].fm;
        for (int i1 = 0; i1 < n21; i1++) {
            if ((R21[i1].nm & ~rem) || (R21[i1].fm & f64)) continue;
            u64 m2 = rem & ~R21[i1].nm, u1 = f64 | R21[i1].fm;
            for (int i2 = i1 + 1; i2 < n21; i2++) {
                if (R21[i2].nm != m2 || (R21[i2].fm & u1)) continue;
                u64 res = ALLF & ~(u1 | R21[i2].fm); nprim++;
                int nk = 0; for (int k = 0; k < n33; k++) if (!(R33[k].fm & ~res)) ks[nk++] = k;
                if (allshort) {   /* second vector: the residual is a union of disjoint (3,3) rows, no free master */
                    u64 stk[8]; int idx[8]; int d = 0; stk[0] = res; idx[0] = 0; ntest++;
                    while (d >= 0) {
                        if (!stk[d]) { nsol++; printf("SOLUTION %d (all short)\n", nsol); prow("M", &R63[i6]); prow("M", &R41[i4]);
                            prow("M", &R21[i1]); prow("M", &R21[i2]); for (int j = 0; j < d; j++) prow("M", &R33[ks[idx[j] - 1]]);
                            fflush(stdout); if (nsol >= maxsol) goto done; d--; continue; }
                        u64 low = stk[d] & -stk[d]; int found = 0;
                        while (idx[d] < nk) { u64 m = R33[ks[idx[d]++]].fm;
                            if ((m & low) && !(m & ~stk[d])) { stk[d + 1] = stk[d] & ~m; idx[d + 1] = 0; d++; found = 1; break; } }
                        if (!found) d--;
                    }
                    continue;
                }
                for (int x = 0; x < nk; x++) for (int y = x + 1; y < nk; y++) {
                    if (R33[ks[x]].fm & R33[ks[y]].fm) continue;
                    u64 last = res & ~(R33[ks[x]].fm | R33[ks[y]].fm); ntest++;
                    if (hhas(last)) {
                        int M[6]; if (!find_master(last, M)) { printf("hash hit without master?\n"); continue; }
                        printf("SOLUTION %d\n", ++nsol);
                        prow("M", &R63[i6]); prow("M", &R41[i4]); prow("M", &R21[i1]); prow("M", &R21[i2]);
                        prow("M", &R33[ks[x]]); prow("M", &R33[ks[y]]);
                        printf("M"); for (int j = 0; j < 6; j++) printf(" %d", M[j]); printf("\n"); fflush(stdout);
                        if (nsol >= maxsol) goto done;
                    }
                }
            }
        }
        printf("  (6,3) row %d, (4,1) row %d: primaries %llu, tests %llu, solutions %d, %.0fs\n", i6, i4,
               (unsigned long long)nprim, (unsigned long long)ntest, nsol, (double)(clock() - t0) / CLOCKS_PER_SEC); fflush(stdout);
    }
done:
    printf("%s: %llu primaries, %llu residual tests, %d solutions, %.0fs\n", nsol >= maxsol ? "STOPPED" : "COMPLETE",
           (unsigned long long)nprim, (unsigned long long)ntest, nsol, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
