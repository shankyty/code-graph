
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-28 - Fast balanced bracket parsing using `str.find()`
**Learning:** Character-by-character string iteration in Python (e.g. `while i < len(s): char = s[i]`) is extremely slow for parsing large text blocks like Bazel `BUILD` files. Replacing iteration with `str.find()` calls pushes the iteration down to C level, resulting in 4x+ speedups for balanced bracket extraction, while retaining O(N) complexity by intelligently tracking `next_open` and `next_close` indices.
**Action:** When parsing large text to extract balanced structures or match specific characters, avoid character-by-character iteration. Prefer `str.find()`, `str.split()`, or compiled regular expressions, and maintain position indices manually if structural depth tracking is required.
