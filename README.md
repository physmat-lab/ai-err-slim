# ai-err-slim

Zero-dependency CLI that compresses bloated C++ / CUDA / Rust / Python compiler errors and stack traces into compact, high-signal lines for LLM coding agents.

## Why?

When debugging with AI coding tools, 85%–95% of pasted compiler output is template expansion noise, `site-packages` frames, and repeated candidate notes. Feeding raw logs wastes context tokens and degrades fix accuracy.

`ai-err-slim` strips library frames, collapses deeply nested `<...>` generic/template signatures, deduplicates repeated lines, and keeps only actionable root errors in `< 1 ms` with pure Python standard library.

## Quick Start

```bash
pip install -e .

# Pipe any failing build or test command directly
pytest 2>&1 | ai-err-slim
cmake --build build 2>&1 | ai-err-slim -n 10
cargo check 2>&1 | ai-err-slim
```

## Example

Raw C++ template failure (`42` lines, `4,100+` chars) becomes:

```text
[ai-err-slim] 42 -> 2 lines (94.8% chars saved)
src/solver.cpp:42:19: error: no matching function for call to 'solve(std::unordered_map<...>&)'
src/solver.cpp:42:19: error: expected ';' before '}' token
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Live Showcase & Licensing

- **Empirical Lab Portal & 4K Benchmarks**: https://physmat-lab.github.io/
- **Commercial Licensing & Custom GPU / Optics / AI Optimization**: `fanmo2004@outlook.com`

## License

MIT — MoFan · PhysMat Lab (`fanmo2004@outlook.com`)
