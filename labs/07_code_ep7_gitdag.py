# Git Does NOT Store Diffs! 🤯 | The Directed Acyclic Graph (DAG) Inside .git (Code & Chill #07)
# Senior Rule: Git is a content-addressable filesystem built on a Merkle DAG.

# --- ❌ MYTH: Git Replays Line Diffs ---
v1 ---> (+line 10) ---> (-line 4) ---> v500
# Replaying 500 diffs on checkout
# would take forever! 💥

# --- ✅ TRUTH: Immutable Snapshot DAG ---
commit (9f3a1) -> tree (4b825)
  ├── app.py  -> blob (a18c9) [new]
  └── lib.py  -> blob (77e10) [reused pointer!]
# Checkout = instant pointer flip ⚡
