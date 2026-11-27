# Why Your SQL Queries Are Slow 🐢➡️⚡ | How B-Tree Indexes Work Under the Hood (Code & Chill #06)
# Senior Rule: An unindexed WHERE clause forces your disk to read the entire table.

# --- ❌ FULL TABLE SCAN — O(n) 50M Rows ---
SELECT * FROM users
WHERE email = 'mocha@cat.dev';

-- Seq Scan on 50,000,000 rows
-- Execution time: 4,820.5 ms 💥

# --- ✅ B-TREE INDEX — O(log n) 3 Hops ---
CREATE INDEX idx_users_email
ON users (email);

-- Index Cond: (email = 'mocha@cat.dev')
-- Execution time: 0.38 ms ⚡ (12,000x faster)
