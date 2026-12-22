Element orders in transitive wreath products and McCulloch and Lee’s monolithic group question
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex
twice. The bibliography is included in note.tex.

Run python3 check.py with Python 3.9 or later, with assertions enabled.
The script counts the element orders in A5, checks every ordered pair,
and compares the inclusion-exclusion formula with a recurrence for the
least common multiple of the product orders for ranks 1 through 6.

Theorem 1 and Corollaries 2 through 4 have written proofs. The Lean theorem
on the order-60 family gives the monolithic groups for the two
proportions at k = 60, r = 1/2 and ranks at least four.
https://github.com/the-omega-institute/trureturing/blob/cc2b9d7054213d280c967d4c387cc952d62b2318/D5/S3/FiniteGroups/WreathProducts/McCullochLee.lean#L816

Run python3 bounds.py with Python 3.9 or later. For A5 and
the full symmetric group of degree 2 through 8, it checks the bounds
at 15 and 30 by averaging over cycle types with multiplicities.
