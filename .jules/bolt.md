
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-01 - Optimize AST traversal and string processing
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children. Also, using `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for single-character delimiters in loops.
**Action:** Use direct `node.children` iteration instead of `QueryCursor` for direct structural children, and prefer `str.rpartition` over `str.split` for extracting the last segment.
