
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-06-30 - Optimize JavaParser queries and string extraction
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body, packages, imports). Additionally, using `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for extracting the last segment.
**Action:** When extracting direct children in ASTs, use `node.children` iteration instead of `QueryCursor`. Use `str.rpartition` instead of `str.split` for single-character delimited extraction.
