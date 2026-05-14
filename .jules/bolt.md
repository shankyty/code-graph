
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2026-05-14 - Replace dataclasses.asdict for ~10x Faster Serialization
**Learning:** `dataclasses.asdict` is unexpectedly slow for deeply recursive nested dataclass structures because it performs a `deepcopy` under the hood and includes generic type-checking overhead.
**Action:** When serializing deeply nested or recursive dataclasses, use an explicit dictionary mapping to bypass the `deepcopy` overhead and improve performance.
