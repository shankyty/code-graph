## 2024-05-23 - [Python String Splitting in Loops]
**Learning:** In Python, repeated `string.split()` calls inside a hot loop (like checking imports for every method) can be surprisingly expensive, even for relatively small strings.
**Action:** Pre-calculate derived values (like short names from full import paths) outside the loop when iterating over a collection multiple times. In this case, `O(N*M)` split operations became `O(N)`.
