# Linux Self-Healing Automation Platform

## Overview
A Linux automation platform that monitors system health and performs automated remediation actions to improve reliability and reduce manual operational effort.

## Features
- CPU, memory, and disk usage monitoring
- Automatic service restart on failure
- Disk cleanup when threshold exceeds limits
- Log-based alerting and notifications
- Cron-based continuous monitoring

## Tech Stack
- Bash
- Python (optional extensions)
- Linux
- Cron

## How It Works
1. System metrics are checked at regular intervals
2. Threshold breaches trigger remediation actions
3. Actions are logged for auditing and troubleshooting

## Setup
```bash
chmod +x scripts/*.sh
crontab cron/cron_job.txt
