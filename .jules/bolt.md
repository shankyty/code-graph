
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-23 - Optimize dataclass serialization in JSONWriter
**Learning:** Using `dataclasses.asdict` for deep, recursive nested structures (like a hierarchical `Chunk` object containing many sub-chunks as children) incurs heavy `deepcopy` overhead, which is surprisingly slow.
**Action:** Use custom dynamic serialization that pre-computes `dataclasses.fields()` on the class. It skips `deepcopy` overhead and is much faster, while preventing brittleness from hardcoded field mappings.
