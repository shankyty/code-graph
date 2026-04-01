
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-21 - Optimize Bazel dependency parsing with str.find()
**Learning:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. It causes significant performance overhead in O(N) operations due to interpreter overhead on every character.
**Action:** Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance.
