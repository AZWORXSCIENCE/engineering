![AZWORX SCIENCE — engineering repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/engineering/header.svg)

# engineering
Ilmu rekayasa

**Draft-active · Applied & Advanced Sciences** — General engineering principles and modeling. Core [1.2.0](https://github.com/AZWORXSCIENCE/core/tree/538f9dc36969837593076d0c4921b22f181a10e8) pinned. Founder provided Gemini research; ChatGPT performed engineering integration. All content is an educational draft, L0 / NOASSERTION. No scientific certification, release, blanket license grant or hazardous real-world procedures. Human scientific and rights reviews remain pending.

## Mission 08 — six concept packages

- [statics](concepts/statics/theory.md) · `engineering.fundamentals.statics` · [Bahasa Indonesia](concepts/statics/learn.id.md)
- [dynamics](concepts/dynamics/theory.md) · `engineering.fundamentals.dynamics` · [Bahasa Indonesia](concepts/dynamics/learn.id.md)
- [stress strain](concepts/stress-strain/theory.md) · `engineering.fundamentals.stress-strain` · [Bahasa Indonesia](concepts/stress-strain/learn.id.md)
- [thermodynamics](concepts/thermodynamics/theory.md) · `engineering.fundamentals.thermodynamics` · [Bahasa Indonesia](concepts/thermodynamics/learn.id.md)
- [system modeling](concepts/system-modeling/theory.md) · `engineering.fundamentals.system-modeling` · [Bahasa Indonesia](concepts/system-modeling/learn.id.md)
- [optimization](concepts/optimization/theory.md) · `engineering.fundamentals.optimization` · [Bahasa Indonesia](concepts/optimization/learn.id.md)

## Reproduce engineering checks

With Core checked out at the pinned revision:

```sh
python path/to/core/validator.py concepts/*/concept.json
python -I -B tests/run_cases.py .
```

[Mission plan](MISSION_08_PLAN.md) · [Research summary](RESEARCH_SUMMARY.md) · [Integration evidence](evidence/mission-08-integration.json) · [Source registry](SOURCE_REGISTRY.json) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md).

[Organization registry](https://github.com/AZWORXSCIENCE/science/blob/main/registry/repositories.json) · [Governance V2.1](https://github.com/AZWORXSCIENCE/science/blob/main/decisions/0002-governance-v2.1.md) · [Multi-license policy](https://github.com/AZWORXSCIENCE/science/blob/main/LICENSING.md). Existing Atlas branding preserved.
