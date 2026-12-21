# FISINT Multi-Subcarrier PCM/FM & IRIG-106 Telemetry Decommutation Engine

An industrial-grade **Foreign Instrumentation Signals Intelligence (FISINT)** baseband DSP receiver in **Python & NumPy** that blindly demodulates wideband `2.0 MSPS` PCM/FM telemetry downlinks multiplexed with IRIG FM subcarriers (`180 kHz` & `260 kHz`), locks `24-bit` `0xFAF320` minor-frame sync words, and decommutates flight-test sensor telemetry channels with **0 / 5,120 bit errors**.

## FISINT Aerospace Telemetry Forensics Dashboard
![FISINT Dashboard](results/fisint_telemetry_dashboard.png)

---

## Author & License

- **Author:** Shahnawaz Khurram — Principal RF & DSP Engineer
- **Organization:** [Signal Research Lab](https://github.com/signalresearchlab-dotcom)
- **License:** MIT License (`Copyright (c) 2026 Shahnawaz Khurram — Signal Research Lab`)

## Consulting, Custom R&D & Collaboration

![Signal Research Lab — Consulting & Collaboration](https://raw.githubusercontent.com/signalresearchlab-dotcom/fisint-pcm-fm-telemetry-decommutator/main/SIGNAL_RESEARCH_LAB_SERVICES.png)
