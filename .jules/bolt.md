
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-06-23 - Optimize tree-sitter AST traversal and string extraction
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (e.g., packages, imports, and methods). Also, `str.rpartition('.')[-1]` is faster than `str.split('.')[-1]` for extracting short names with single-character delimiters in tight loops.
**Action:** Use direct AST child iteration for simple structural extractions and reserve `QueryCursor` for complex or deeply nested queries. Use `rpartition` for single-delimiter string splitting in tight loops.
