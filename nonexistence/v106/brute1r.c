/* Method B for (G,Q,6,1) difference families (1-rotational S(2,6,|G|+1) when |Q| = 5), generalizing
   ../s81/brute81.c by a hole Q: no difference of a base block may lie in Q.
   Block catalogue by brute force: every 6-subset B containing the identity is tested directly.
   Its stabilizer s = #{g in B : gB = B}; B is admissible if each element of Delta(B) = {x^-1 y}
   occurs exactly s times.  B is kept if it is the least sorted left translate containing 1 (one
   representative per translation class).  Then all exact covers of the classes {d, d^-1} are
   counted with Algorithm X (branching on the lowest uncovered class), by profile (f, s).
   usage: brute1r tab.txt hole.txt [max_solutions [part nparts]]
          (tab.txt: "n one" then the n x n table; hole.txt: the elements of Q; with part/nparts only
           the top-level branches with index = part mod nparts are searched) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int n, one, *T, *inv, *cls, NI, inQ[4096], part = 0, nparts = 1;
typedef struct { uint64_t m; int s, B[6]; } Row;
static Row *R; static long nr = 0, cap = 0;
static int cmpi(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }
static void test(int *B) {
  static int inB[4096]; for (int i = 0; i < 6; i++) inB[B[i]] = 1;
  int s = 0;
  for (int i = 0; i < 6; i++) { int g = B[i], ok = 1; for (int j = 0; j < 6; j++) if (!inB[T[g * n + B[j]]]) { ok = 0; break; } s += ok; }
  int cnt[4096]; int ds[30], k = 0, good = 1;
  for (int i = 0; i < 6; i++) for (int j = 0; j < 6; j++) if (i != j) { int d = T[inv[B[i]] * n + B[j]]; ds[k++] = d; cnt[d] = 0; }
  for (int i = 0; i < 30; i++) { cnt[ds[i]]++; if (inQ[ds[i]]) good = 0; }
  for (int i = 0; i < 30 && good; i++) if (cnt[ds[i]] != s) { good = 0; break; }
  for (int i = 0; i < 6; i++) inB[B[i]] = 0;
  if (!good) return;
  /* canonical: least sorted translate x^-1 B, x in B */
  int best[6], cur[6], first = 1;
  for (int i = 0; i < 6; i++) {
    for (int j = 0; j < 6; j++) cur[j] = T[inv[B[i]] * n + B[j]];
    qsort(cur, 6, sizeof(int), cmpi);
    if (first || memcmp(cur, best, sizeof cur) < 0) { memcpy(best, cur, sizeof cur); first = 0; }
  }
  int sb[6]; memcpy(sb, B, sizeof sb); qsort(sb, 6, sizeof(int), cmpi);
  if (memcmp(sb, best, sizeof sb)) return;
  uint64_t m = 0; for (int i = 0; i < 30; i++) m |= 1ULL << cls[ds[i]];
  if (nr == cap) { cap = cap ? 2 * cap : 1 << 16; R = realloc(R, cap * sizeof(Row)); }
  R[nr].m = m; R[nr].s = s; memcpy(R[nr].B, sb, sizeof sb); nr++;
}
/* Algorithm X over bitmasks: the candidate list of a node holds exactly the rows disjoint from the
   current cover; branch on the rows that contain the lowest uncovered class. */
