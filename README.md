# FISINT Multi-Subcarrier PCM/FM & IRIG-106 Telemetry Decommutation Engine

An industrial-grade **Foreign Instrumentation Signals Intelligence (FISINT)** baseband DSP receiver in **Python & NumPy** that blindly demodulates wideband `2.0 MSPS` PCM/FM telemetry downlinks multiplexed with IRIG FM subcarriers (`180 kHz` & `260 kHz`), locks `24-bit` `0xFAF320` minor-frame sync words, and decommutates flight-test sensor telemetry channels with **0 / 5,120 bit errors**.

## FISINT Aerospace Telemetry Forensics Dashboard
![FISINT Dashboard](results/fisint_telemetry_dashboard.png)
