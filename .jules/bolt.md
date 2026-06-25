
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.

## 2024-06-25 - Optimize dataclass serialization and string parsing
**Learning:** `dataclasses.asdict` performs deep copies which are slow for large nested trees. Delegating recursion to `json.dump` with a custom cached `default` handler is much faster. Character-by-character string iteration is also very slow in Python; using `str.find` to skip characters is significantly faster for balanced bracket parsing.
**Action:** Avoid `asdict` for large nested structures in JSON serialization. Use `str.find` for parsing when skipping characters is possible.
