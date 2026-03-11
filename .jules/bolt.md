
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Avoid redundant string splits in tight loops
**Learning:** Pre-computing `(full_import, short_name)` tuples from a list of imports before looping over methods eliminates redundant `split('.')` operations. This micro-optimization shaves off ~20% of the execution time within the heavily-called `_parse_method_node`.
**Action:** When a static list is used iteratively within a tight loop (like iterating through methods in a class to find used imports), pre-compute invariant values before entering the loop.
