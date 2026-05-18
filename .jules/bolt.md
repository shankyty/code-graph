
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Fast AST Child Traversal
**Learning:** In Python's `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body or imports in the root node). Also `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for extracting the last segment.
**Action:** When extracting direct structural children of AST nodes or splitting on single delimiters in tight loops, prefer direct iteration or `rpartition` over `QueryCursor` or `split`.
