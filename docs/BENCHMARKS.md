# beonux-wiki · benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Full static build + search index | < 2 s | `ssg` + Python stdlib `build_search.py` |

Run `time make build` on the target commit (`git rev-parse HEAD`) to record exact build timing and gzipped search index size.
