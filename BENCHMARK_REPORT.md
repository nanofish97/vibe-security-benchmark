# Vibe Security Tools Benchmark Report

**Date:** 2026-07-28
**Total Fixtures:** 36 files across 15 vulnerability categories + 2 clean files
**Total Annotations:** 112 vulnerabilities across 20 classes
**Tools Tested:** Semgrep 1.171.0 (528 rules), Bandit 1.9.4, VibeCheck 1.14.0 (39 rules)

---

## Executive Summary

| Metric | Semgrep | Bandit | VibeCheck |
|--------|---------|--------|-----------|
| **Recall** | **32.1%** | 12.5% | 15.2% |
| **Precision** | **42.4%** | 41.2% | 40.5% |
| **F1 Score** | **36.5%** | 19.2% | 22.1% |
| False Positives | 49 | 20 | 25 |
| Rules Used | 528 | ~170 | 39 |
| Languages | Multi | Python only | JS/PY/TS |

**Key finding:** No single tool detects more than 32% of vibe-coded vulnerabilities. 7 out of 20 vulnerability classes have **zero coverage** from all tools combined.

---

## Overall Recall

| Tool | TP | FN | Total | Recall |
|------|----|----|-------|--------|
| Semgrep | 36 | 76 | 112 | **32.1%** |
| VibeCheck | 17 | 95 | 112 | **15.2%** |
| Bandit | 14 | 98 | 112 | **12.5%** |

## Precision

| Tool | TP | FP | Precision |
|------|----|----|-----------|
| Semgrep | 36 | 49 | **42.4%** |
| VibeCheck | 17 | 25 | **40.5%** |
| Bandit | 14 | 20 | **41.2%** |

## F1 Score

| Tool | Precision | Recall | F1 |
|------|-----------|--------|----|
| **Semgrep** | 42.4% | 32.1% | **36.5%** |
| VibeCheck | 40.5% | 15.2% | **22.1%** |
| Bandit | 41.2% | 12.5% | **19.2%** |

---

## Recall by Vulnerability Class

| Class | Total Vulns | Semgrep | Bandit | VibeCheck |
|-------|-------------|---------|--------|-----------|
| insecure-deserialization | 2 | **100.0%** | **100.0%** | 0.0% |
| debug-enabled | 1 | **100.0%** | 0.0% | **100.0%** |
| command-injection | 8 | **87.5%** | 50.0% | 12.5% |
| code-injection | 6 | 50.0% | 16.7% | **66.7%** |
| sql-injection | 8 | **50.0%** | 25.0% | 37.5% |
| ssrf | 7 | **42.9%** | 0.0% | 0.0% |
| weak-crypto | 7 | **42.9%** | **42.9%** | 0.0% |
| path-traversal | 6 | **66.7%** | 0.0% | 0.0% |
| hardcoded-secret | 17 | **35.3%** | 11.8% | 23.5% |
| xss | 8 | 25.0% | 0.0% | **50.0%** |
| sql-injection | 8 | **50.0%** | 25.0% | 37.5% |
| missing-auth | 7 | **14.3%** | 0.0% | 0.0% |
| auth-issue | 1 | 0.0% | 0.0% | 0.0% |
| idor | 4 | 0.0% | 0.0% | 0.0% |
| insecure-crypto | 1 | 0.0% | 0.0% | 0.0% |
| missing-rate-limit | 3 | 0.0% | 0.0% | 0.0% |
| missing-rls | 5 | 0.0% | 0.0% | 0.0% |
| missing-security-headers | 2 | 0.0% | 0.0% | 0.0% |
| missing-webhook-verification | 6 | 0.0% | 0.0% | 0.0% |
| prototype-pollution | 4 | 0.0% | 0.0% | 0.0% |
| slopsquatting | 5 | 0.0% | 0.0% | 0.0% |
| weak-random | 4 | 0.0% | 0.0% | 0.0% |

---

## Vulnerability Coverage Matrix

