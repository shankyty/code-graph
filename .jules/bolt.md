
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-20 - [Optimize Import Usage Detection in JavaParser]
**Learning:** Checking import usage in Java code involved repeatedly splitting import strings within a hot loop (once per import per method), resulting in numerous redundant operations.
**Action:** Pre-calculate `(full_import, short_name)` tuples at the file level and pass them down to the method-level parsers to avoid redundant string manipulation in hot loops.
