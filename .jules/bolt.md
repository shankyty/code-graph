
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Custom Dictionary Serialization for Dataclasses
**Learning:** For serializing deeply nested dataclasses like `Chunk` trees, `dataclasses.asdict` has significant overhead due to deepcopying and generic recursive type checking.
**Action:** Use a custom recursive dictionary mapping (e.g., `_chunk_to_dict` in `JSONWriter`) instead of `dataclasses.asdict`, which is ~3x faster.
