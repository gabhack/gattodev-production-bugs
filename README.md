# ⚡ GattoDev — Billion-Dollar Production Bugs & Cybersecurity Labs

Official open-source companion repository for the **[@gattodev](https://www.youtube.com/@gattodev/videos)** widescreen engineering & cybersecurity deep dives.

Every script in [`labs/`](./labs/) is **100% standalone Python standard library** — clone and run in 5 seconds to see how innocent code breaks in production and how Senior Engineers fix it.

---

## 🎁 Free 2027 Engineering Packs, Tools & Pro Kits

| Resource | What's Inside | Link |
| :--- | :--- | :--- |
| **🎁 FREE 2027 48-Hack Multi-Cloud & AWS FinOps PDF Kit (`$0`)** | 4-Page Visual PDF: 48 Exam & Production Hacks + 7 AWS/LLM FinOps Cost Fixes (Instant Download) | **[Get the Free 2027 PDF Kit →](https://gabrielnino.com/free-kit/)** |
| **🆓 FREE Senior SQL & Bug Starter Pack (`$0` PWYW)** | 5 High-Res Architecture Blueprints + SQL Cheat Sheet + 5 Focus MP3s on Gumroad | **[Download Free (`$0`) →](https://gabbler407.gumroad.com/l/muyuv?price=0&wanted=true)** |
| **⚡ 50 Production Bugs & SQL Disasters Deck (`$2.99` One-Time)** | 17-Page Illustrated Post-Mortem Deck + 2-Page PR Security Checklist + **All 30 Runnable Exploit/Fix Scripts** | **[Unlock for `$2.99` →](https://gabbler407.gumroad.com/l/gattodev-bugs)** |
| **🧩 AWS FinOps Guard — VS Code / Cursor Extension (`v1.1.2` `.vsix` · Pro `$7`)** | Audit AWS JSON snapshots & LLM token waste locally in 1 click (Zero cloud creds sent) | **[Download `v1.1.2` `.vsix` →](https://github.com/gabhack/aws-finops-guard/releases/latest)** · **[Pro `$7` →](https://gabbler407.gumroad.com/l/aws-finops-guard-pro)** |
| **🔎 48h Async AWS & LLM FinOps Audit (`$99` Flat)** | Done-for-you senior architect cost review + PR-ready Terraform savings roadmap in 48 hours | **[Audit Details →](https://gabrielnino.com/finops-audit/)** · **[Book `$99` →](https://gabbler407.gumroad.com/l/aws-finops-audit-99)** |
| **🛠️ 100 Free AWS & LLM FinOps Calculators** | Browser-only cost estimators (Bedrock, GPU, Kafka/MSK, NAT GW, EBS gp3, Lambda) — zero signup | **[Open 100 Free Calculators →](https://gabrielnino.com/aws-cloud-tools/)** |
| **🧪 Free Multi-Cloud & AI Cert Simulator (`4,220` Qs · Pro `$3.99`)** | Interactive study mode & 69+ study guides for AWS, Azure, GCP, FinOps & Security exams | **[Launch Free Simulator →](https://gabrielnino.com/cloudcert-lab/)** · **[Pro Vault `$3.99` →](https://gabbler407.gumroad.com/l/cloudcert-lab-pro)** |
| **📘 Production MCP Servers & AI Agents Handbook (Amazon KDP)** | Complete Python FastMCP, Auth, Guardrails & Production Deployment Reference (Paperback & Kindle) | **[View on Amazon →](https://www.amazon.com/dp/B0HVHRX4YP)** |
| **📕 30-Blueprint Senior System Design Playbook (`$4.99`)** | Complete Distributed Systems, Caching, Sharding & AppSec Reference (or [Code & Chill Pro Bundle `$4.99`](https://gabbler407.gumroad.com/l/vwfhp)) | **[Unlock Playbook `$4.99` →](https://gabbler407.gumroad.com/l/yhfgla)** |

---

## 🎬 Watch the Full Widescreen Deep Dives on YouTube (`@gattodev`)

1. 🔥 **[How 1 Line of Chat Text Nearly Broke the Entire Internet (Log4Shell Explained)](https://youtu.be/yg2BnF44S_k)**
2. 🕵️‍♂️ **[How a 500ms Delay Exposed the Scariest Linux Backdoor in History (XZ Utils)](https://youtu.be/ncZUqxJfo8Y)**
3. ⚡ **[How Discord Scaled to Trillions of Messages Without Servers Exploding (System Design)](https://youtu.be/UYXRN1ggmOA)**
4. 💻 **[7 Innocent Lines of Code Hackers Use to Steal Databases (And How Seniors Fix Them)](https://youtu.be/G6vWRhaaaWk)**
5. 💥 **[Can You Spot All 15 Billion-Dollar Software Disasters? (Interactive Quiz)](https://youtu.be/_XhdqgGqTSc)**

---

## 🚀 Quickstart (Zero Dependencies)

```bash
git clone https://github.com/gabhack/gattodev-production-bugs.git
cd gattodev-production-bugs
python3 labs/00_timing_attack_vs_constant_time.py
```

### The 60-Second Senior Pull-Request Security Checklist
1. **Input vs. Code:** Zero raw SQL/shell/template interpolation (`ORDER BY` uses explicit allowlist dictionaries, never f-strings).
2. **Object AuthZ (`IDOR`):** Every database `WHERE` clause scopes by authenticated `org_id` / `user_id` (or PostgreSQL RLS).
3. **Concurrency (`TOCTOU`):** Balances, coupons, and quotas use atomic `UPDATE ... WHERE balance >= $1 RETURNING ...` + `Idempotency-Key`.
4. **Egress & `SSRF`:** Block `127.0.0.0/8`, `10.0.0.0/8`, `169.254.169.254` at socket connect level + enforce cloud `IMDSv2`.
5. **AI Tool Calls:** Treat all LLM outputs as untrusted user input behind deterministic backend policy limits.

---

## Built by Gabriel Niño · Ecosystem & Services
- **Main Hub (42 KDP Books, Blog & Open-Source Tools):** [gabrielnino.com](https://gabrielnino.com/)
- **48h Async AWS & LLM FinOps Audit (`$99`):** [gabrielnino.com/finops-audit](https://gabrielnino.com/finops-audit/) ([Direct Checkout →](https://gabbler407.gumroad.com/l/aws-finops-audit-99))
- **Live AI & MCP Engineering Workshops:** [gabrielnino.com/taller-ia](https://gabrielnino.com/taller-ia/)
- **Custom MCP & Cloud Architecture Sprints:** [gabrielnino.com/sprints](https://gabrielnino.com/sprints/)

⭐ **Star this repo** and **[Subscribe to @gattodev on YouTube](https://www.youtube.com/@gattodev?sub_confirmation=1)** for weekly 60FPS & widescreen cybersecurity and system design breakdowns!
