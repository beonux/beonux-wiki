# beonux-wiki · benchmarks

## Speed, 29 December 2026

Measured on a quiet Mac with an Apple M1 Pro. Each step ran five times, and the middle time counts. `python3 scripts/bench.py record` writes these figures to `data/bench.json`.

| Step | Time |
| :--- | ---: |
| Build the site | 816 ms |
| Make the search index | 200 ms |
| Start a small check | 25 ms |

The next table gives the speed score of Lighthouse out of 100, on a simulated phone, for each run. The pages came from this Mac, so the public website may score otherwise.

| Page | Score | Main picture or text shown |
| :--- | ---: | ---: |
| English homepage | 99, 99, 99 | 1.9 s |
| French homepage | 100, 100, 100 | 1.4 s |

Every other page scored 99 or 100. On a simulated computer, both homepages scored 100. Accessibility, best practice and search scored 100 on every page meant for search.
