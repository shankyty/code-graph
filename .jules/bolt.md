
**Learning:** The file processing pipeline was reading each source file twice: once for checksum calculation (streaming) and once for parsing (full read). Since source files are typically small enough to fit in memory, reading once into a buffer and using it for both operations significantly reduces I/O overhead.
**Action:** When calculating checksums for files that will be parsed immediately after, read into memory once.
## 2026-03-01 - Optimize string splitting in JavaParser imports
**Learning:** During Java parsing, repeatedly calling `imp.split('.')[-1]` inside the method parsing loop scales poorly ((M \times I)$ where M is methods and I is imports), causing significant overhead in .
**Action:** Pre-compute short import names once per file at the class level and pass them down as tuples to eliminate redundant string manipulation.
## 2026-03-01 - Optimize string splitting in JavaParser imports
**Learning:** During Java parsing, repeatedly calling imp.split('.')[-1] inside the method parsing loop scales poorly, causing significant overhead.
**Action:** Pre-compute short import names once per file at the class level and pass them down as tuples to eliminate redundant string manipulation.
