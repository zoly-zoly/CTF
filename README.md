# 🛡️ Provincial Cybersecurity CTF Suite

**Created & Architected by: Zoly**  
**Difficulty Calibration:** Easy to Medium  
**Infrastructure Model:** 100% Zero-Infrastructure / GitHub-Downloadable (Offline & Static-First)

---

## 🎯 Overview

The **Provincial Cybersecurity CTF Suite** is a professional, fully self-contained Capture The Flag (CTF) competition repository engineered for solo competitors, university training groups, and regional cybersecurity certification rounds. 

Designed around a **zero-infrastructure philosophy**, this repository requires **no Docker containers, cloud VMs, or remote servers**. Competitors simply clone the repository locally and inspect, debug, and exploit challenge artifacts using standard offline security tooling.

---

## 📂 Repository Architecture

```text
provincial_ctf/
├── portal/
│   └── index.html          # Interactive submission portal with instant TRUE/FALSE SHA-256 verification
├── flags_hashes.json       # Secure cryptographic salt/hash registry for validation
├── web/
│   ├── level_01/           # Transport header recon & server inspection
│   ├── level_02/           # IDOR & horizontal privilege escalation
│   ├── level_03/           # SQLite authentication bypass (SQLi)
│   ├── level_04/           # JWT parsing & secret brute-forcing
│   └── level_05/           # Path traversal & config file disclosure
├── crypto/
│   ├── level_01/           # Multi-layer encoding (URL, Hex, Base64)
│   ├── level_02/           # Single-byte XOR cipher analysis
│   ├── level_03/           # Repeating-key XOR (Vigenere)
│   ├── level_04/           # Weak RSA modulus factorization
│   └── level_05/           # AES-128-ECB block cipher manipulation
├── forensic/
│   ├── level_01/           # Advanced EXIF & metadata triage
│   ├── level_02/           # Appended archive carving (.png + .zip)
│   ├── level_03/           # Least Significant Bit (LSB) steganography
│   ├── level_04/           # High-volume multi-host PCAP triage (1,250+ packets)
│   └── level_05/           # Multi-hundred-line server access log correlation (520+ lines)
├── reverse/
│   ├── level_01/           # Stack-array XOR runtime decryption
│   ├── level_02/           # CLI serial checksum validation
│   ├── level_03/           # Rolling-key string comparison
│   ├── level_04/           # State-machine authentication flow
│   └── level_05/           # Conditional branch opcode patching
├── README.md               # Elite documentation & deployment guide
└── COMPETITION.md          # Official rules, pacing, & anti-rabbit-hole framework
```

---

## 🛠️ Recommended Tooling Matrix

Competitors should ensure their local analysis environment is equipped with the following standard offline tools:

| Track | Recommended Tools & Utilities |
| :--- | :--- |
| **Web** | Python 3.x, Burp Suite (Community / Professional), `ffuf`, Browser Developer Tools |
| **Crypto** | CyberChef, Python 3 (`gmpy2`, `pycryptodome`), `xortool`, `RsaCtfTool` |
| **Forensic** | `exiftool`, `binwalk`, `zsteg`, Wireshark, `tshark`, `grep`, `awk` |
| **Reverse** | Ghidra, IDA Free, GDB, `x64dbg`, `strings`, `ltrace` |

---

## 🚀 Quick Start & Deployment

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/provincial-ctf.git
cd provincial-ctf/Project/provincial_ctf
```

### 2. Launch the Submission Portal
Double-click `portal/index.html` or open it directly in any modern web browser. The portal provides an interactive dashboard where you can select any challenge level, input your discovered flag, and receive instant **TRUE / FALSE** validation backed by client-side SHA-256 hashing.

### 3. Tackle the Challenges
Navigate into any track directory (`web/`, `crypto/`, `forensic/`, or `reverse/`) and dive into `level_01` through `level_05`. 

---
*Architected and published for the global cybersecurity community by **Zoly**.*
