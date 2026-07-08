
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-07-08 - Dataclass Serialization Overhead
**Learning:** For serializing deeply nested dataclasses like `Chunk` trees, `dataclasses.asdict` is slow due to deepcopy overhead.
**Action:** Instead of manual recursive serialization which can be brittle (missing edge cases), use `json.dump`'s `default` parameter with a handler that leverages cached `dataclasses.fields` to delegate recursion safely to the standard library while maintaining performance.
