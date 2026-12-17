# NUMPY_STATUS.md — NumPy daily drills (SINGLE SOURCE OF TRUTH for NumPy)

Last Updated: 2026-12-17 (Drill 16 min-max done - concept ladder COMPLETE)
Linked from: STATUS.md -> "NUMPY DAILY" line (this file lives at repo root)

## WHY
Interview gap with evidence: ServiceNow DSA round (2026-11-05) gave a NumPy problem;
I switched to TypeScript because I wasn't comfortable. Goal: NumPy muscle memory for interviews.

## FORMAT (every day, 10 min)
- One drill = one file: `numpy_drills/drillNN.py`
- Goal printout shown FIRST, then I TYPE the code myself (no paste)
- Run: `python numpy_drills/drillNN.py`
- One new idea per drill. Started from zero on 2026-11-13.

## CURRENT POSITION
Next drill: **Drill 17 — timed mixed problems (HackerRank NumPy track first)**. Concept ladder 1-16 COMPLETE 2026-12-17.

## LADDER (two goals: HackerRank NumPy track + AI-style NumPy)
| # | Topic | Status |
|---|---|---|
| 1 | np.array, .shape, arr * 2, arr[0], arr[1, 2] | DONE 2026-11-13 |
| 2 | axis: .mean(axis=0) vs .mean(axis=1) | DONE 2026-11-16 |
| 3 | HackerRank input: read stdin -> np.array (`input().split()`, `map(int, ...)`) | DONE 2026-11-17 |
| 4 | reshape, transpose, flatten | DONE 2026-11-18 |
| 5 | zeros / ones / eye / identity, dtype | DONE 2026-11-20 |
| 6 | concatenate (axis), stacking | DONE 2026-11-23 |
| 7 | element-wise math, floor / ceil / rint, sum / prod / min / max | DONE 2026-11-24 |
| 8 | mean / var / std | DONE 2026-11-25 |
| 9 | broadcasting (array + row, array * column) | DONE 2026-11-30 |
| 10 | boolean masks (arr[arr > 3]) | DONE 2026-12-01 |
| 11 | dot / cross / inner / outer | DONE 2026-12-02 |
| 12 | dot product -> cosine similarity | DONE 2026-12-07 |
| 13 | argsort -> top-k indices | DONE 2026-12-09 |
| 14 | softmax (exp -> divide by sum -> argmax) | DONE 2026-12-11 |
| 15 | L2 normalize -> unit vector, cosine = plain dot | DONE 2026-12-14 |
| 16 | min-max normalize (scale to 0..1) | DONE 2026-12-17 |
| 17+ | timed mixed problems: HackerRank NumPy track, then AI-style problems | |

## DRILL LOG (max 3 lines each)
### Drill 1 — 2026-11-13 — arrays and shape
- `arr = np.array(data)` — must ASSIGN it; `np.array(data)` alone builds it and throws it away (like `.map()` without assigning in JS).
- `arr.shape` = (rows, columns); a plain Python list has no `.shape`.
- `arr * 2` = math on every element, no loop. `arr[1, 2]` = row 1, col 2 (JS: `data[1][2]`).

### Drill 2 — 2026-11-16 — axis
- `arr.mean(axis=0)` = one answer per COLUMN (the totals row at the bottom of a spreadsheet) -> [2. 3. 4. 5.].
- `arr.mean(axis=1)` = one answer per ROW (the totals column on the right) -> [2.5 3.5 4.5].
- axis = the direction that gets squashed. Both predictions matched on first run.

### Drill 4 — 2026-11-18 — reshape, transpose, flatten
- `arr.reshape(2, 3)` = same 6 numbers, new grid; rows x cols MUST equal size -> `reshape(4, 2)` on 6 items = ValueError.
- `reshape(-1, 2)` = "you work out the rows" -> (3, 2). `.T` swaps rows/cols (2,3)->(3,2), like Excel paste-transpose.
- `.flatten()` = back to 1-D. All printouts matched on first run.

### Drill 5 — 2026-11-20 — zeros, ones, eye, dtype, diag
- `np.zeros((2, 3))` = float (`0.`); `np.ones((2, 3), dtype=int)`; shape is ONE tuple - `np.zeros(2, 3)` = TypeError (2nd arg is dtype).
- `np.eye(3, k=1)` shifts the diagonal. `np.diag(a)` reads (2-D) / builds (1-D); anti-diagonal = `np.diag(np.fliplr(a))`; `np.trace(a)` = sum.
- My bug: `print(np.diag(ones), k=1)` - kwarg went to print. Put it before the inner `)`.

### Drill 6 — 2026-11-23 — concatenate
- `np.concatenate((a, b), axis=0)` = stack on TOP -> more rows (2,2)+(2,2) -> (4,2); like `[...a, ...b]`.
- `axis=1` = side by side -> longer rows -> (2,4). Arrays go in ONE tuple `(a, b)`; plain lists are converted for you.
- My slip: named the axis=0 result `np_cols` - axis=0 adds ROWS. Both arrays right on first run.

### Drill 7 — 2026-11-24 — rounding + sum / prod / min / max
- `np.floor` always down, `np.ceil` always up (-1.5 -> -2 / -1); whole array at once, like `arr.map(Math.floor)`.
- `np.rint`: exact .5 goes to the EVEN neighbour (2.5 -> 2., -1.5 -> -2.) = banker's rounding; JS Math.round(2.5) = 3. Want 3? `np.floor(x + 0.5)`.
- `np.sum(b, axis=0)` -> [4 6], `np.prod(b, axis=1)` -> [2 12], no axis = whole array. All 6 lines matched first run.

