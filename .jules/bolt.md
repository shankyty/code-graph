
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2024-05-18 - Avoid dataclasses.asdict for deeply nested trees
**Learning:** `dataclasses.asdict` has a high overhead for serializing deeply nested dataclass trees (like `Chunk` trees) due to its use of deepcopy, resulting in significantly slower JSON serialization compared to providing a custom default handler.
**Action:** When serializing deeply nested dataclass trees to JSON, use `json.dump`'s `default` parameter with a handler that leverages cached `dataclasses.fields` to delegate recursion safely to the standard library while maintaining optimal performance.
