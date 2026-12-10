<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Marek Sroka: automation engineer by trade, computer geek by heart" src="assets/header-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg">
  <img alt="10+ years in automation, 18k commits in the last year, 13+ AI agents in production, 99.1% reviewer agreement, 38-alarm golden set" src="assets/numbers-light.svg" width="100%">
</picture>

<p align="center">
<a href="https://mareksroka.com/"><img src="assets/icons/cv.svg" width="18" align="top"> <b>Interactive CV</b></a> &nbsp;·&nbsp; EN / PL, skill map, a link tuned to each job
</p>

I spent 10+ years making PLCs, robots and vision systems work in live plants: IKEA Industry, Hollister (FDA / ISO 13485),
Vetoquinol (GMP). Now I build the AI that sits on top of them: agents that do real work, guardrails that keep them
read-only, and evals that prove it.

<table>
<tr><th align="left">Industry OT/IT &amp; AI</th><th align="left">AI engineering</th></tr>
<tr valign="top"><td>

Siemens TIA Portal · Allen-Bradley Studio 5000 · Ignition<br>
PROFINET · EtherNet/IP · OPC UA · MQTT · IO-Link<br>
IEC 62443 zones and conduits · IT/OT DMZ · read-only by design<br>
Predictive maintenance · anomaly and RUL models · edge hardware sizing

</td><td>

LangGraph · Claude Agent SDK · MCP · multi-agent orchestration<br>
Langfuse · golden sets · human-feedback calibration<br>
Python · FastAPI · Celery · TypeScript · React<br>
Docker · Cloudflare · Prometheus · Grafana · Loki

</td></tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img alt="Plant layers from the field bus to the AI agent: data flows up, writes are blocked at the IEC 62443 DMZ" src="assets/stack-light.svg" width="100%">
</picture>

### <img src="assets/icons/bell.svg" width="20" height="20" align="top"> Open source

**[alarm-triage-agent](https://github.com/Galdabar/alarm-triage-agent)**: a machine alarm goes in, a checked maintenance
work order comes out. LangGraph with a retry loop and human approval, a deterministic guard the model cannot talk past,
and Langfuse experiments on a 38-alarm golden set.

| | prompt v1 | prompt v2 |
|---|---:|---:|
| Safety-critical alarms sent to a person (guard in code) | 100 % | **100 %** |
| Model right on the first try (failure mode) | 0 % | **100 %** |
| Retries per alarm | 1.00 | **0.03** |
| Latency p50 | 11.5 s | **6.4 s** |

**[erp-invoice-agent](https://github.com/Galdabar/erp-invoice-agent)**: a supplier invoice goes in (PDF, e-mail or scan),
a draft vendor bill in Odoo comes out. The model reads the document; a three-way match against the purchase order and
the goods receipt decides; a clerk approves on a small web page before anything is posted. Synthetic data, 93-document
golden set with acceptance thresholds.

| | agent | regex baseline |
|---|---:|---:|
| Problem invoices proposed as clean | **0 / 66** | 1 / 66 |
| Decisions right (post / hold / reject) | **93 / 93** | 67 / 93 |
| Header fields read right | **99.9 %** | 78.7 % |
| Cost per document | $0.0007 | $0 |

### Selected work

Code for these is private (client work or products); live ones are linked.

| Project | What it is |
|---|---|
| <img src="assets/icons/pulse.svg" width="18" height="18" align="top">&nbsp;**[Prevly](https://prevly.org)** | Machines that warn before they break: OPC UA / MQTT → Kafka → TimescaleDB → anomaly and remaining-life models. 0 writes to any machine, IEC 62443 SL-1. |
| <img src="assets/icons/check.svg" width="18" height="18" align="top">&nbsp;**Recenzent** | AI reviewer for everything my systems make. Calibrated on my own grades: agreement 15.8 % → 99.1 %, false alarms 96 → 0. |
| <img src="assets/icons/agent.svg" width="18" height="18" align="top">&nbsp;**Agent team** | 13+ Claude agents on schedules, autonomy levels A–C, anything risky waits in an approval hub. |
| <img src="assets/icons/pin.svg" width="18" height="18" align="top">&nbsp;**[Mapa Zleceń](https://mapazlecen.pl)** | 561k public-tender records on a map: who won the contract nearby. |
| <img src="assets/icons/robot.svg" width="18" height="18" align="top">&nbsp;**11-robot packaging line** | PLC + HMI for an automated packaging line in live production, +45 % cycle efficiency. |
| <img src="assets/icons/shield.svg" width="18" height="18" align="top">&nbsp;**Catheter line, Hollister** | Allen-Bradley + Cognex / Keyence vision + Ignition lot traceability, modernised in a running FDA plant. |

### Last 12 months

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <img alt="Commit heatmap of the last 365 days across private repos" src="assets/activity-light.svg" width="100%">
</picture>

<p>
<a href="https://mareksroka.com/"><img src="assets/icons/cv.svg" width="18" align="top"> Interactive CV</a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/marek-sroka"><img src="assets/icons/li.svg" width="18" align="top"> LinkedIn</a> &nbsp;·&nbsp;
<a href="https://prevly.org"><img src="assets/icons/pulse.svg" width="18" align="top"> Prevly</a> &nbsp;·&nbsp;
<a href="https://themslab.com"><img src="assets/icons/lab.svg" width="18" align="top"> MS LAB</a> &nbsp;·&nbsp;
<a href="https://mapazlecen.pl"><img src="assets/icons/pin.svg" width="18" align="top"> mapazlecen.pl</a>
</p>
