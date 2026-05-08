
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-08 - [JSON Serialization Overhead]
**Learning:** `dataclasses.asdict` can cause significant performance bottlenecks (~10x slower) on deeply nested structures due to recursive deep copying.
**Action:** When serializing complex or deeply nested dataclasses to JSON, use a custom recursive dictionary conversion method instead of `asdict`.
