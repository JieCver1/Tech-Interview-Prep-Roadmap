# 16 · SQL

**When to use:** relational joins, aggregations (`GROUP BY` / `HAVING`), window functions (`ROW_NUMBER`, `DENSE_RANK`, `LAG`/`LEAD`), and top-N per group queries

**Picture:** Filter rows (`WHERE`) → group & summarize (`GROUP BY` / `HAVING`) → rank within partitions (`OVER (PARTITION BY ... ORDER BY ...)`) → pick top rows.

**Template:**
```sql
WITH ranked AS (
    SELECT
        *,
        DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) AS rnk
    FROM Employee
)
SELECT *
FROM ranked
WHERE rnk <= 3;
```

[All patterns](../README.md) · [Open notebook](16-sql.ipynb)

**Problems:**
- [ ] LC 175 · Combine Two Tables *(Easy)*
- [ ] LC 176 · Second Highest Salary *(Medium)*
- [ ] LC 184 · Department Highest Salary *(Medium)*
- [ ] LC 185 · Department Top Three Salaries *(Hard)*
- [ ] LC 197 · Rising Temperature *(Easy)*
- [ ] LC 1251 · Average Selling Price *(Easy)*

**Common mistakes:**
- Using `INNER JOIN` instead of `LEFT JOIN` when unmatched rows must still appear as `NULL`
- Using `RANK()` instead of `DENSE_RANK()` when ties shouldn't leave gaps (e.g., top 3 distinct salaries)
- Filtering a window function inside `WHERE` instead of wrapping it in a CTE / subquery
