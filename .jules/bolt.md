
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-16 - [Optimize Balanced Bracket Parsing in BazelResolver]
**Learning:** In pure Python, iterating character-by-character over a large string to find balanced brackets (e.g., `deps = [...]`) is slow due to the overhead of interpreter loops. Using `str.find` to leap directly to the next relevant characters ('[' or ']') pushes the scanning loop into C code, reducing the constant factor significantly while maintaining O(N) complexity.
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance.
