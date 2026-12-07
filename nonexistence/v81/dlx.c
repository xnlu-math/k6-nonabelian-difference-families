/* Exact cover (Knuth's Algorithm X with dancing links), randomized MRV, restarts.
   usage: dlx rows_file seed node_limit_per_restart time_limit_s out_file
   rows_file: "NI NR" then NR lines "i1 i2 ... | payload" (payload ignored here).
   Prints the chosen row numbers (0-based) to out_file on success. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef struct { int L, R, U, D, C, row; } Node;
static Node *nd; static int *S, NI, NR, nn;
static unsigned long long rs;
static unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
static int *sol, depth, maxdepth, bestcov; static long long nodes, limit;
static void cover(int c) {
  nd[nd[c].R].L = nd[c].L; nd[nd[c].L].R = nd[c].R;
  for (int i = nd[c].D; i != c; i = nd[i].D)
    for (int j = nd[i].R; j != i; j = nd[j].R) { nd[nd[j].D].U = nd[j].U; nd[nd[j].U].D = nd[j].D; S[nd[j].C]--; }
}
static void uncover(int c) {
  for (int i = nd[c].U; i != c; i = nd[i].U)
    for (int j = nd[i].L; j != i; j = nd[j].L) { S[nd[j].C]++; nd[nd[j].D].U = j; nd[nd[j].U].D = j; }
  nd[nd[c].R].L = c; nd[nd[c].L].R = c;
}
static int search(void) {
  if (nd[0].R == 0) return 1;
  if (depth > maxdepth) maxdepth = depth;
  if (++nodes > limit) return -1;
  int best = -1, bs = 1 << 30, ties = 0, remain = 0;
  for (int c = nd[0].R; c != 0; c = nd[c].R) remain++;
  if (NI - remain > bestcov) bestcov = NI - remain;
  for (int c = nd[0].R; c != 0; c = nd[c].R) {
    if (S[c] < bs) { bs = S[c]; best = c; ties = 1; }
    else if (S[c] == bs && rnd() % (++ties) == 0) best = c;
  }
  if (bs == 0) return 0;
  cover(best);
  /* collect rows of this column, shuffle */
  int cnt = 0, *rows = malloc(sizeof(int) * bs);
  for (int r = nd[best].D; r != best; r = nd[r].D) rows[cnt++] = r;
  for (int k = cnt - 1; k > 0; k--) { int j = rnd() % (k + 1); int t = rows[k]; rows[k] = rows[j]; rows[j] = t; }
  int res = 0;
  for (int k = 0; k < cnt && res == 0; k++) {
    int r = rows[k];
    sol[depth++] = nd[r].row;
    for (int j = nd[r].R; j != r; j = nd[j].R) cover(nd[j].C);
    res = search();
    for (int j = nd[r].L; j != r; j = nd[j].L) uncover(nd[j].C);
    if (res != 1) depth--;
  }
  free(rows);
  uncover(best);
  return res;
}
int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage\n"); return 1; }
  FILE *f = fopen(argv[1], "r");
  rs = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[2]) * 0x2545F4914F6CDD1DULL;
  for (int k = 0; k < 10; k++) rnd();
  limit = atoll(argv[3]); double tl = atof(argv[4]);
  if (fscanf(f, "%d %d", &NI, &NR) != 2) return 1;
  int cap = 1 + NI + NR * 16 + 16;
  nd = calloc(cap, sizeof(Node)); S = calloc(NI + 1, sizeof(int)); sol = malloc(sizeof(int) * (NI + 1));
  for (int c = 0; c <= NI; c++) { nd[c].L = c ? c - 1 : NI; nd[c].R = c < NI ? c + 1 : 0; nd[c].U = nd[c].D = c; nd[c].C = c; }
  nn = NI + 1;
  char line[100000];
  if (!fgets(line, sizeof line, f)) return 1;
  for (int r = 0; r < NR; r++) {
    if (!fgets(line, sizeof line, f)) { fprintf(stderr, "short file\n"); return 1; }
    char *bar = strchr(line, '|'); if (bar) *bar = 0;
    int first = -1; char *p = line, *e;
    for (;;) {
      long v = strtol(p, &e, 10); if (e == p) break; p = e;
      int c = (int)v + 1, x = nn++;
      nd[x].C = c; nd[x].row = r; nd[x].D = c; nd[x].U = nd[c].U; nd[nd[c].U].D = x; nd[c].U = x; S[c]++;
      if (first < 0) { first = x; nd[x].L = nd[x].R = x; }
      else { nd[x].R = first; nd[x].L = nd[first].L; nd[nd[first].L].R = x; nd[first].L = x; }
    }
  }
  clock_t t0 = clock(); int restarts = 0;
  for (;;) {
    nodes = 0; depth = 0;
    int res = search();
    restarts++;
    if (res == 1) {
      FILE *o = fopen(argv[5], "w");
      for (int k = 0; k < depth; k++) fprintf(o, "%d\n", sol[k]);
      fclose(o);
      printf("SOLVED after %d restarts, %.1f s, %d rows\n", restarts, (double)(clock() - t0) / CLOCKS_PER_SEC, depth);
      return 0;
    }
    if (res == 0) { printf("EXHAUSTED: no exact cover (restart %d)\n", restarts); return 2; }
    if ((double)(clock() - t0) / CLOCKS_PER_SEC > tl) { printf("TIMEOUT after %d restarts, max depth %d, best columns %d/%d\n", restarts, maxdepth, bestcov, NI); return 3; }
  }
}
