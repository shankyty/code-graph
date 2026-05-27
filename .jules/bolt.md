
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2023-10-27 - Direct iteration is faster than tree-sitter QueryCursor for structural direct children
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster (~15-20x) than using `Query` and `QueryCursor.captures` when searching for nodes that are direct structural children (e.g., packages and imports under the root node, or methods under a class body).
**Action:** When extracting direct structural children from an AST node, use a simple `for child in node.children` loop instead of compiling and executing a `Query`. Reserve `QueryCursor` for extracting deeply nested structures or recursive patterns where direct iteration would be complex or insufficient.
