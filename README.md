<div align="center">

# ai-err-slim

**Deterministic ~90% Stack-Trace & C++/CUDA Template Token Compressor for AI Coding Agents**

[![PyPI](https://img.shields.io/badge/PyPI-ai--err--slim-0E0E0E?style=for-the-badge&logo=pypi&logoColor=5EEAD4)](https://physmatlab.com/mcp.html)
[![MCP Tool](https://img.shields.io/badge/MCP-compress__traceback-0E0E0E?style=for-the-badge&logo=cloudflare&logoColor=E5C185)](https://physmatlab.com/mcp.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-0E0E0E?style=for-the-badge&logoColor=FAFAFA)](./LICENSE)

</div>

## Quickstart

```bash
pytest 2>&1 | ai-err-slim
```

Strips noisy vendor frames, repeated site-packages paths, and bloated template signatures deterministically before feeding error logs into Cursor or Claude Code—available both as a zero-dependency MIT CLI and via our hosted `compress_traceback` MCP tool.

---

### Part of the PhysMat Lab Open-Core Ecosystem

- **Interactive Web Sandbox**: [Try Traceback Compression via 17-Tool MCP](https://physmatlab.com/mcp.html)
- **Zero-Login 17-Tool MCP**: `https://api.physmatlab.com/mcp` ([Setup Guide](https://physmatlab.com/mcp.html))
- **Engineering Benchmarks & Journal**: [physmatlab.com/blog.html](https://physmatlab.com/blog.html)
- **Support & Commercial Licensing**: `hello@physmatlab.com` · `licensing@physmatlab.com`
