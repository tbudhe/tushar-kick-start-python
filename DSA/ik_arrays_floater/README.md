# IK Arrays Floater — Fast Prep (Omkar's 8 decks)

**Workflow:** open `practice.py` → write one function → `python practice.py` → ✅ move on.
Stuck > 15 min → read the pattern below → still stuck → peek at `solutions.py`, close it, write it yourself.

## Time plan (~3.5 h). Do the ⭐ ones first; skip ⏭ if out of time.

| Block | Time | Problems |
|---|---|---|
| 1. Prefix sum | 40 min | ⭐560, ⭐974, ⭐525, 523, 325, ⏭1524 |
| 2. Fixed sliding window | 30 min | ⭐643, ⭐567, 1456, 1052, 239 |
| 3. Variable sliding window | 50 min | ⭐3, ⭐904, ⭐713, ⭐1658, 992, ⏭1438 |
| 4. Two pointers | 30 min | ⭐167, ⭐11, ⭐42, 1014 |
| 5. Decrease by 2 or 3 | 15 min | ⭐169, 229, 1150 |
| 6. Stocks | 30 min | ⭐121, ⭐122, 123, 714, 309, ⏭188 |
| 7. Numbers | 20 min | ⭐13, ⭐7, 12, 9, ⏭273, ⏭829, ⏭1359 |

Not in practice.py (easy, read once only): 1480 running sum, 303/304 range sum query, 346/1343/1176/1100 (fixed window), 480 sliding median (2 heaps — know the idea only).

## Reference slides (Omkar Deshpande, IK) — `slides/`
| # | Deck | Problems |
|---|---|---|
| 1 | [Prefix Sum](slides/01_Prefix_Sum.pdf) | 1480, 303, 304, 560, 974, 325, 1524, 525, 523 |
| 2 | [Sliding Windows I](slides/02_Sliding_Windows_I.pdf) | 346, 643, 1343, 1176, 1052, 1456, 1100, 239 |
| 3 | [Sliding Windows II](slides/03_Sliding_Windows_II.pdf) | 567, 480, 713, 1658 (+ others in deck) |
| 4 | [Sliding Windows III](slides/04_Sliding_Windows_III.pdf) | 904, 3, 1438, 992 (+ others in deck) |
| 5 | [Bidirectional Two Pointers](slides/05_Bidirectional_Two_Pointers.pdf) | 167, 11, 42, 1014 |
| 6 | [Decrease & Conquer by 2 or 3](slides/06_Decrease_and_Conquer_by_2_or_3.pdf) | 1150, 169, 229 |
| 7 | [Number Problems](slides/07_Number_Problems.pdf) | 1359, 829, 13, 12, 273, 9, 7 |
| 8 | [Buy & Sell Stock](slides/08_Buy_and_Sell_Stock.pdf) | 121, 123, 188, 122, 309, 714 |

**Omkar's core idea in every deck:** solve the subproblem *ending at index i*, then
global answer = best (or sum) of the local answers. Ask: "how do I get the answer at i
from the answer at i-1 in O(1)?" — that is decrease-and-conquer, and it turns O(n²) into O(n).

---

## 1. Prefix sum + hashmap
**Spot it:** "count / longest **subarray** with sum = k / divisible by k / equal 0s and 1s", **negatives allowed**.
**Key idea:** `sum(i..j) = prefix[j] - prefix[i-1]`. So for each j, look up "have I seen `prefix - k`?"

```python
seen = {0: 1}          # COUNT problems  -> map prefix -> how many times
first = {0: -1}        # LONGEST problems -> map prefix -> FIRST index (never overwrite)
prefix = 0
for i, x in enumerate(nums):
    prefix += x
    # count:   ans += seen.get(prefix - k, 0); seen[prefix] = seen.get(prefix, 0) + 1
    # longest: if prefix - k in first: ans = max(ans, i - first[prefix - k])
    #          if prefix not in first: first[prefix] = i
```
| LC | Trick |
|---|---|
| 560 | count, look up `prefix - k` |
| 974 | store `prefix % k`; equal remainders ⇒ divisible |
| 525 | 0 → -1, then longest subarray with sum 0 |
| 523 | `prefix % k`, first index, length ≥ 2 |
| 325 | longest with sum k → first-index map |
| 1524 | count odd/even prefixes; odd − even = odd |

⚠️ Forgetting `{0: 1}` / `{0: -1}` misses subarrays starting at index 0.

