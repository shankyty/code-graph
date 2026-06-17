
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Optimize tree-sitter AST traversal in Python
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body). Also, `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for single-character delimiters in string processing tight loops.
**Action:** When extracting direct children in tree-sitter, use `node.children` instead of compiling and executing a `QueryCursor`. Use `rpartition` for extracting trailing string segments.
