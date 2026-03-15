
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-15 - O(N) to O(1) in Bazel file string parsing
**Learning:** The `BazelResolver` implements balanced bracket parsing using character-by-character iteration in Python. This causes extreme overhead for very large files (e.g. `BUILD` files) because each character check runs in Python interpreter rather than C. Replacing character iteration with bounded `str.find()` operations delegating search to C makes the parsing algorithm orders of magnitude faster.
**Action:** Always prefer built-in string functions like `str.find()` or `str.count()` over manual character-by-character loops when parsing strings in Python.
