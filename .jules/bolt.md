
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-03-25 - Fast String Parsing for Bazel dependencies
**Learning:** In Python, iterating character-by-character to parse nested/balanced structures (like `[` and `]`) can be significantly slower than using built-in methods like `str.find()`, especially on large strings like mono-repo `BUILD` files. This causes an unintended O(N) penalty with a high constant factor.
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance.
