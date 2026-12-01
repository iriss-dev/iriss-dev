<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/iris-profile.png">
    <img src="assets/iris-morph.svg" width="960" alt="Iris, founder of StromStudios. Particles transform into an eclipse, a Gothic cathedral, the studio’s lightning bolt and a Koharu flower.">
  </picture>
</p>

<h1 align="center">Iris · <code>iriss-dev</code></h1>

<p align="center">
  <strong>Security assessment · Defensive engineering · Firmware &amp; robotics</strong>
</p>

<p align="center">
  <a href="#flagships">Flagships</a> ·
  <a href="#open-source">Open source</a> ·
  <a href="#engineering-notes">Engineering notes</a> ·
  <a href="#stack">Stack</a> ·
  <a href="#contact">Contact</a>
</p>

## About

I’m Iris, a developer and the founder of **StromStudios**. I assess networks, web apps and APIs within an authorized scope, then use my findings to build stronger controls. I also work on firmware, robotics and experiences for Roblox and Discord.

I use **Rust and C/C++** for work where timing and resource use matter, and **Python and TypeScript** for tooling, telemetry and services. I care about the failure cases people actually see: a tool running outside its scope, a report leaking a secret, or a service losing events during a restart.

## Flagships

### [StromStudios](https://www.roblox.com/communities/12708703/StromStudios-Official-Group#!/about)

I founded StromStudios in 2021. We build security software and multiplayer experiences, including Axis and Infinity Fusion Center. In our Roblox roleplay game Infinity Fusion Center, players explore a research facility, coordinate in the control room and run a reactor together.

