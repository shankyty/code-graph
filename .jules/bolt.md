
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-15 - Optimize dataclass serialization
**Learning:** Using `dataclasses.asdict` to serialize deeply nested structures (like `Chunk` trees) to JSON is extremely slow because it performs a deepcopy. Using `json.dump`'s `default` handler with cached `dataclasses.fields` is more than 2x faster.
**Action:** Use a custom JSON serialization handler instead of `asdict` when serializing large or deeply nested dataclasses to avoid performance bottlenecks.
