# 13 · Strings & Regex

**When to use:** strict format validation, delimiter splitting, state-machine parsing, or exact regex matching without a complex data structure

**Picture:** A strict gatekeeper checking each character or token against exact formatting rules.

**Template:**
```python
import re

pattern = re.compile(r"^...$")
if pattern.fullmatch(s):
    return True
```

**Typical Complexity:** `O(n)` time, `O(1)` or `O(n)` space

[All patterns](../README.md) · [Open notebook](13-strings.ipynb)

**Problems:**
- [x] [LC 412 · Fizz Buzz](13-strings.ipynb)
- [x] [LC 468 · Validate IP Address](13-strings.ipynb)
- [x] [LC 1342 · Number of Steps to Reduce a Number to Zero](13-strings.ipynb)
- [ ] LC 8 · String to Integer (atoi) *(practice, no solution yet)*
- [ ] LC 65 · Valid Number *(practice, no solution yet)*

**Common mistakes:**
- Using `re.match` without `$` instead of `re.fullmatch`, allowing trailing newlines or extra characters to slip through
- Overlooking edge cases like leading zeros (`"01"`), empty segments (`"1..1"`), or trailing delimiters (`"1.1.1.1."`)

---

## LC 468 · Validate IP Address (Medium)

**Pattern:** string parsing / regular expressions

**Key logic:** compile exact anchor-to-anchor patterns for IPv4 (`3` repetitions of `chunk_v4.` followed by `chunk_v4`, covering `0–9`, `10–99`, `100–199`, `200–249`, `250–255` with no leading zeros) and IPv6 (`7` repetitions of `[0-9a-fA-F]{1,4}:` followed by `[0-9a-fA-F]{1,4}`). Return `"IPv4"`, `"IPv6"`, or `"Neither"` via `.fullmatch(queryIP)`.

**Complexity:** O(n) time, O(1) space.

**Pitfalls / follow-ups:**
- Leading zeros in IPv4 (`"192.168.01.1"` or `"192.168.1.00"`) must return `"Neither"`, whereas `"0"` itself is valid.
- Trailing delimiters (`"192.168.1.1."`) and IPv6 `::` compression (`"2001:db8:85a3::8A2E:0370:7334"`) must return `"Neither"`.
- Manual split alternative: split on `.` (4 parts, `isdigit()`, `0 <= int(p) <= 255`, and `str(int(p)) == p`) or `:` (8 parts, `1 <= len(p) <= 4`, all chars in hex set).

---

**Code + tests:** [`13-strings.ipynb`](13-strings.ipynb)