
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## $(date +%Y-%m-%d) - Optimize JSON serialization for deeply nested dataclasses
**Learning:** `dataclasses.asdict` is slow for deeply nested dataclass structures because it uses deepcopy recursively, resulting in significant overhead (around 2x slower for our Chunk trees).
**Action:** Use `json.dump`'s `default` parameter with a custom handler that delegates recursion safely to the standard library by caching and iterating `dataclasses.fields` instead of manual recursive serialization which can be brittle (missing edge cases).
