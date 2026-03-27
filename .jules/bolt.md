
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-28 - Fast string extraction in Python
**Learning:** Extracting balanced brackets from large strings by iterating character-by-character in Python is extremely slow.
**Action:** Utilize built-in methods like `str.find()` to jump directly to relevant characters, maintaining pointers to track depth, maintaining O(N) complexity while avoiding Python loop overhead.
