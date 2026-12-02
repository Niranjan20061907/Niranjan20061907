<div align="center">

<img src="assets/banner.svg" width="100%" alt="Niranjan K: cyber developer working across security engineering, AI and intelligent systems, and software research" />

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3200&pause=1600&color=00FF9C&center=true&vCenter=true&width=760&height=36&lines=Detecting+attacks+in+nginx+logs%2C+request+by+request;Hardening+Windows+endpoints+against+CIS+benchmarks;Benchmarking+RL+agents+against+analytical+baselines;Measure+first.+Claim+second." alt="Detecting attacks in nginx logs. Hardening Windows endpoints against CIS benchmarks. Benchmarking RL agents against analytical baselines." />

<a href="https://www.linkedin.com/in/niranjan-krishnarajarajan-768625332/"><img src="https://img.shields.io/badge/LinkedIn-Niranjan_K-0D1219?style=for-the-badge&logo=linkedin&logoColor=00D9FF&labelColor=080B10" alt="LinkedIn" /></a>
<a href="mailto:k.niranjan2006@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-0D1219?style=for-the-badge&logo=gmail&logoColor=00FF9C&labelColor=080B10" alt="Email" /></a>
<a href="https://github.com/Niranjan20061907?tab=repositories"><img src="https://img.shields.io/badge/Repositories-Browse-0D1219?style=for-the-badge&logo=github&logoColor=9D7CFF&labelColor=080B10" alt="Repositories" /></a>

</div>

## `$ whoami`

I'm a B.Tech Computer Science & Engineering student at **NIT Rourkela**. I build security tooling, machine-learning systems and numerical software, and I hold all three to the same standard: the code should be testable and the results reproducible. If a claim can't be measured, I don't make it.

