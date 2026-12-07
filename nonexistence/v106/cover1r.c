/* Method A, search stage (independent of brute81.c): counts all exact covers in a rows file
   written by gen81.py.  Short blocks are chosen first, as sets of pairwise disjoint rows; for each
   such set the residual R of uncovered classes is split into |R|/15 full blocks, branching on the
   full blocks whose lowest class is the lowest class of R (the last one by table lookup).
   usage: cover81 file.rows [max_solutions [part nparts]]
   (with part/nparts only the sets whose first short block has index = part mod nparts are searched,
    and the empty set only for part 0) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int NI; static uint64_t FULL;
static uint64_t *Fm, *Sm; static long nf = 0, ns = 0;
static long *Fstart; static long *Fidx;            /* full blocks grouped by lowest class */
/* open-addressing hash: full mask -> number of full blocks with that class set */
static uint64_t *Hk; static long *Hv; static long Hn;
static long hget(uint64_t m) {
  long h = (long)((m * 0x9E3779B97F4A7C15ULL) >> 20) & (Hn - 1);
  while (Hk[h]) { if (Hk[h] == m) return Hv[h]; h = (h + 1) & (Hn - 1); }
  return 0;
}
static void hadd(uint64_t m) {
  long h = (long)((m * 0x9E3779B97F4A7C15ULL) >> 20) & (Hn - 1);
  while (Hk[h] && Hk[h] != m) h = (h + 1) & (Hn - 1);
  Hk[h] = m; Hv[h]++;
}
static long long maxsol, total = 0, prof[16], cliques[16]; static int part = 0, nparts = 1;
static long long split(uint64_t R, int k) {      /* decompositions of R into k full blocks */
  if (k == 0) return R == 0;
  if (k == 1) return hget(R);
  int c = __builtin_ctzll(R); long long t = 0;
  for (long j = Fstart[c]; j < Fstart[c + 1]; j++) {
    uint64_t m = Fm[Fidx[j]];
    if ((m & R) == m) t += split(R & ~m, k - 1);
  }
  return t;
}
static void shorts(long from, uint64_t cov, int depth) {
  if (total >= maxsol) return;
  if (depth == 1 && (from - 1) % nparts != part) return;
  if (depth == 0 && part != 0) { for (long i = 0; i < ns; i++) shorts(i + 1, Sm[i], 1); return; }
  cliques[depth]++;
  uint64_t R = FULL & ~cov; int r = __builtin_popcountll(R);
  if (r % 15 == 0) { long long t = split(R, r / 15); prof[depth] += t; total += t; }
  for (long i = from; i < ns; i++) if (!(Sm[i] & cov)) shorts(i + 1, cov | Sm[i], depth + 1);
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 1; }
  maxsol = argc > 2 ? atoll(argv[2]) : (1LL << 62);
  if (argc > 4) { part = atoi(argv[3]); nparts = atoi(argv[4]); }
  long NR; if (fscanf(f, "%d %ld", &NI, &NR) != 2 || NI > 64) return 1;
  FULL = NI == 64 ? ~0ULL : (1ULL << NI) - 1;
  Fm = malloc(sizeof(uint64_t) * NR); Sm = malloc(sizeof(uint64_t) * NR);
  static char line[1 << 16]; if (!fgets(line, sizeof line, f)) return 1;
  for (long r = 0; r < NR; r++) {
    if (!fgets(line, sizeof line, f)) { fprintf(stderr, "short file\n"); return 1; }
    char *bar = strchr(line, '|'); if (!bar) return 1;
    *bar = 0; uint64_t m = 0; int cnt = 0; char *p = line, *e;
    for (;;) { long v = strtol(p, &e, 10); if (e == p) break; p = e; m |= 1ULL << v; cnt++; }
    if (bar[2] == 'F' && cnt == 15) Fm[nf++] = m;
    else if (bar[2] == 'S' && cnt == 5) Sm[ns++] = m;
    else { fprintf(stderr, "unexpected row %ld (%d classes, tag %c)\n", r, cnt, bar[2]); return 1; }
  }
  fclose(f);
  for (Hn = 1; Hn < 2 * nf + 2; Hn <<= 1);
  Hk = calloc(Hn, sizeof(uint64_t)); Hv = calloc(Hn, sizeof(long));
  for (long i = 0; i < nf; i++) hadd(Fm[i]);
  Fstart = calloc(NI + 2, sizeof(long)); Fidx = malloc(sizeof(long) * (nf + 1));
  for (long i = 0; i < nf; i++) Fstart[__builtin_ctzll(Fm[i]) + 1]++;
  for (int c = 0; c < NI; c++) Fstart[c + 1] += Fstart[c];
  long *pos = malloc(sizeof(long) * (NI + 1)); memcpy(pos, Fstart, sizeof(long) * (NI + 1));
  for (long i = 0; i < nf; i++) Fidx[pos[__builtin_ctzll(Fm[i])]++] = i;
  shorts(0, 0, 0);
  printf("%s: %d classes, %ld full and %ld short rows; exact covers: %lld%s", argv[1], NI, nf, ns, total, total >= maxsol ? " (stopped at cap)" : "");
  for (int s = 0; s < 16; s++) if (prof[s]) printf("  [f=%d,s=%d]: %lld", (NI - 5 * s) / 15, s, prof[s]);
  printf("\n  sets of pairwise disjoint short blocks by size:");
  for (int s = 0; s < 16; s++) if (cliques[s]) printf(" %d:%lld", s, cliques[s]);
  printf("\n");
  return 0;
}
