# How Netflix Streams to 250M Users Without Crashing 🌍 | Edge CDNs Explained (Code & Chill #03)
# Senior Rule: The fastest network request is the one that stays in your neighborhood.

# --- ❌ CENTRAL CLOUD — Melting Bandwidth ---
Client (Bogota) ---> AWS us-east-1
# Distance: 4,000 km
# 250M concurrent streams = CRASH 💥
# Latency: 180ms + buffering

# --- ✅ ISP EDGE APPLIANCE — Local Hit ---
Nightly Pre-Fill (3:00 AM):
AWS S3 ---> Local ISP OpenConnect Box

When You Press Play:
Client ---> Local ISP Box (4ms) ⚡