- **OT Security & Industrial Networking intern, Rockwell Automation.** Built [WinHardener](https://github.com/Niranjan20061907/WinHardener), a CIS-benchmark compliance and hardening tool for air-gapped Windows endpoints.
- **Robotics Software Engineer, Team Tiburon.** NIT Rourkela's autonomous underwater vehicle team: ROS 2 nodes, control loops, sensor synchronisation.
- **Currently building** the ML stage of [ai-threat-detection](https://github.com/Niranjan20061907/ai-threat-detection) and a SafeLine WAF attack/defence [home lab](https://github.com/Niranjan20061907/cybersecurity-home-lab).

## Featured work

<a href="https://github.com/Niranjan20061907/ai-threat-detection"><img src="assets/featured/ai-threat-detection.svg" width="100%" alt="AI Web Threat Detection" /></a>

A real-time web attack detector built step by step over nginx access logs.
- Rule engine for SQLi, XSS, path traversal, command injection, Log4Shell, SSRF, CRLF injection, open redirects and scanners. Payloads are URL-decoded repeatedly first, so double-encoded attacks are caught too.
- 29 per-request features and 13 per-IP sliding-window features. The windows are Redis sorted sets and catch brute force, error storms and floods.
- **192 tests passing.** A hand-labelled log is the ground truth: every attack in the sample is caught, and normal traffic raises no false positives. Next: an autoencoder, random forest and isolation forest ensemble.

<a href="https://github.com/Niranjan20061907/WinHardener"><img src="assets/featured/WinHardener.svg" width="100%" alt="WinHardener" /></a>

CIS Microsoft Windows 11 Stand-alone Benchmark v5.0.0 auditing and remediation, built during my Rockwell Automation internship.
- **57 controls:** password policy (7), account lockout (4), user rights (2), system services (44). Each one is traceable to its CIS ID.
- Reads and applies policy through `secedit`, `net accounts`, `reg` and `sc.exe`. Admin/guest RBAC, JSON audit trail and PDF compliance reports.
- No CDNs and no network calls at runtime, so it is safe to run inside isolated OT/ICS networks.

<a href="https://github.com/Niranjan20061907/rl-derivative-hedging"><img src="assets/featured/rl-derivative-hedging.svg" width="100%" alt="QuantLab: RL Derivative Hedging" /></a>

A reproducible simulation and backtesting engine that evaluates PPO hedging policies against analytical delta hedging.
- Funded-portfolio ledger, a Gymnasium environment, seeded GBM paths and paired bootstrap confidence intervals. Validation and test seeds are kept strictly separate.
- 3 training seeds × 6 volatility/cost scenarios × 1,000 held-out paths. **60 tests, CI on GitHub Actions.** The optimised engine runs 1.59× faster, with a maximum difference of 4.3e-14 from the reference.
- **Reported as measured:** PPO did not beat daily delta hedging on terminal RMSE in any scenario. The write-up explains why.

## 01 — Security Engineering

<sub>THREAT DETECTION · LOG ANALYSIS · HARDENING &amp; COMPLIANCE · SECURE COMMUNICATION</sub>

| Project | What it does | Stack |
|---|---|---|
| [ai-threat-detection](https://github.com/Niranjan20061907/ai-threat-detection) | Signature and behavioural detection over nginx logs, with severity scoring | Python, Redis, pytest |
| [WinHardener](https://github.com/Niranjan20061907/WinHardener) | CIS Windows 11 audit and one-click remediation for OT endpoints | Python, Flask, Windows policy tooling |
| [cybersecurity-home-lab](https://github.com/Niranjan20061907/cybersecurity-home-lab) | Kali attacker vs. Ubuntu + DVWA behind a SafeLine WAF *(in progress)* | VMware Fusion, Linux |
| [linux-system-monitor](https://github.com/Niranjan20061907/linux-system-monitor) | CPU, memory and disk snapshots written to timestamped reports | Python, psutil |
| [robot_system_basics](https://github.com/Niranjan20061907/robot_system_basics) | Fernet-encrypted command channel over TCP, plus binary packet decoding | Python, cryptography |

## 02 — AI & Intelligent Systems

<sub>REINFORCEMENT LEARNING · ANOMALY DETECTION · NEURAL NETWORKS · LOCAL LLMs · COMPUTER VISION</sub>

| Project | What it does | Stack |
|---|---|---|
| [rl-derivative-hedging](https://github.com/Niranjan20061907/rl-derivative-hedging) | PPO hedging agents trained and benchmarked on identical held-out paths | PyTorch, Stable-Baselines3, Gymnasium |
| [cnn_digit_recognition](https://github.com/Niranjan20061907/cnn_digit_recognition) | Keras CNN trained on MNIST, plus a draw-and-predict desktop app | TensorFlow, Tkinter |
| [local-llm-lab](https://github.com/Niranjan20061907/local-llm-lab) | Running, streaming and timing Qwen3 8B locally through Ollama | Python, Ollama |
| [opencv-image-features](https://github.com/Niranjan20061907/opencv-image-features) | Grayscale, blur, Canny edge and contour pipeline | OpenCV, NumPy |

## 03 — Software & Research

<sub>COMPUTATIONAL MATHEMATICS · NUMERICAL MODELLING · ROBOTICS · FULL-STACK SYSTEMS</sub>

| Project | What it does | Stack |
|---|---|---|
| [rl-derivative-hedging](https://github.com/Niranjan20061907/rl-derivative-hedging) | Black–Scholes pricing and Greeks, Monte Carlo GBM paths, bootstrap uncertainty | NumPy, SciPy |
| [Order-flow-imbalances](https://github.com/Niranjan20061907/Order-flow-imbalances) | OFI features and baseline return/direction models on simulated order-book data | pandas, scikit-learn |
| [tib-ros2](https://github.com/Niranjan20061907/tib-ros2) | ROS 2 packages: P-control tracking, 10 Hz timers, camera/IMU sync, encrypted telemetry | ROS 2 Jazzy, Python |
| [Flowmint](https://github.com/Niranjan20061907/Flowmint) | Revenue-share NFTs with an off-chain API and a creator/investor dashboard | Solidity, FastAPI, Next.js |
| [neetcode-submissions](https://github.com/Niranjan20061907/neetcode-submissions) | Data structures and algorithms practice | C++ |

## Toolbox

```text
languages   Python · C++ · C · Java · JavaScript · TypeScript · Solidity · SQL
security    detection rules · log analysis · CIS hardening · Windows policy internals (secedit, reg, sc)
            Wireshark · Kali Linux · OT/ICS & air-gapped deployment
ai / ml     PyTorch · Stable-Baselines3 · Gymnasium · TensorFlow/Keras · scikit-learn · OpenCV · Ollama
numerics    NumPy · SciPy · pandas · Monte Carlo simulation · Black–Scholes · bootstrap inference
systems     Linux · ROS 2 · Redis · Flask · FastAPI · Next.js · Hardhat · Git · Docker
```

## Telemetry

<img src="assets/stats.svg" width="100%" alt="GitHub statistics: repositories, contributions, streaks and language mix" />
<img src="assets/activity.svg" width="100%" alt="Contribution activity over the last year" />

<sub>Self-hosted cards, rebuilt daily from public data by <a href=".github/workflows/refresh-stats.yml">refresh-stats</a>. No third-party stats service is involved.</sub>

<div align="center"><sub><code>// security · intelligence · research</code></sub></div>
