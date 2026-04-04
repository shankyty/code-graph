
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-02-12 - Optimize Balanced Bracket Parsing in Bazel Resolver
**Learning:** In the Bazel build file parser, extracting balanced blocks (`[...]`) using character-by-character iteration (`for char in content`) runs slowly on very large strings due to Python interpreter overhead. Using `str.find('[')` and `str.find(']')` to jump directly to relevant characters provides a significant (~1000x for large blocks) performance improvement while maintaining O(N) complexity.
**Action:** When extracting nested structures or balanced brackets from large strings, avoid character-by-character iteration in Python. Utilize built-in methods like `str.find()` to leap directly to relevant characters, maintaining pointers for tracking depth.
