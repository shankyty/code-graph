
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-30 - Optimize JavaParser by replacing QueryCursor with child iteration
**Learning:** In the Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using a `QueryCursor` with pre-compiled queries when extracting direct structural children (such as methods in a class body or imports/packages at the file root). Benchmarks showed child iteration taking ~0.14s compared to ~1.78s for `QueryCursor` over 100,000 iterations.
**Action:** When extracting direct children from an AST node in Python `tree-sitter`, prefer `for child in node.children:` over `QueryCursor`. Reserve queries for deeply nested or complex extractions (e.g., finding classes embedded within other structures).
