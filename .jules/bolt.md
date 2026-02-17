
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-23 - [Pre-computing Import Short Names]
**Learning:** Parsing imports repeatedly in a loop for each method is O(N*M) and involves redundant string splitting. Pre-computing short names reduced parsing time by ~63%.
**Action:** When extracting data from a list inside a loop, pre-process the list to minimize work inside the loop.
