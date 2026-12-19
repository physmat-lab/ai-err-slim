"""Core log slimming engine (zero dependencies, zero regex)."""

from __future__ import annotations

from dataclasses import dataclass

NOISE_SUBSTRINGS = (
    "site-packages",
    "dist-packages",
    "importlib._bootstrap",
    "frozen importlib",
    "note: candidate template ignored",
    "note: candidate function not viable",
    "note: in instantiation of",
    "note: expanded from macro",
    "required from here",
    "during handling of the above exception",
)

SIGNAL_MARKERS = (
    "error:",
    "fatal error:",
    "undefined reference",
    "segmentation fault",
    "assertionerror",
    "typeerror:",
    "valueerror:",
    "keyerror:",
    "attributeerror:",
    "runtimeerror:",
    "importerror:",
    "modulenotfounderror:",
    "syntaxerror:",
    "error[e",
    "panicked at",
    "failed ",
    "traceback (most recent call last):",
)


@dataclass(frozen=True)
class SlimResult:
    output: str
    raw_lines: int
    kept_lines: int
    raw_chars: int
    kept_chars: int

    @property
    def line_reduction_pct(self) -> float:
        if self.raw_lines == 0:
            return 0.0
        return (1.0 - self.kept_lines / self.raw_lines) * 100.0

    @property
    def char_reduction_pct(self) -> float:
        if self.raw_chars == 0:
            return 0.0
        return (1.0 - self.kept_chars / self.raw_chars) * 100.0


def _collapse_angle_templates(line: str, max_inner: int = 24) -> str:
    """Fold deeply nested C++/Rust generic template noise <...>."""
    if "<" not in line or ">" not in line:
        return line
    out: list[str] = []
    depth = 0
    buf: list[str] = []
    for ch in line:
        if ch == "<":
            if depth == 0:
                buf = ["<"]
            else:
                buf.append(ch)
            depth += 1
        elif ch == ">" and depth > 0:
            depth -= 1
            buf.append(ch)
            if depth == 0:
                chunk = "".join(buf)
                if len(chunk) > max_inner and ("," in chunk or "::" in chunk):
                    out.append("<...>")
                else:
                    out.append(chunk)
                buf = []
        else:
            if depth > 0:
                buf.append(ch)
            else:
                out.append(ch)
    if buf:
        out.extend(buf)
    return "".join(out)


def _is_noise_line(line: str) -> bool:
    low = line.lower()
    for needle in NOISE_SUBSTRINGS:
        if needle in low:
            return True
    return False


def _is_signal_line(line: str) -> bool:
    low = line.lower().strip()
    if not low:
        return False
    for marker in SIGNAL_MARKERS:
        if marker in low:
            return True
    if low.startswith('file "') and ", line " in low:
        return True
    if "--> " in low and ":" in low:
        return True
    return False


def slim_log(text: str, max_lines: int = 12, include_stats: bool = True) -> SlimResult:
    """Compress raw build/runtime error logs into compact high-signal lines."""
    raw_lines_list = text.splitlines()
    raw_lines = len(raw_lines_list)
    raw_chars = len(text)

    deduped: list[str] = []
    seen: set[str] = set()
    prev_was_user_frame = False

    for raw in raw_lines_list:
        cleaned = _collapse_angle_templates(raw.rstrip())
        stripped = cleaned.strip()
        if not stripped:
            continue
        if _is_noise_line(stripped):
            prev_was_user_frame = False
            continue

        keep = _is_signal_line(stripped) or prev_was_user_frame
        if stripped.lower().startswith('file "') and ", line " in stripped.lower():
            prev_was_user_frame = True
        else:
            prev_was_user_frame = False

        if not keep:
            continue
        if stripped in seen:
            continue
        seen.add(stripped)
        deduped.append(cleaned)

    if not deduped and raw_lines_list:
        tail = [ln.rstrip() for ln in raw_lines_list if ln.strip()][-max_lines:]
        deduped = [_collapse_angle_templates(ln) for ln in tail]

    if len(deduped) > max_lines:
        head_n = max(1, max_lines // 2)
        tail_n = max_lines - head_n
        omitted = len(deduped) - max_lines
        selected = (
            deduped[:head_n]
            + [f"... ({omitted} intermediate diagnostic lines folded) ..."]
            + deduped[-tail_n:]
        )
    else:
        selected = deduped

    body = "\n".join(selected)
    if include_stats and raw_lines > 0:
        char_pct = (1.0 - len(body) / max(1, raw_chars)) * 100.0
        header = (
            f"[ai-err-slim] {raw_lines} -> {len(selected)} lines "
            f"({char_pct:.1f}% chars saved)"
        )
        final_output = header + "\n" + body + ("\n" if body else "")
    else:
        final_output = body + ("\n" if body else "")

    return SlimResult(
        output=final_output,
        raw_lines=raw_lines,
        kept_lines=len(selected),
        raw_chars=raw_chars,
        kept_chars=len(body),
    )
