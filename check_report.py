#!/usr/bin/env python3
"""Zero-dependency quality & SOP guardrail checker for A/H-share equity research reports."""

import re
import sys
from pathlib import Path


def check_report(file_path: str) -> int:
    path = Path(file_path)
    if not path.exists():
        print(f"[ERROR] File not found: {file_path}")
        return 2

    text = path.read_text(encoding="utf-8")
    errors = []
    warnings = []

    # 1. Check merged stock/sector ratings
    merged_patterns = [
        r"买入\s*/\s*超配",
        r"Buy\s*/\s*OW",
        r"卖出\s*/\s*低配",
        r"Sell\s*/\s*UW",
    ]
    for pat in merged_patterns:
        if re.search(pat, text, re.IGNORECASE):
            errors.append(f"Found merged rating label matching /{pat}/ — split Stock Rating vs Sector View.")

    # 2. Check statistical mismatch: median +/- SD
    if re.search(r"中位数\s*[±+-]\s*\d*(?:\.\d+)?\s*SD", text, re.IGNORECASE):
        errors.append("Statistical mismatch: '中位数 ± SD' found — use '均值 ± SD' or '中位数 ± MAD/历史分位'.")

    # 3. Check time mismatch: FY27E EPS x FTM P/E
    if re.search(r"FY\d{2}E\s*EPS.*FTM\s*P/E", text, re.IGNORECASE):
        errors.append("Horizon mismatch: FY EPS paired with FTM P/E — align NTM with NTM or FY with FY.")

    # 4. Check Bear/Base/Bull probabilities sum to 100% if present
    prob_matches = re.findall(r"(?:Bear|Base|Bull).*?(\d+(?:\.\d+)?)%", text, re.IGNORECASE)
    if len(prob_matches) == 3:
        total = sum(float(p) for p in prob_matches)
        if abs(total - 100.0) > 0.1:
            errors.append(f"Bear/Base/Bull probabilities sum to {total:.1f}%, expected 100.0%.")

    # 5. Check leftover template placeholders
    placeholders = re.findall(r"\[(?:\.\.\.|YYYY|如：|数值|X\.X)[^\]]*\]", text)
    if placeholders:
        warnings.append(f"Detected {len(placeholders)} unfilled template placeholder(s), e.g. {placeholders[:3]}.")

    # 6. Check required sections
    for label, pattern in [
        ("Disclaimer (免责声明)", r"免责声明|不构成.*投资建议"),
        ("Thesis Flip Triggers (推翻阈值)", r"推翻.*阈值|Thesis Flip Triggers"),
        ("Downside & Upside Risks (双向风险)", r"下行风险.*上行风险|上行风险.*下行风险|Downside.*Upside"),
    ]:
        if not re.search(pattern, text, re.IGNORECASE | re.DOTALL):
            warnings.append(f"Missing recommended section: {label}")

    print(f"=== SOP Audit: {path.name} ===")
    for e in errors:
        print(f"  [FAIL] {e}")
    for w in warnings:
        print(f"  [WARN] {w}")
    if not errors and not warnings:
        print("  [PASS] All checks passed!")
    elif not errors:
        print("  [PASS] No blocking errors (review warnings above).")

    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/check_report.py <path/to/report.md>")
        sys.exit(2)
    sys.exit(check_report(sys.argv[1]))
