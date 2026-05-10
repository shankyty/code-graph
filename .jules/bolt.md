
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2025-05-10 - dataclasses.asdict Performance on Nested Structures
**Learning:** dataclasses.asdict uses a generic deepcopy and recursive conversion approach which is ~10x slower for deeply nested recursive dataclasses (like AST or Chunk trees) compared to a manual dictionary comprehension.
**Action:** For heavily nested, recursively structured dataclasses that need serialization, implement a custom to_dict method rather than using dataclasses.asdict.
