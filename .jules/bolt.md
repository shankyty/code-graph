
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-28 - Optimize dataclass serialization in JSONWriter
**Learning:** Using `dataclasses.asdict` for deep, nested data structures incurs significant overhead due to its reliance on `deepcopy`. Custom serialization utilizing `dataclasses.fields` to dynamically reconstruct nested dictionaries provides up to ~4.5x speedup.
**Action:** Implement custom recursive dictionary conversion avoiding `deepcopy` when serializing deeply nested `dataclass` trees to JSON.