## 2. Fixed sliding window (size k)
**Spot it:** "every window / substring **of length k**".
```python
window = f(nums[:k]); best = window
for i in range(k, n):
    add nums[i]; remove nums[i - k]     # in, out
    best = max(best, window)
```
| LC | Trick |
|---|---|
| 643 / 1456 | running sum / running vowel count |
| 567 | window Counter == Counter(s1) (window size = len(s1)) |
| 1052 | base = sum when not grumpy; slide window over the "extra" grumpy customers |
| 239 | **monotonic deque** of indices, values decreasing; front = max; pop front if out of window |

## 3. Variable sliding window (expand right, shrink left)
**Spot it:** "longest / shortest / count subarrays where a condition holds", **all positive** values or a count of distinct items.
```python
left = 0
for i in range(n):
    add nums[i]
    while window is INVALID:
        remove nums[left]; left += 1
    best = max(best, i - left + 1)        # longest
    # count:  ans += i - left + 1         # all valid subarrays ENDING at i
```
| LC | Trick |
|---|---|
| 3 | store last index of each char; jump `left` past the repeat |
| 904 | longest window with ≤ 2 distinct values |
| 713 | product < k; count += i-left+1; `if k <= 1: return 0` |
| 1658 | flip it: **longest** middle window with sum = total − x; answer n − len |
| 992 | exactly(k) = atMost(k) − atMost(k−1) ← say this out loud, it's the famous trick |
| 1438 | 2 monotonic deques (max and min); shrink while max − min > limit |

⚠️ Negatives in the array break sliding window → use prefix sum instead (560 vs 713).

## 4. Two pointers from both ends (bidirectional decrease-and-conquer)
**Spot it:** sorted array, pair sums, "container", "water". Each step throws away one end **forever**.
```python
l, r = 0, n - 1
while l < r:
    if condition: ...
    move the side that can't do better (smaller sum / shorter wall)
```
| LC | Trick |
|---|---|
| 167 | sum < target → l++, else r-- ; return 1-indexed |
| 11 | area = width × shorter; move the **shorter** wall |
| 42 | process the smaller side: water += side_max − h |
| 1014 | not two-pointer really: split into (v[i]+i) + (v[j]−j); keep the best left part |

## 5. Decrease by 2 or 3 (majority)
- **169 Boyer–Moore:** count 0 → new candidate; same +1, different −1. Removing 2 different items keeps the majority.
- **229 (> n/3):** at most 2 candidates; cancel triples; **verify counts at the end**.
- **1150 sorted:** `bisect_right − bisect_left > n // 2` → O(log n).

## 6. Stocks — one state machine
Track `hold` (best cash while holding a share) and `cash` (best cash with no share).
```python
hold, cash = -inf, 0
for p in prices:
    hold = max(hold, cash - p)          # buy
    cash = max(cash, hold + p - fee)    # sell
```
| LC | Change |
|---|---|
| 121 | 1 trade: track min price so far |
| 122 | unlimited: sum every positive day-to-day move |
| 123 | 2 trades: b1, s1, b2, s2 in that order |
| 188 | arrays `buy[j]`, `sell[j]` for j = 1..k |
| 714 | subtract fee on sell |
| 309 | 3 states: hold / sold (cooldown) / rest |

## 7. Number problems
| LC | Trick |
|---|---|
| 13 | if value < next value → subtract, else add |
| 12 | greedy over 13 pairs incl. CM, CD, XC, XL, IX, IV |
| 7 | `rev = rev*10 + x%10`; check 32-bit range at the end |
| 9 | negative or ends in 0 → False; reverse **half** the digits |
| 273 | split into 3-digit groups + Billion/Million/Thousand; handle 0 and "teens" |
| 829 | n = k·a + k(k−1)/2 → try every k while k(k+1)/2 ≤ n |
| 1359 | ans(i) = ans(i−1) · i · (2i−1) mod 1e9+7 |

---

## Pattern decision in 10 seconds
1. Subarray + sum, negatives possible → **prefix sum + hashmap**
2. Subarray/substring, fixed length k → **fixed window**
3. Longest/shortest/count + positives or distinct count → **variable window**
4. Window max/min → **monotonic deque**
5. Sorted + pairs, or walls/water → **two pointers from both ends**
6. Element > n/2 or > n/3 → **Boyer–Moore**
7. Buy/sell → **hold/cash state machine**
