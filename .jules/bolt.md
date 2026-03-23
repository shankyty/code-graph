
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2026-03-23 - Optimizing string iteration with str.find() in Python
**Learning:** Manual character-by-character iteration (`for char in content:` or `while i < len: content[i]`) in Python is inherently slow due to interpreter overhead. Using native string methods like `str.find()` to leap forward between relevant delimiters (e.g., brackets) offloads the search to C, dramatically outperforming naive iteration for parsing nested structures in large files (like Bazel BUILD files), achieving >1000x speedup in local benchmarks.
**Action:** Replace manual string scanning for balanced blocks or specific characters with cached `str.find()` pointer logic, maintaining variables for the next opening and closing brackets, only updating them when they are consumed.
