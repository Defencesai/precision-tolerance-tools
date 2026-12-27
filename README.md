# precision-tolerance-tools

[![tests](https://github.com/Defencesai/precision-tolerance-tools/actions/workflows/tests.yml/badge.svg)](https://github.com/Defencesai/precision-tolerance-tools/actions/workflows/tests.yml) ![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0c7f7c) ![No dependencies](https://img.shields.io/badge/dependencies-none-0c7f7c) [![Apache 2.0](https://img.shields.io/badge/licence-Apache_2.0-0c7f7c)](LICENSE)

**Will the parts fit, and can you prove it?**

Two small tools for people who buy or make precision parts. They need no dependencies.

1. **Stack-up:** adds the tolerances of several parts and shows the smallest and largest gap.
2. **Conformance:** compares a measurement with its limits and says "cannot tell" when the gauge is not good enough to decide.

```bash
python example.py
```

```text
Worst case gap       -0.100 to 0.700 mm
Statistical gap      0.100 to 0.500 mm
Outside that range, normal parts    0.24%
Outside that range, uniform parts   7.99%
Plate measured 10.095, uncertainty 0.010: cannot tell
```

The numbers are made up, but the lesson is real. The usual statistical method assumes parts cluster around the middle. In this example, if they are spread evenly instead, about 8 assemblies in 100 fall outside its range, not fewer than 1. Small batches often give you no evidence of which case you have.

This is a first step towards two questions on our [manufacturing R&D page](https://defences.ai/industries/research):

- **Q1.1:** which stack-up method best predicts real fit for low-volume parts?
- **Q1.2:** how should measurement uncertainty be reported so buyers can judge for themselves?

We have not answered either one. That needs measured parts from partners.

## Limits

- One dimension only, with symmetric tolerances and independent parts.
- No geometric tolerancing, temperature or assembly force.
- It is a learning and checking aid. It does not replace a qualified engineer or an accredited laboratory.

**Please never post controlled, classified or customer drawings here.** Everything in this repository is public worldwide. Use made-up numbers.

Made by [Defences.ai](https://defences.ai). Licensed under Apache 2.0.

---

## Defences.ai Enterprise & Nexus Runtime

This repository is part of the **Defences.ai Open-Core Security Stack** ([github.com/Defencesai](https://github.com/Defencesai)) — 18 zero-dependency, Apache-2.0 security engines, benchmarks, and governance tools for autonomous AI.

- **Free & Open-Core:** Single-node libraries, CLI tools, and public benchmarks live here under Apache-2.0.
- **Defences.ai Enterprise & Nexus Runtime Pro:** Multi-agent fleet policy control, SOC2 / ISO-42001 / EU AI Act compliance packs, 250+ enterprise red-team probe packs, and managed SIEM/SOAR streaming.

**Website:** [https://defences.ai](https://defences.ai) · **Enterprise & Security Lab:** [info@defences.ai](mailto:info@defences.ai)
