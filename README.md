# Sharp stability for the upper quantum Turán problem

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0 · 27 December 2026

[Paper](paper.pdf) · [XeLaTeX source](paper.tex) · [Supplementary checks](check.py) · [Recorded output](check-output.txt)

## Problem and results

A quantum $k$-clique of a complex operator system in $M_n$ is a $k$-dimensional subspace on which the compression spans every matrix. Put $q=n-k$, with $1\le q\le n-2$. [Weaver](https://arxiv.org/abs/1802.07394) constructed systems without such cliques by requiring the compression to a fixed $(q+2)$-plane to have dimension at most three. [Sahmoud](https://arxiv.org/abs/2612.30075v1) proved the maximum dimension $n^2-q^2-4q-1$ and asked about the extremizers, stability, other fields and rank restrictions.

* **Extremizers and stability.** Theorem 1.1 proves the conjectured extremal classification for $q\ge2$. At deficit at most $2q-2$ every system is contained in a Weaver extremizer except when the Hermitian orthogonal complement is unitarily equivalent to the imaginary skew-symmetric matrices of order four ($q=1$, deficit zero) or six ($q=2$, deficit two), with possible zero padding. These are the only exceptions. For $q\ge2$ and $n\ge q+3$ the conclusion fails at deficit $2q-1$, using [Sadhu's example, Proposition 3.3](https://github.com/Alphoenixx/preprints/blob/6086888b0775eac0edbdbec0e8602ade0b366464/preprints/Quantum-Ramsey-Numbers-and-the-Quantum-Turan-Problem-December-24-2026/paper.pdf).
* **Minimum rank.** If every $q$-plane is annihilated by a nonzero member of a real space of Hermitian matrices of minimum rank $r\ge3$, Theorem 1.2 improves the dimension lower bound $q^2+2qr+1$ by $2q-2$ whenever $q\ge2$. The proof uses a Grassmannian obstruction computed from a Gaussian commutator in Proposition 5.1. The exact optimum in this higher-rank problem is left open.
* **Other fields.** Section 6 proves the Hermitian and symmetric annihilation bounds over infinite and sufficiently large finite fields with nontrivial involution or, in the symmetric case, characteristic different from two and determines the symmetric real extremal dimension. For arbitrary rectangular matrix spaces over any field, the annihilation condition implies dimension at least $qr+1$.

## Reproduction

For the optional finite checks, use Python 3.10 or later with the standard library and assertions enabled.

~~~sh
python -B check.py
~~~

Compare the result with [check-output.txt](check-output.txt), allowing for platform line endings. The checks cover the two exceptional spaces, the mixed-block count up to $q=10$ and an independent extraction of two Schur coefficients for $2\le t\le6$. The general proofs use no finite computation. This release contains no formalization of the theorems.

For the PDF, install Times New Roman and TeX Gyre Termes Math and run XeLaTeX twice.

~~~sh
xelatex -no-shell-escape -halt-on-error paper.tex
xelatex -no-shell-escape -halt-on-error paper.tex
~~~

## Citation

Zirun Nie, *Sharp stability for the upper quantum Turán problem*, preprint, version 1.0, 27 December 2026.

The acknowledgment describes the research decisions and the contributions of Astra, an AI assistant from OpenAI.

## Problem and version links

[Sahmoud, Section 5, Questions 1 and 3](https://arxiv.org/pdf/2612.30075#page=10) · [Paper page](https://ghoulrabbit.github.io/upper-quantum-turan-stability/) · [Version 1.0](https://github.com/GhoulRabbit/upper-quantum-turan-stability/tree/v1.0) · [Citation](CITATION.cff)

Which operator systems with no quantum (n−q)-clique attain or nearly attain the upper quantum Turán number? For dimension deficit at most 2q−2 the system lies in a Weaver extremizer, except for the orthogonal complements of padded imaginary skew matrices of orders four and six. The threshold is sharp for q ≥ 2 and n ≥ q+3. We also improve the Hermitian annihilation bound by 2q−2 for q ≥ 2 and minimum rank at least three, and prove the nonsymmetric bound over all fields.

没有量子 (n−q) 团的算子系统，维数离最大值至多 2q−2 时，除两族例外都包含在 Weaver 极值系统中。q≥2 时极值猜想成立，q=1 时反例已分类。稳定性阈值在 q≥2、n≥q+3 时最优。
