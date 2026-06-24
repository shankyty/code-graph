
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-24 - Optimize tree-sitter direct children extraction
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body). String method `rpartition` is faster than `split` for extracting short names.
**Action:** When extracting direct structural children (packages, imports, methods), use `node.children` iteration instead of query cursors.
