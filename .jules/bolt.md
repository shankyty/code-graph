
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-05-14 - [Optimize dataclass serialization]
**Learning:** For deeply nested dataclasses like `Chunk` trees, `dataclasses.asdict` is slow due to deepcopy overhead.
**Action:** Use custom dynamic serialization with pre-computed `dataclasses.fields` to avoid deepcopying while preventing brittleness from hardcoded fields.

## 2024-05-14 - [JSON serialization edge cases]
**Learning:** Using manual recursive methods to traverse and serialize dataclasses can be brittle, missing edge cases like tuples or nested dataclasses outside of lists.
**Action:** Use `json.dump`'s `default` parameter to provide a serialization handler (e.g., `_dataclass_default`) while retaining the `dataclasses.fields` caching strategy. This delegates proper recursion and error handling back to the standard library.
