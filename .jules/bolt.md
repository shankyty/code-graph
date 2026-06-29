
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - [Optimize JavaParser AST traversal]
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and pre-compiled queries when searching for direct structural children (e.g., methods in a class body). Also, `rpartition` is faster than `split` for extracting segments with single-character delimiters.
**Action:** When extracting direct children like packages, imports, and methods in `tree-sitter`, use direct node iteration (`node.children`) instead of `QueryCursor`. Use `rpartition('.')[-1]` for extracting short class names from imports.