[Play Infinity Fusion Center on Roblox](https://www.roblox.com/games/12310227355/Infinity-Fusion-Center-RP)

### [Axis](https://axis-bot.app/)

I build Axis, a security platform for Discord with member verification, raid defense, administrative safeguards and audit logs. It can contain destructive changes and roll back server state. It correlates activity through pseudonymous identity signals and uses signed records for auditing. Axis runs as a distributed cluster and is closed source.

[Service status](https://axis-bot.app/status)

### Nubi

<a href="https://discord.com/oauth2/authorize?client_id=1577131208951730189&amp;scope=bot%20applications.commands&amp;permissions=117760&amp;integration_type=0"><img src="assets/nubi/nubi-avatar.jpg" width="124" alt="Nubi’s avatar, a gothic anime illustration in plum and lilac"></a>

Nubi is my Discord bot for outfit discovery, creator alerts and community activities. Search for a look, subscribe a channel to creator updates or track your server XP. In Radio Umbral, members tune into a daily broadcast and solve its clues together to collect illustrated postcards.

[Add Nubi to Discord](https://discord.com/oauth2/authorize?client_id=1577131208951730189&scope=bot%20applications.commands&permissions=117760&integration_type=0)

## Open source

| Project | What I built | Design choice |
| --- | --- | --- |
| [**KHORA**](https://github.com/iriss-dev/khora) | Browser simulations, robotics planning tools and experimental RP2040 firmware. | An [engineering audit](https://github.com/iriss-dev/khora/blob/master/docs/ENGINEERING_AUDIT.md) separates simulation, firmware validation and physical measurements. |
| [**INMAP**](https://github.com/iriss-dev/INMAP) | Network and application assessment tooling with offline HTML/JSON reports, evidence preservation and Nmap comparisons. | Python tooling with a Rust core, explicit scope checks, and credential masking in reports. |
| [**BlackICE**](https://github.com/iriss-dev/blackice) | Ingress defense for Linux with a local dashboard and a [companion MCP integration](https://github.com/iriss-dev/blackice/tree/main/integrations/blackice-mcp). | Combines independent defensive signals and records decisions in a tamper-evident audit chain. |
| [**Koharu**](https://github.com/iriss-dev/koharu) | A bilingual Discord companion with anime, fashion, custom roles and a per-server economy. | Tests exercise command responses, translations and Discord’s component limits. Role payments can be refunded when Discord rejects the change. |
| [**ip-sentinel**](https://github.com/iriss-dev/ip-sentinel) | Offline IP classification for Node.js with IPv4 and IPv6 support. | In-memory prefix lookups and a [benchmark](https://github.com/iriss-dev/ip-sentinel#benchmarks) you can run locally. |
| [**envshield**](https://github.com/iriss-dev/envshield) | A pre-commit hook and CI check for secrets in Git changes. | Matches known credential formats before falling back to entropy checks. |
| [**draincord**](https://github.com/iriss-dev/draincord) | A log drain for Discord webhooks with batching and rate-limit handling. | Optional SQLite spooling keeps pending deliveries available after a restart. |

## Engineering notes

<p align="center">
  <img src="assets/iris-workbench.svg" width="960" alt="Engineering notes on assessment scope in INMAP, recovery in Axis and hardware validation in KHORA.">
</p>

- **Set the scope first.** I test systems I own or have explicit authorization to assess. INMAP enforces its declared scope and keeps sensitive values out of its report output.
- **Make findings useful.** I document impact, recommend concrete fixes and retest the controls. I want someone reading the evidence to understand why a decision was made.
- **Plan for interruptions.** I check what happens when a webhook is throttled, Discord rejects a purchase or a service restarts with work still pending.
- **State the limits.** In KHORA, browser results, compiled firmware and bench measurements each support different claims. The audit records what each test covers and what still needs physical validation.

<details>
<summary><strong>Security and systems areas</strong></summary>

- **Network, web and API assessment** · Configuration and exposure reviews, authentication and authorization, session handling, evidence collection and remediation.
- **Defensive engineering** · Linux ingress, audit logs, local telemetry, applied cryptography and detection mapped to MITRE ATT&CK.
- **Binary triage and forensics** · ELF/PE inspection, static analysis, packet captures and local event timelines.
- **Embedded and robotics** · Rust and C/C++, real-time control, RP2040, firmware boundaries and communication over CAN, SPI and I²C.

</details>

## Stack

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/iris-stack.png">
    <img src="assets/iris-stack-motion.svg" width="960" alt="Iris’s language map highlights systems, security, web services, and Roblox and Discord projects.">
  </picture>
</p>

| Where I use it | Languages | Tools and platforms |
| --- | --- | --- |
| Systems and firmware | `Rust` · `C` · `C++` · `x86-64 assembly` | RP2040, ARM Cortex-M, STM32, ESP32, FreeRTOS, LLVM/Clang, CAN/SPI/I²C |
| Security and automation | `Python` · `Bash` · `SQL` | Linux, nftables, eBPF, seccomp, Nmap, Wireshark, Scapy, Burp Suite, Ghidra, Suricata |
| Services and web | `TypeScript` · `JavaScript` | Node.js, SQLite WAL, Docker, GitHub Actions, Cloudflare Zero Trust, MCP, HTML/CSS |
| Games and communities | `Luau` · `JavaScript` | Roblox Studio, Discord Components V2, AniList |

## Research directions

- **Embedded control and spatial computing** · Exploring robot kinematics, ultrasound simulation and the boundary between MCP planning and real-time firmware in KHORA.
- **Linux ingress defense** · Working with local telemetry, verification of defensive controls, and audit evidence in BlackICE and related tooling.
- **Discord community tools** · Building multilingual search, role customization and testable interactions in Koharu.

## Contact

[Proton Mail](mailto:iriss.smith08@proton.me) · [X / @irissmth1](https://x.com/irissmth1) · [GitHub / @iriss-dev](https://github.com/iriss-dev)

### Responsible disclosure

If you find a security issue in one of my open-source projects, email me with a short description and evidence from a local test setup. Keep real credentials and private targets out of the report.

```text
PGP fingerprint  4E9A B02F 8C3D 1A7E 99DF  7B1C 52E0 3F4A 89D1 67E4
```