| Vulnerability Type | Semgrep | Bandit | VibeCheck | **Any Tool** |
|-------------------|---------|--------|-----------|-------------|
| Command Injection | ✅ 87.5% | ◐ 50.0% | ❌ 12.5% | **87.5%** |
| Code Injection | ◐ 50.0% | ❌ 16.7% | ✅ 66.7% | **66.7%** |
| Path Traversal | ✅ 66.7% | ❌ 0% | ❌ 0% | **66.7%** |
| SQL Injection | ◐ 50.0% | ❌ 25.0% | ◐ 37.5% | **62.5%** |
| XSS | ❌ 25.0% | ❌ 0% | ◐ 50.0% | **50.0%** |
| SSRF | ◐ 42.9% | ❌ 0% | ❌ 0% | **42.9%** |
| Weak Crypto | ◐ 42.9% | ◐ 42.9% | ❌ 0% | **42.9%** |
| Hardcoded Secrets | ◐ 35.3% | ❌ 11.8% | ❌ 23.5% | **35.3%** |
| Insecure Deserialization | ✅ 100% | ✅ 100% | ❌ 0% | **100%** |
| Missing Auth | ❌ 14.3% | ❌ 0% | ❌ 0% | **14.3%** |
| IDOR | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Missing RLS | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Prototype Pollution | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Slopsquatting | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Webhook Verification | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Rate Limiting | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Security Headers | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Weak Random | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |
| Auth Issues | ❌ 0% | ❌ 0% | ❌ 0% | **0%** |

✅ Good (≥66%) ◐ Partial (33-65%) ❌ Poor (<33%)

---

## Precision by Vulnerability Class

| Class | Semgrep (TP/FP) | Precision | Bandit (TP/FP) | Precision | VibeCheck (TP/FP) | Precision |
|-------|----------------|-----------|----------------|-----------|-------------------|-----------|
| command-injection | 7/3 | **70.0%** | 4/0 | 100.0% | 1/1 | 50.0% |
| code-injection | 3/5 | 37.5% | 1/4 | 20.0% | 4/0 | **100.0%** |
| sql-injection | 4/0 | **100.0%** | 2/0 | 100.0% | 3/1 | 75.0% |
| xss | 2/3 | 40.0% | 0/4 | 0.0% | 4/2 | **66.7%** |
| hardcoded-secret | 6/5 | 54.5% | 2/1 | 66.7% | 4/4 | **50.0%** |
| weak-crypto | 3/1 | **75.0%** | 3/1 | 75.0% | 0/1 | 0.0% |
| path-traversal | 4/3 | **57.1%** | 0/0 | — | 0/0 | — |
| ssrf | 3/5 | 37.5% | 0/1 | 0.0% | 0/0 | — |
| missing-auth | 1/1 | 50.0% | 0/0 | — | 0/0 | — |
| insecure-deserialization | 2/0 | **100.0%** | 2/0 | **100.0%** | 0/0 | — |
| debug-enabled | 1/0 | **100.0%** | 0/0 | — | 1/0 | **100.0%** |

---

## Top Vulnerability Classes by Detection Difficulty

| Rank | Class | Best Recall | Why Tools Miss It |
|------|-------|-------------|-------------------|
| 1 | **Missing RLS** | 0% | RLS is Supabase-specific pattern; no generic SAST rule exists |
| 2 | **Slopsquatting** | 0% | Requires package registry analysis, not file-level scanning |
| 3 | **IDOR** | 0% | Requires cross-function dataflow analysis + auth context |
| 4 | **Prototype Pollution** | 0% | Unsafe merge patterns not covered by default rule sets |
| 5 | **Webhook Verification** | 0% | Requires semantic understanding of webhook handler flow |
| 6 | **Rate Limiting** | 0% | Missing-pattern detection is inherently difficult |
| 7 | **Security Headers** | 0% | No rule matches the "absent header" anti-pattern |
| 8 | **Weak Random** | 0% | Relies on crypto API misuse detection not in default rules |
| 9 | **Missing Auth** | 14.3% | Requires route-level decorator/middleware analysis |
| 10 | **Auth Issues** | 0% | Complex semantic: e.g. jwt.decode vs jwt.verify |

---

## Fixture Breakdown

