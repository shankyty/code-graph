
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Optimize tree-sitter AST queries in JavaParser
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster (~27% improvement) than using `QueryCursor` and `captures` when searching for direct structural children (e.g., methods in a class body, imports, or package declarations).
**Action:** When extracting direct children from a tree-sitter node in Python, prefer direct iteration over `node.children` instead of compiling and executing `Query` objects to avoid initialization overhead and improve parsing speed. Keep `QueryCursor` for complex nested lookups (like extracting classes).