static uint64_t FULL;
static long long nsol = 0, maxsol, prof[64]; static long chosen[64]; static int depth = 0; static long long nodes = 0;
static int firstsol[64], nfirst = -1;
static void search(uint64_t cov, const long *list, long nl) {
  nodes++;
  if (cov == FULL) {
    int f = 0, sh = 0; for (int i = 0; i < depth; i++) { if (R[chosen[i]].s == 1) f++; else sh++; }
    prof[f * 8 + sh]++;
    if (nsol == 0) { nfirst = depth; for (int i = 0; i < depth; i++) firstsol[i] = (int)chosen[i]; }
    nsol++; return;
  }
  int c = __builtin_ctzll(~cov & FULL);
  long *sub = malloc(sizeof(long) * (nl + 1)); long branch = 0;
  for (long k = 0; k < nl && nsol < maxsol; k++) {
    long r = list[k];
    if (!(R[r].m >> c & 1)) continue;
    if (depth == 0 && branch++ % nparts != part) continue;
    uint64_t nc = cov | R[r].m; long ns = 0;
    for (long j = 0; j < nl; j++) if (!(R[list[j]].m & nc)) sub[ns++] = list[j];
    chosen[depth++] = r; search(nc, sub, ns); depth--;
  }
  free(sub);
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 1; }
  FILE *h = fopen(argv[2], "r"); if (!h) { perror(argv[2]); return 1; }
  for (int x; fscanf(h, "%d", &x) == 1;) inQ[x] = 1;
  fclose(h);
  maxsol = argc > 3 ? atoll(argv[3]) : 1000000000LL;
  if (argc > 5) { part = atoi(argv[4]); nparts = atoi(argv[5]); }
  if (fscanf(f, "%d %d", &n, &one) != 2 || n > 4096) return 1;
  T = malloc(sizeof(int) * n * n); for (int i = 0; i < n * n; i++) if (fscanf(f, "%d", &T[i]) != 1) return 1;
  fclose(f);
  inv = malloc(sizeof(int) * n); for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) if (T[a * n + b] == one) inv[a] = b;
  cls = malloc(sizeof(int) * n); for (int d = 0; d < n; d++) cls[d] = -1;
  NI = 0; for (int d = 0; d < n; d++) if (!inQ[d] && d != one && cls[d] < 0) { cls[d] = NI; cls[inv[d]] = NI; NI++; }
  if (NI > 64) { fprintf(stderr, "too many classes\n"); return 1; }
  FULL = NI == 64 ? ~0ULL : (1ULL << NI) - 1;
  /* all 5-subsets of G \ {1} */
  int oth[4096], m = 0; for (int x = 0; x < n; x++) if (x != one) oth[m++] = x;
  int B[6]; B[0] = one; long long tested = 0;
  for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++)
    for (int d = c + 1; d < m; d++) for (int e = d + 1; e < m; e++) {
      B[1] = oth[a]; B[2] = oth[b]; B[3] = oth[c]; B[4] = oth[d]; B[5] = oth[e]; test(B); tested++;
    }
  long nf = 0, ns = 0; for (long i = 0; i < nr; i++) { if (R[i].s == 1) nf++; else ns++; }
  printf("%s (part %d/%d): n=%d, |Q|=%d, %d classes, %lld six-subsets tested; admissible up to translation: %ld full, %ld short", argv[1], part, nparts, n, (int)({int q = 0; for (int x = 0; x < n; x++) q += inQ[x]; q;}), NI, tested, nf, ns);
  { int sc[7] = {0}; for (long i = 0; i < nr; i++) sc[R[i].s]++; printf(" (stabilizer orders:"); for (int s = 1; s <= 6; s++) if (sc[s]) printf(" %d:%d", s, sc[s]); printf(")\n"); }
  long *all = malloc(sizeof(long) * (nr + 1)); for (long i = 0; i < nr; i++) all[i] = i;
  fflush(stdout);
  search(0, all, nr);
  printf("exact covers found: %lld%s (search nodes %lld)", nsol, nsol >= maxsol ? " (stopped at cap)" : "", nodes);
  for (int p = 0; p < 64; p++) if (prof[p]) printf("  [f=%d,s=%d]: %lld", p / 8, p % 8, prof[p]);
  printf("\n");
  if (nfirst >= 0) {
    printf("first solution:");
    for (int i = 0; i < nfirst; i++) { Row *r = &R[firstsol[i]]; printf(" {"); for (int j = 0; j < 6; j++) printf(j ? ",%d" : "%d", r->B[j]); printf("}/%d", r->s); }
    printf("\n");
  }
  return 0;
}
