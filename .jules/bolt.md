
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - Optimize tree-sitter AST Traversal
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, and methods in a class body). Also, `rpartition('.')[-1]` is faster than `split('.')[-1]` for single character delimiters.
**Action:** When extracting direct children of a node, prefer simple Python iteration over `QueryCursor`. Use `rpartition` instead of `split` when getting the last part of a string separated by a single character.
