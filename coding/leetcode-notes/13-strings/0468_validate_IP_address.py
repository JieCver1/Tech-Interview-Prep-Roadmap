"""
LC 468 - Validate IP Address - Medium
https://leetcode.com/problems/validate-ip-address/

Pattern:    string parsing / regular expressions
Complexity: O(n) time, O(1) space (where n = len(queryIP); inputs > 39 chars fail immediately)

Problem:
Given a string `queryIP`, return `"IPv4"` if it is a valid IPv4 address, `"IPv6"` if it is
a valid IPv6 address, or `"Neither"` otherwise (leading zeros are forbidden in IPv4,
allowed in IPv6).

Hints:
1. IPv4 has 4 dot-separated octets (`0`–`255`) with no leading zeros (except `"0"` itself).
2. IPv6 has 8 colon-separated groups of `1` to `4` hexadecimal characters (`0-9`, `a-f`, `A-F`),
   where leading zeros are valid and `::` shorthand is not allowed.
3. Either validate strictly with compiled `re.fullmatch` patterns or split on `.` / `:` and check
   segment count, length, and character/numeric bounds.

Key logic:
- Optimal (Regex `fullmatch`): Compile exact anchor-to-anchor patterns for IPv4 (`3` repetitions of
  `chunk_v4.` followed by `chunk_v4`, covering `0–9`, `10–99`, `100–199`, `200–249`, `250–255`) and
  IPv6 (`7` repetitions of `[0-9a-fA-F]{1,4}:` followed by `[0-9a-fA-F]{1,4}`). Return `"IPv4"`,
  `"IPv6"`, or `"Neither"` via `.fullmatch(queryIP)` (O(n) time, O(1) space).
- Manual split alternative: Split by `.` (expect 4 parts, each `isdigit()`, `0 <= int(p) <= 255`,
  and `str(int(p)) == p` to reject leading zeros) or by `:` (expect 8 parts, `1 <= len(p) <= 4`,
  all chars in `0123456789abcdefABCDEF`).

Pitfalls / follow-ups:
- Leading zeros in IPv4 (e.g., `"192.168.01.1"` or `"192.168.1.00"`) must return `"Neither"`, whereas
  `"0"` itself is valid.
- Trailing delimiters (e.g., `"192.168.1.1."` or `"2001:db8:85a3::8A2E:0370:7334:"`) must return `"Neither"`.
- In `re.match` without `$`, a trailing newline (`"1.1.1.1\n"`) could slip through; `re.fullmatch`
  prevents partial trailing matches.
"""

import re


class Solution:
    # Optimal (Regex fullmatch): O(n) time, O(1) space
    def validIPAddress(self, queryIP: str) -> str:
        # return IPv4 or IPv6 or Neither
        # use re.fullmatch
        # IPv4 octet: 0-9, 10-99, 100-199, 200-249, or 250-255 (no leading zeros)
        # {2} — Applies strictly to [0-9], requiring 2 digits in a row (equivalent to writing [0-9][0-9])
        chunk_v4 = r'(?:[0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])'
        pattern_v4 = re.compile(rf'^(?:{chunk_v4}\.){{3}}{chunk_v4}$')
        
        # IPv6 group: 1 to 4 hexadecimal characters (leading zeros allowed)
        chunk_v6 = r'[0-9a-fA-F]{1,4}'
        pattern_v6 = re.compile(rf'^(?:{chunk_v6}:){{7}}{chunk_v6}$')
        
        if pattern_v4.fullmatch(queryIP):
            return "IPv4"
        elif pattern_v6.fullmatch(queryIP):
            return "IPv6"
        else:
            return "Neither"


def test_validate_ip_address():
    sol = Solution()
    assert sol.validIPAddress("172.16.254.1") == "IPv4"
    assert sol.validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334") == "IPv6"
    assert sol.validIPAddress("256.256.256.256") == "Neither"
    assert sol.validIPAddress("192.168.01.1") == "Neither"
    assert sol.validIPAddress("2001:0db8:85a3::8A2E:037j:7334") == "Neither"