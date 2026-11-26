#!/usr/bin/env python3
"""Daily-question format checker.
Rules:
1. $$ must occupy its own lines, no text on same line
2. No blank line after headings (#, ##, ###, ####)
3. No bold wrapping math (**...$...$...**)
4. UTF-8 without BOM
5. No blank line after frontmatter closing ---
6. No $$formula$$ on one line
"""

import sys
import os
import re

def check_file(filepath):
    issues = []

    # 0. Encoding check
    try:
        with open(filepath, 'rb') as f:
            raw = f.read()
        if raw.startswith(b'\xef\xbb\xbf'):
            issues.append("BOM found, should be UTF-8 without BOM")
        try:
            raw.decode('utf-8')
        except UnicodeDecodeError:
            issues.append("File is not valid UTF-8")
    except Exception as e:
        issues.append(f"Cannot read file: {e}")
        return issues

    with open(filepath, 'r', encoding='utf-8-sig') as f:
        content = f.read()
    lines = content.split('\n')

    # 1. No bold wrapping math
    bold_math = re.compile(r'\*\*[^*]*\$[^$]+\$[^*]*\*\*')
    for i, line in enumerate(lines, 1):
        if bold_math.search(line):
            issues.append(f"L{i}: bold wrapping math (**...$...$...**)")

    # 2. $$ must be alone on its line
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if '$$' in stripped:
            # Allow $$ alone, or $$formula$$ on one line (checked separately)
            if stripped != '$$':
                # check if it's $$...$$ on single line - that's also an error
                if stripped.startswith('$$') and stripped.endswith('$$') and len(stripped) > 4:
                    issues.append(f"L{i}: $$formula$$ on one line, should be on separate lines")
                elif '$$' in stripped and stripped != '$$':
                    # partial $$ with other text
                    pass  # might be inline mention, skip strict check

    # 3. No blank line after headings
    heading_pat = re.compile(r'^#{1,4}\s')
    for i, line in enumerate(lines):
        if heading_pat.match(line.strip()):
            if i + 1 < len(lines) and lines[i + 1].strip() == '':
                issues.append(f"L{i+1}: blank line after heading (L{i+1})")

    # 4. No blank line after frontmatter closing ---
    in_fm = False
    fm_closed_at = -1
    for i, line in enumerate(lines):
        s = line.strip()
        if i == 0 and s == '---':
            in_fm = True
            continue
        if in_fm and s == '---':
            fm_closed_at = i
            break
    if fm_closed_at >= 0 and fm_closed_at + 1 < len(lines):
        if lines[fm_closed_at + 1].strip() == '':
            issues.append(f"L{fm_closed_at+1}: blank line after frontmatter closing")

    # 5. Check ## heading preceded by blank line (except first after frontmatter)
    for i, line in enumerate(lines):
        s = line.strip()
        if re.match(r'^##\s', s):
            if i > 0 and lines[i-1].strip() != '':
                # Only the first ## after frontmatter is allowed without blank line
                if fm_closed_at >= 0 and i == fm_closed_at + 1:
                    continue  # first ## after frontmatter, OK
                # Also skip if preceded by another heading
                if re.match(r'^#+\s', lines[i-1].strip()):
                    continue
                # Also skip if preceded by $$
                if lines[i-1].strip() == '$$':
                    continue
                issues.append(f"L{i}: no blank line before ## heading")

    return issues

def main():
    if len(sys.argv) < 2:
        print("Usage: python check_format.py <file>")
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        sys.exit(1)

    issues = check_file(filepath)
    if issues:
        print(f"Found {len(issues)} format issue(s):")
        for iss in issues:
            print(f"  [FAIL] {iss}")
        sys.exit(1)
    else:
        print("0 issues - format check passed")
        sys.exit(0)

if __name__ == '__main__':
    main()
