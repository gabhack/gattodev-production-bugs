#!/usr/bin/env python3
"""
GattoDev AppSec Lab #00 — Secret Comparison Timing Side-Channel vs hmac.compare_digest()
Run: python3 labs/00_timing_attack_vs_constant_time.py
"""
import hmac
import statistics
import time

SECRET = "gd_live_9f8e7d6c5b4a3210_super_secret_webhook_sig"

def insecure_verify(candidate: str) -> bool:
    return candidate == SECRET  # Vulnerable: short-circuits on first mismatched byte!

def senior_verify(candidate: str) -> bool:
    return hmac.compare_digest(candidate.encode(), SECRET.encode())

if __name__ == "__main__":
    wrong_early = "X" + SECRET[1:]
    wrong_late = SECRET[:-1] + "X"
    t_early = [time.perf_counter_ns() for _ in range(1)]
    d1, d2 = [], []
    for _ in range(40000):
        t0 = time.perf_counter_ns(); insecure_verify(wrong_early); d1.append(time.perf_counter_ns() - t0)
        t0 = time.perf_counter_ns(); insecure_verify(wrong_late);  d2.append(time.perf_counter_ns() - t0)
    print(f"[VULNERABLE ==] First-byte mismatch median: {statistics.median(d1)}ns | Last-byte mismatch: {statistics.median(d2)}ns")
    print("✓ Senior Fix: Always use hmac.compare_digest(a, b) for tokens, webhooks, and API keys!")