### Drill 8 — 2026-11-25 — mean / var / std (HackerRank "Mean, Var, and Std")
- var = average of (value - mean)^2, divided by the COUNT (my slip: divided by the mean, 3 -> 0.66; and `//` is floor division, use `/`). std = sqrt(var), back in original units.
- No axis = all numbers flattened: [1,2,3,4] -> mean 2.5, var 1.25, std 1.118. Built it by hand: `np.sqrt(np.mean((arr - np.mean(arr)) ** 2))` = same number.
- ddof: divide by n - ddof. ddof=1 = sample (5/3 -> 1.291). TRAP: np.std defaults ddof=0, pandas .std() defaults ddof=1. All 5 lines matched.

### Drill 9 — 2026-11-30 — broadcasting
- Different shapes, no loop: the smaller array is stretched to fit. `arr (2,3) + row (3,)` adds row to EVERY row -> [[11 22 33] [14 25 36]].
- `arr (2,3) * col (2,1)` stretches the column ACROSS -> row 0 x1, row 1 x10. JS: `rows.map(r => r.map((v, i) => v + row[i]))` in one symbol.
- File typed by him; printout not pasted in chat. Rule to quiz: shapes compared from the RIGHT; each dim must match or be 1.

### Drill 10 — 2026-12-01 — boolean masks
- `mask = arr > 3` -> [F F T T F T]; `arr[mask]` READS -> new array [4 7 5] (JS `arr.filter(v => v > 3)`). `mask.sum()` = count (True=1).
- `arr[arr > 3] = 3` on the LEFT side WRITES into arr = cap at 3 -> [1 3 3 3 2 3] (JS for-loop with `if (arr[i] > 3) arr[i] = 3`). Needed a position-by-position table to land.
- Combine with `&` and wrap EACH condition in () - `(arr > 1) & (arr < 3)` -> [2]; without () -> ValueError (& binds before >). All lines matched first run.

## KEY RULES TO REMEMBER
- Always `import numpy as np`.
- First move on any NumPy interview problem: check `.shape`.
- `axis` = the direction that gets COLLAPSED (axis=0 squashes rows -> one value per column).

### Drill 11 — 2026-12-02 — dot / inner / outer / cross
- `np.dot(a, b)` = multiply pairs then add -> ONE number (32); JS `a.reduce((s,x,i)=>s+x*b[i],0)`. `np.inner` = same for 1-D. On matrices `np.dot(A,B)` = matrix multiply (= A @ B) -> [[19 22] [43 50]].
- `np.outer(a, b)` = multiplication table, a down the side, b across the top -> 3x3 grid; JS `a.map(x => b.map(y => x*y))`. Didn't land until shown as a labelled table.
- `np.cross` = 3-D vector at right angles (CAD surface normals) -> [-3 6 -3]; HackerRank only, don't memorise the formula.

### Drill 12 — 2026-12-07 — cosine similarity
- Cosine = do two arrows point the same way? Basket analogy: [1,2,3] vs [2,4,6] = same taste, bigger basket -> 1.0; opposite -> -1.0; [3,2,1] -> 0.714.
- `cos = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))`; norm = length of the arrow = sqrt(1+4+9) = 3.742. Dividing removes length, keeps direction (= meaning in embeddings).
- My slips: `query = [...], doc_a = [...]` on one line = SyntaxError (one `=` per line); loop variable `doc` comes from `for doc in docs`.

### Drill 13 — 2026-12-09 — argsort -> top-k
File: numpy_drills/drill13.py. Output matched: argsort [0 2 3 1] / descending [1 3 2 0] / top 2 indices [1 3] / top 2 scores [0.9 0.7].
Slip: first prediction gave the sorted SCORES (np.sort) instead of POSITIONS -> position table fixed it. Shortcut: np.argsort(-scores)[:k].

### Drill 14 — 2026-12-11 — softmax
File: numpy_drills/drill14.py. logits [2.0 1.0 0.1] -> exp [7.389 2.718 1.105] -> divide by sum -> probs [0.659 0.242 0.099], sum 1.0, winner 0. (Logged 12-14; output confirmation not pasted.)

### Drill 15 — 2026-12-14 — L2 normalize
File: numpy_drills/drill15.py. All 4 lines matched: norm 5.0 / unit [0.6 0.8] / unit norm 1.0 / cos via dot 1.0.
- norm = length of the arrow (3 east, 4 north -> straight line 5). unit = v / norm -> same direction, length 1.
- Payoff: normalize once at write time -> cosine is a plain dot (vector DBs store unit vectors). Like converting prices to USD once.
- His Qs: 'what is norm?' (Pythagoras); round(x, 3) = 3 decimal places (like toFixed(3)), not array length.

### Drill 16 — 2026-12-17 — min-max normalize
File: numpy_drills/drill16.py. Loop + NumPy both matched: [0. 0.25 0.5 1.], check 0.0 1.0.
- Formula: (x - min) / (max - min). Top shifts smallest to 0; bottom (the range) squeezes biggest to 1. Why: blend BM25 (12.4) with cosine (0.83) in hybrid search.
- My bug: `min = a[0]` / `max = a[-1]` shadowed the built-ins -> `max(...)` = 'int' object is not callable. Never name variables min/max/sum/list. Also a[0]/a[-1] only works if sorted.
- drill16b.py hybrid blend DONE: blended [0.922 0.5 0.253] -> winner 0. Slip: `min(blended)` = lowest SCORE; winner = `np.argmax` = POSITION of highest.
