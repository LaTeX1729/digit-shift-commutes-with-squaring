/* Exhaustive search for solutions of S(n^2) = S(n)^2 in base b, where S replaces
 * every base-b digit d by (d+1) mod b.
 *
 * Usage: ./search BMIN BMAX NMAX      searches 1 <= n < NMAX in each base BMIN..BMAX
 *
 * Method.  Fix t with M = b^t about 10^6.  If n has more than t digits, the last t
 * digits of S(n) and of S(n^2) depend only on r = n mod M, so the last t digits of
 * S(n)^2 and S(n^2) can be compared knowing r alone.  Only residues r passing that
 * test ("good" residues) can be the tail of a solution; for each of them every
 * n = r + q*M < NMAX is then tested in full.  Numbers n < M are tested directly.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;

/* full digit shift; sets *wrap if a digit b-1 occurs */
static u128 S(u128 x, u64 b, int *wrap) {
    u128 v = 0, p = 1;
    while (x) {
        u64 d = (u64)(x % b); x /= b;
        if (d == b - 1) *wrap = 1; else v += (u128)(d + 1) * p;
        p *= b;
    }
    return v;
}
/* digit shift applied to exactly t digits (leading zeros become ones) */
static u64 St(u64 x, u64 b, int t) {
    u64 v = 0, p = 1;
    for (int i = 0; i < t; i++) { u64 d = x % b; x /= b; v += ((d + 1) % b) * p; p *= b; }
    return v;
}
static void test(u64 n, u64 b, u64 *count) {
    int w = 0;
    u128 s = S(n, b, &w);
    if (S((u128)n * n, b, &w) == s * s) {
        (*count)++;
        printf("  b=%llu n=%llu %s\n", (unsigned long long)b, (unsigned long long)n,
               w ? "WRAPPING" : "non-wrapping");
    }
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s BMIN BMAX NMAX\n", argv[0]); return 1; }
    u64 bmin = strtoull(argv[1], 0, 10), bmax = strtoull(argv[2], 0, 10);
    u64 N = strtoull(argv[3], 0, 10);
    for (u64 b = bmin; b <= bmax; b++) {
        int t = 1; u64 M = b;
        while (M * b <= 1000000ULL) { M *= b; t++; }
        u64 count = 0, good = 0, tested = 0;
        for (u64 n = 1; n < M && n < N; n++) test(n, b, &count);
        for (u64 r = 0; r < M; r++) {
            u64 s = St(r, b, t);
            if ((u64)(((u128)s * s) % M) != St((u64)(((u128)r * r) % M), b, t)) continue;
            good++;
            for (u64 n = r + M; n < N; n += M) { test(n, b, &count); tested++; }
        }
        printf("b=%llu: t=%d, %llu good residues, %llu candidates, %llu solutions below %llu\n",
               (unsigned long long)b, t, (unsigned long long)good, (unsigned long long)tested,
               (unsigned long long)count, (unsigned long long)N);
        fflush(stdout);
    }
    return 0;
}
