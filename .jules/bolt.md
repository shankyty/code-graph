
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-07-05 - Direct AST Child Iteration over QueryCursor
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than compiling a `Query` and using `QueryCursor` when searching for direct structural children (e.g., packages, imports, and methods in a class body). Also, for string splitting with a single-character delimiter in tight loops, `str.rpartition('.')[-1]` is much faster than `str.split('.')[-1]`.
**Action:** Use direct AST child iteration (`node.children`) instead of `QueryCursor` for extracting simple, flat structures in parsers to reduce initialization and iteration overhead. Use `str.rpartition` over `str.split` for simple suffix extraction.
