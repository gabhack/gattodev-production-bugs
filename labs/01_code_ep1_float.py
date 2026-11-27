# Why 0.1 + 0.2 = 0.30000000000000004 💥 | Floating-Point IEEE 754 Explained (Code & Chill #01)
# Senior Rule: Never store money in IEEE-754 floats. Use integer cents or Decimal.

# --- ❌ JUNIOR BUG (Float Precision Trap) ---
price = 0.1 + 0.2
print(price)
# -> 0.30000000000000004

if price == 0.3:
    charge_card()  # NEVER RUNS! 💥

# --- ✅ SENIOR FIX (Exact Decimal / Cents) ---
from decimal import Decimal

price = Decimal('0.1') + Decimal('0.2')
print(price == Decimal('0.3'))
# -> True ⚡ (100% Exact)
