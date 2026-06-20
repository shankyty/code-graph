
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-20 - Fast AST iteration in tree-sitter
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` and `captures` when searching for direct structural children (like methods inside a class body or imports/packages at the file root).
**Action:** When extracting direct descendants from AST nodes in `tree-sitter`, use `node.children` iteration instead of initialising and executing `QueryCursor`.
