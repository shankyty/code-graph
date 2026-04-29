
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-04-29 - [Avoid dataclasses.asdict for deeply nested structures]
**Learning:** The use of `dataclasses.asdict` for serialization in `JSONWriter` (`src/core/writers.py`) is a significant performance bottleneck for deeply nested hierarchical chunks (e.g. "class" chunks with many child "method" chunks). The Python built-in `asdict` recursively copies and checks types, making it ~10x slower than a custom dictionary converter.
**Action:** Implement a custom recursive dictionary converter for serialization instead of `asdict` when dealing with nested tree structures representing chunks to improve serialization speed.
