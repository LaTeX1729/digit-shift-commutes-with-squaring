# When the Digit Shift Commutes with Squaring

**The Equation S(n²) = S(n)² in Base b**

Walter A. Kehowski, PhD, Retd, in collaboration with Claude Fable 5.2 (Anthropic)

Let S replace every base-b digit d of a number by (d+1) mod b. In base ten, 45² = 2025 and 56² = 3136: shifting the
digits of 45 and of its square gives 56 and its square. This note finds all n with S(n²) = S(n)² in which no digit
b−1 occurs. They are n_k = (b^k + 1 − R_k)/2, where R_k is the k-digit repunit, and S(n_k)² − n_k² = R_2k. There is
one such solution for each odd base b ≥ 7, there are two for each b ≡ 2 (mod 4) with b ≥ 6, and exactly b − 2 for each
b ≡ 0 (mod 4) with b ≥ 8. For arbitrary solutions the note proves that the digits are forced one at a time from the
last, so each base has at most two solutions of each length. It conjectures that no solution contains the digit b−1,
apart from n = 1 in base 2.

## Files

| File | Contents |
|---|---|
| `digit-shift.pdf` | The paper |
| `digit-shift.tex` | LaTeX source |
| `verify.py` | Checks the theorems numerically and runs the candidate search (standard library only) |
| `search.c` | Independent search over all n below a bound |
| `digit-shift-abstract.txt` | Plain-text abstract for the viXra submission form |
| `LICENSE`, `LICENSE-CODE` | CC BY 4.0 for the paper, MIT for the programs |

## Building

    latexmk -lualatex digit-shift.tex

The paper uses LuaLaTeX with New Computer Modern in Book weight (packages `fontsetup` and `newcomputermodern`).

The PDF currently in this repository is a proof copy. It was built on a machine without New Computer Modern, with
Latin Modern slightly emboldened as a stand-in, so its line and page breaks may differ from a local build.

    python3 verify.py              # all checks; candidate search for bases up to 200, up to 200 digits
    python3 verify.py 1000 500     # the search quoted in the paper (about 15 minutes)

    gcc -O3 -o search search.c
    ./search 2 100 1000000000000   # all n < 10^12 in bases 2..100 (about 2 minutes)

## AI disclaimer

AI (Claude, Anthropic) was used substantially in the mathematics, computations and writing. The paper has not been peer
reviewed. See its section "Contributions and use of AI".

## License

The paper is © 2026 Walter A. Kehowski and licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see `LICENSE`.

The programs `verify.py` and `search.c` are licensed under the MIT License; see `LICENSE-CODE`.
