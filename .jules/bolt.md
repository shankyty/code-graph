
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-06 - Replace tree-sitter QueryCursor with direct children iteration for direct child structures
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than compiling and running `QueryCursor` (e.g. `(import_declaration) @import`) when searching for direct structural children, such as imports/packages in a root node or methods in a class body.
**Action:** When extracting direct structural children that do not require deep traversal, use `node.children` iteration instead of `QueryCursor` to optimize parsing performance.
