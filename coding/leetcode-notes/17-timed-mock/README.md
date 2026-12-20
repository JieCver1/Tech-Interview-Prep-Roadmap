# 17 · Timed mock

**When to use:** full-length timed assessment simulations (e.g., 70-minute CodeSignal GCA with 4 tasks, or 90-minute 4-Medium interview sets) with no notes

**Picture:** Real exam conditions—underline tie-breaks and edge rules first, write the simplest solution that fits the constraints, and only optimize when needed.

**Time budget (CodeSignal GCA — 70 min):**
- **Q1:** ~8 min (warm-up / single pass)
- **Q2:** ~10 min (string parsing / Counter / intervals)
- **Q3:** ~20–25 min (2D matrix simulation / BFS)
- **Q4:** remaining time (prefix sum + hash map / sliding window / binary search on answer / heap)

[All patterns](../README.md) · [Open notebook](17-timed-mock.ipynb)

**Mocks:**
- [ ] Mock 1: CodeSignal GCA format (4 questions, 70 min)
- [ ] Mock 2: CodeSignal GCA format (4 questions, 70 min)
- [ ] Mock 3: CodeSignal GCA format (4 questions, 70 min)

**Common mistakes:**
- Over-optimizing Q1/Q2 when `O(n^2)` already passes the constraints
- Missing tie-break rules (e.g., alphabetical order on equal counts) or off-by-one boundaries in grid simulation
- Spending >25 min stuck on Q3 instead of moving to Q4 and returning later
