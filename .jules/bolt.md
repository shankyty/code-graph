
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-23 - JavaParser Import Optimization
**Learning:** Pre-calculating import short names in `JavaParser.parse` avoids repeated string splitting in `_parse_method_node` (which runs for every method * every import). This simple O(N) preprocessing significantly speeds up parsing for large files with many imports and methods.
**Action:** Always look for invariants in nested loops (like checking imports against methods) that can be hoisted out.
