
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - Optimize JSON serialization for deeply nested dataclasses
**Learning:** `dataclasses.asdict` is extremely slow for deeply nested structures (like our hierarchical `Chunk` objects) due to significant deepcopy overhead.
**Action:** Instead of `asdict` or manual recursive serialization, delegate recursion to the standard library by using `json.dump`'s `default` parameter with a handler that leverages cached `dataclasses.fields` for optimal performance.
