
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Faster balanced string extraction
**Learning:** Character-by-character iteration in Python for large text files (like `BUILD` files) is a severe bottleneck compared to built-in string methods like `str.find()`.
**Action:** Use `str.find()` with `current_idx` offset tracking to leap between relevant characters when extracting balanced brackets or nested structures.
