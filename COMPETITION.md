# 🏆 Official Competition Rules & Operational Framework

**Author & Creator:** Zoly  
**Event Scope:** Provincial Cybersecurity CTF (Easy-to-Medium Calibration)  
**Architecture:** Zero-Infrastructure / Offline-First / Standalone Artifacts

---

## 1. Competition Structure & Progression

The competition consists of **20 progressive challenges** spanning 4 core cybersecurity disciplines (5 levels per domain, scaling from accessible Easy to realistic Medium):

1. **Web Security (`web/level_01` – `level_05`):** Focuses on transport header recon, IDOR, SQL injection, JWT flaws, and path traversal vulnerabilities.
2. **Cryptography (`crypto/level_01` – `level_05`):** Focuses on multi-layer encodings, single and repeating-key XOR analysis, weak RSA moduli, and AES-ECB block manipulation.
3. **Digital Forensics (`forensic/level_01` – `level_05`):** Focuses on EXIF metadata triage, appended archive carving, LSB steganography, high-volume multi-host PCAP traffic filtering (1,250+ packets), and server access log correlation (520+ lines).
4. **Reverse Engineering (`reverse/level_01` – `level_05`):** Focuses on stack-array XOR decryption, CLI serial validation, rolling-key string checks, state-machine flows, and conditional branch patching.

---

## 2. Time Budgeting & Solo-Block Pacing Strategy

To maximize skill development and prevent burnout during training rounds, competitors are advised to structure their execution around strict time blocks:

- **Target Time per Challenge:** 15–25 minutes.
- **The 25-Minute Hard Stop Rule:** If a challenge yields no reproducible hypothesis or progress within 25 minutes, immediately halt execution, document the blocker, and pivot to another challenge or track. Protecting your overall momentum is critical.
- **Flag Format:** All flags strictly adhere to the standardized format `FLAG{track_level_hex}` (e.g., `FLAG{web_01_a1b2c3d4}`). Submit exact character strings without surrounding whitespace.

---

## 3. Submission Protocol & Flag Verification

- Competitors must use the offline-capable submission portal located at `portal/index.html`.
- Select your target track and level from the dropdown menu, input your candidate flag, and click **Submit Flag**.
- The portal performs instantaneous client-side SHA-256 hash validation against the secure salt registry (`flags_hashes.json`), providing unambiguous **TRUE** or **FALSE** feedback.

---
*Established under the official rules of Zoly's Cybersecurity Training Framework.*
