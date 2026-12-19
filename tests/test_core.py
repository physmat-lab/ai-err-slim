"""Unit tests for ai-err-slim."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from ai_err_slim.core import slim_log  # noqa: E402


class AiErrSlimTests(unittest.TestCase):
    def test_cpp_template_noise_compression(self) -> None:
        raw = "\n".join(
            [
                "src/solver.cpp:42:19: error: no matching function for call to 'solve(std::unordered_map<std::basic_string<char>, std::vector<double, std::allocator<double>>>&)'",
                *[
                    f"/usr/include/c++/13/bits/stl_algo.h:{100 + i}: note: candidate template ignored: deduced conflicting types"
                    for i in range(40)
                ],
                "src/solver.cpp:42:19: error: expected ';' before '}' token",
            ]
        )
        res = slim_log(raw, max_lines=8)
        self.assertLessEqual(res.kept_lines, 8)
        self.assertGreater(res.char_reduction_pct, 85.0)
        self.assertIn("<...>", res.output)
        self.assertIn("src/solver.cpp:42:19: error:", res.output)

    def test_python_traceback_keeps_user_frame_and_drops_site_packages(self) -> None:
        raw = "\n".join(
            [
                "Traceback (most recent call last):",
                '  File "/usr/lib/python3.13/site-packages/torch/nn/modules/module.py", line 1500, in _wrapped_call_impl',
                "    return self._call_impl(*args, **kwargs)",
                '  File "app/train.py", line 88, in step',
                "    loss = model(batch)",
                "RuntimeError: mat1 and mat2 shapes cannot be multiplied (32x128 and 64x10)",
            ]
        )
        res = slim_log(raw, max_lines=10)
        self.assertNotIn("site-packages", res.output)
        self.assertIn('File "app/train.py", line 88, in step', res.output)
        self.assertIn("RuntimeError:", res.output)


if __name__ == "__main__":
    unittest.main()
