
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-20 - Fast direct child traversal in tree-sitter
**Learning:** In Python `tree-sitter` bindings, iterating directly over `node.children` and checking `child.type` is significantly faster than using `QueryCursor` for direct children.
**Action:** Use `node.children` for extracting packages, imports, and methods in `JavaParser`, but keep `QueryCursor` for deeply nested captures like `classes`.
## 2024-05-20 - Efficient nested dataclass serialization
**Learning:** Serializing deeply nested dataclasses with `dataclasses.asdict` is slow due to deepcopy overhead.
**Action:** Use `json.dump`'s `default` parameter with a handler that leverages cached `dataclasses.fields` for better performance.
