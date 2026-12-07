# Residue pruning for the growth-eight searches, periods 50, 52, 54, 56 and 58

The archived engine is
`archive/langtons-ant-highway/code/java/PositiveGrowthResidueSearch.java`.
The rule is implemented by `residueChargeValid` and `axisResidueValid` and
is used at a complete DFS leaf before the exact chronological acceptance
routine `p3Valid`. It is not used to reject a partial word.

Let d=(a,b) be the nonzero endpoint of a heading-resetting word, let
p[i] be its phase cells before each move, and let G=#R−#L. Partition the
phases by equality of p[i] modulo the subgroup Z d of the integer
lattice. Let O be the set of classes with odd numbers of phases. For each
such class choose any phase cell p=(x,y) and give the class the sign
s=(-1)^(x+y).

The engine rejects the leaf if any of the following tests fails:

1. |O|=G.
2. For each coordinate j with d[j] nonzero, and *every* residue r
   modulo |d[j]|, the sum of s over O with p[j]≡r (mod |d[j]|)
   is 2 modulo 4. Empty residue buckets are included.
3. For a zero drift coordinate d[j], the analogous sum is 0 modulo 4
   on each *exact* coordinate fiber p[j]=k. This is a congruence,
   not a demand that the integer sum itself vanish.

## Why this cannot remove a realizable word

In the chronological lift for a realizable periodic word from a finite
seed, each translation class alternates beginning with R. Even classes
therefore contribute zero to #R−#L, and odd classes contribute one. The
same odd classes are exactly the growing wake classes. This proves test 1
and identifies the signs with those in the manuscript proposition
**Signed wake residues and density**. The sign is representative-independent:
a heading-resetting word has even length, so the parity change of
unit-step motion gives a+b≡0 (mod 2). Coordinate residues are similarly
unchanged by translating by d; a zero-drift coordinate is unchanged exactly.

For a nonzero drift coordinate, take in the manuscript column or row
charge identity the indicator of one residue. The weight is d-periodic,
so translating a finite seed does not change its weighted sum. The
correction changes by 2 modulo 4, by the charge telescoping formula:
summing one full set of coordinate residues counts that one indicator
twice, and signs of drift and arrival do not alter 2 modulo 4. Thus the
total wake contribution from that residue is −2≡2 (mod 4). When that
coordinate is zero, take the indicator of an exact coordinate instead.
The correction has zero change, and the same argument gives the zero
congruence. This proves tests 2–3. These implications apply to every
realizable word in the search domain, irrespective of search coverage,
and do not assert that passing the filter implies realizability.

For the implementation, if a is nonzero the engine takes u=x mod |a|
in [0,|a|) and k=(x−u)/a, then uses p−k d as class key. If a=0 it
uses y and b instead. Two keys agree exactly when the cells differ by an
integer multiple of d. The grouping by packed integer coordinate pair
therefore uses exact equality. The buffer for zero-coordinate fibers
covers all coordinates attainable by an N-step unit walk. The archived
50–58 results all have empty `deficit_depths` and zero deficit counters;
the optional chronological-deficit rule was not used in these runs.
The depth-52 rule retained for some period-60 ranks is documented
separately in the manuscript.

Run `python3 replay/audit_p50_p58_records.py` from the extracted ZIP root to
verify the original shard hashes, settings, exact rank coverage and counts.
This is an audit of archived records, not a rerun of their search trees.
