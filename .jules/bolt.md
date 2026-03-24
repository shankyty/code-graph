## 2024-05-24 - File Reading I/O Overhead
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Optimize bracket extraction using str.find
**Learning:** Character-by-character parsing loops in Python (like `while char == '['`) can be incredibly slow for large strings. Replacing these loops with built-in string methods like `str.find()` directly accesses optimized C routines, yielding massive performance gains (e.g., ~800x speedup in isolated benchmarks).
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth, to significantly improve parsing performance.
