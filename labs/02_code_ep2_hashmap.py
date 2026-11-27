# Stop Using Nested Loops! ⚡ | How Hash Maps Make Python 10,000x Faster (Code & Chill #02)
# Senior Rule: Trade a tiny bit of RAM for O(1) dictionary lookups.

# --- ❌ SLOW O(n²) — 100,000,000 Checks (14.2s) ---
matches = []
for u in users:          # 10,000x
    for o in orders:     # 10,000x
        if u.id == o.uid:
            matches.append((u, o)) # 💥

# --- ✅ FAST O(n) — Hash Map Lookup (0.002s) ---
order_map = {o.uid: o for o in orders}

matches = [
    (u, order_map[u.id])
    for u in users if u.id in order_map
]  # 10,000x faster ⚡
