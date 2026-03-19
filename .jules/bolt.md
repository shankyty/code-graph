## 2024-05-24 - Fast Bracket Matching with str.find()
**Learning:** Python's character-by-character iteration over large strings (like parsing a BUILD file for balanced brackets) is significantly slower than O(N) approaches that leverage built-in C-optimized functions.
**Action:** Use built-in string methods like `str.find()` with index state variables (e.g. `next_open`, `next_close`) to skip ahead to relevant characters when implementing balanced string or bracket parsing, reducing Python-level iteration overhead.
