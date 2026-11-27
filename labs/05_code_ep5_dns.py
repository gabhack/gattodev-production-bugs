# What Happens in the 50ms After You Press ENTER on a URL? 🌐⚡ | DNS, TLS & QUIC (Code & Chill #05)
# Senior Rule: Every click orchestrates DNS, BGP routing, cryptography, and GPU layout in 50ms.

# --- ❌ WHAT BEGINNERS THINK ---
Browser --------> Server --------> Page
(Magic?)                           💥

# --- ✅ THE REAL 50ms PIPELINE ---
02ms: DNS Resolver -> 142.250.190.46
11ms: TCP + TLS 1.3 (1-RTT Handshake)
24ms: HTTP/3 QUIC Stream GET /
48ms: DOM + CSSOM -> Render Tree -> Paint ⚡
