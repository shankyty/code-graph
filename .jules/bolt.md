
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-18 - [Optimize JavaParser tree-sitter queries by using direct child iteration]
**Learning:** [tree-sitter Python bindings have a high overhead when using QueryCursor compared to directly iterating over node.children for immediate structural children.]
**Action:** [Prefer iterating over node.children directly for simple top-level extraction rather than relying on query capturing.]
