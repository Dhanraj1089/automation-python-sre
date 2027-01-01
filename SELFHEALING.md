# SRE CPU Self-Healing Automation

## Overview

A Python-based SRE automation framework designed to detect sustained high CPU utilization, identify resource-intensive processes, collect diagnostic evidence, and perform controlled service recovery.

## Execution Flow

1. **CPU Monitoring** – Detect sustained host CPU utilization above 90%.
2. **Process Identification** – Identify top CPU-consuming processes and capture process details.
3. **Thread Dump** – Capture thread diagnostics where supported.
4. **Memory Dump** – Capture heap or process memory diagnostics as applicable.
5. **Safety Validation** – Verify process permissions, criticality, and restart eligibility.
6. **Service Restart** – Perform controlled restarts of approved services.
7. **Health Check** – Validate service availability and CPU recovery.
8. **Alerting** – Report detection, diagnostic collection, and remediation outcomes.

## Key Features

- Automated high CPU detection.
- Process-level resource monitoring.
- Diagnostic evidence collection.
- Protected process handling.
- Controlled service restart.
- Post-restart health validation.
- Incident logging and alerting.

## Objective

Reduce manual intervention during high CPU incidents, accelerate root cause investigation, and improve service reliability through safe, automated remediation.

## Technology

- Python
- psutil
- Linux / Windows process diagnostics
- systemd / Windows Service Control
- Python Logging