
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-24 - Optimize JSON serialization
**Learning:** `asdict` from `dataclasses` has significant overhead due to its recursive deep copying and type checking when used on deeply nested structures like the `Chunk` hierarchy. Replacing it with a custom dictionary conversion function speeds up serialization by ~10x.
**Action:** Use custom recursive dictionary conversion functions for serialization of complex objects instead of `dataclasses.asdict`.