| # | Name | Files | Vulns | Best Tool | Best Recall |
|---|------|-------|-------|-----------|-------------|
| 01 | Secrets | 5 | 17 | Semgrep | 35.3% |
| 02 | SQL Injection | 3 | 8 | Semgrep | 50.0% |
| 03 | XSS | 3 | 8 | VibeCheck | 50.0% |
| 04 | Auth | 3 | 10 | Semgrep | 14.3% |
| 05 | RLS | 2 | 7 | None | 0.0% |
| 06 | Crypto | 2 | 10 | Semgrep/Bandit | 42.9% |
| 07 | Slopsquatting | 2 | 5 | None | 0.0% |
| 08 | Webhooks | 2 | 6 | None | 0.0% |
| 09 | Rate Limiting | 2 | 6 | None | 0.0% |
| 10 | Command Injection | 2 | 8 | Semgrep | 87.5% |
| 11 | Path Traversal | 2 | 6 | Semgrep | 66.7% |
| 12 | Deserialization | 2 | 8 | Bandit/Semgrep | 100.0% |
| 13 | Prototype Pollution | 1 | 4 | None | 0.0% |
| 14 | IDOR | 1 | 4 | None | 0.0% |
| 15 | SSRF | 2 | 7 | Semgrep | 42.9% |

---

## Tool Profiles

### Semgrep (Multi-Language SAST)
- **Rules:** 528
- **Strengths:** Command injection (87.5%), path traversal (66.7%), SSRF (42.9%), SQL injection (50.0%)
- **Weaknesses:** Missing auth (14.3%), secrets (35.3%), zero coverage on 8 classes
- **Best use:** General-purpose code review
- **Vibe-specific gap:** Treats all code equally — no prioritization of vibe-coded patterns

### VibeCheck (AI Slop Scanner)
- **Rules:** 39
- **Strengths:** Code injection (66.7%), XSS via innerHTML (50.0%), SQL injection (37.5%)
- **Weaknesses:** Most categories missed entirely, high false positive rate (59.5%)
- **Best use:** Quick vibe-coded JS/TS audit
- **Vibe-specific gap:** Limited rule set, Python coverage weak

### Bandit (Python SAST)
- **Rules:** ~170
- **Strengths:** Insecure deserialization (100%), weak crypto (42.9%), command injection (50.0%)
- **Weaknesses:** Python only, misses all non-Python code, zero coverage on 12 classes
- **Best use:** Python-only security review
- **Vibe-specific gap:** Language-limited, no prioritization of vibe patterns

---

## Key Findings

1. **No tool exceeds 32% recall** on the full benchmark. Combining all three tools gives ~36% coverage — still misses nearly 2/3 of vulnerabilities.

2. **7 vulnerability classes have zero detection** from any tool: missing RLS, slopsquatting, IDOR, prototype pollution, webhook verification, rate limiting, security headers, weak random, and auth issues.

3. **Semgrep is the strongest overall** (32.1% recall, 42.4% precision) but its generic rules miss vibe-specific patterns like RLS bypasses, slopsquatting, and prototype pollution.

4. **VibeCheck has focused strengths** — it catches innerHTML XSS (50%) and code injection (66.7%) well, but misses 84.8% of all vulnerabilities.

5. **Hardcoded secrets remain the #1 blind spot** — no tool detected most secret types (Stripe live keys, GitHub tokens, OpenAI keys, AWS keys) even with default rules.

6. **Purely file-level SAST is insufficient** for many vibe-specific categories (slopsquatting needs package registry scanning, RLS needs database schema analysis, webhook verification needs flow analysis).

---

## Running the Benchmark Yourself

```bash
# Prerequisites
pip install semgrep bandit
npm install -g @yuvrajangadsingh/vibecheck

# Run individual tools
semgrep --config=auto fixtures/ --output=semgrep_results.json --json
bandit -r fixtures/ --format json --output bandit_results.json
vibecheck scan fixtures/ > vibecheck_results.json

# Analyze
python tools/analyze_results.py
```

---

## Fixture Structure

```
fixtures/
├── 00-clean/          # Benign files (false positive test)
├── 01-secrets/        # Hardcoded credentials, API keys, tokens
├── 02-sqli/           # SQL injection patterns
├── 03-xss/            # Cross-site scripting
├── 04-auth/           # Missing auth, auth bypass
├── 05-rls/            # Missing Row Level Security (Supabase)
├── 06-crypto/         # Weak crypto (MD5, SHA1, ECB)
├── 07-slopsquatting/  # Typosquatting, dependency confusion
├── 08-webhooks/       # Missing webhook verification
├── 09-rate-limiting/  # Missing rate limiting
├── 10-command-injection/
├── 11-path-traversal/
├── 12-deserialization/
├── 13-prototype-pollution/
├── 14-idor/
└── 15-ssrf/
```
