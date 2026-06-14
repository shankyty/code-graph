
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-14 - Serialize Dataclasses via json.dump default instead of asdict
**Learning:** `dataclasses.asdict` performs a deepcopy of all elements, which adds severe performance overhead when serializing deeply nested AST structures (like Chunk trees) to JSON.
**Action:** Use `json.dump`'s `default` parameter with a custom handler that leverages a cached `dataclasses.fields` lookup. This safely delegates recursion to the optimized C implementation of the `json` module, maintaining correct serialization while avoiding the O(N) deepcopy overhead.
