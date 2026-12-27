# Set Cover Blitz: Minimum Subsets in Least CPU

![make.fun badge](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)
![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/rizalarkana77/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/rizalarkana77/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/reward.svg)

Entry for the make.fun bounty
[Set Cover Blitz: Minimum Subsets in Least CPU](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499).

`main.py` (Python 3, standard library only) reads a batch of exact
set cover instances from stdin and writes the minimum number of
subsets covering all elements, or `-1` when impossible, one integer
per line.

Method: bitmask branch and bound. Empty, duplicate and dominated
sets are dropped first; a greedy cover gives the initial upper bound;
the search branches on the uncovered element covered by the fewest
sets and prunes with a `ceil(uncovered / largest set)` lower bound
plus a memo of visited remainders. Exact optima only.

Verified locally against the public sample (`2`, `-1`), against
brute force on 30 random small instances, and on a random
U=40, M=64 instance.

## Run

```sh
python3 main.py < sample.txt
```

## License

MIT — see [LICENSE](LICENSE).
