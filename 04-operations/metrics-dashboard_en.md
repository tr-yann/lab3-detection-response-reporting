[🇫🇷 Lire en Français](metrics-dashboard_fr.md) | 🇬🇧 English Version

# Metrics Dashboard

To prove the SOC is effective, we must measure performance. We track four key metrics.

## 1. Mean Time to Detect (MTTD)
- **Target**: Less than 15 minutes for critical alerts.
- **Measurement**: The difference between the event timestamp and the alert timestamp in Wazuh.

## 2. Mean Time to Respond (MTTR)
- **Target**: Less than 1 hour for critical alerts.
- **Measurement**: The difference between the alert timestamp and the containment timestamp (when the automated playbook blocks the IP).

## 3. False Positive Rate
- **Target**: Less than 20 percent.
- **Measurement**: The number of alerts closed as false positives divided by the total number of alerts.

## 4. Regulatory Reporting Timeliness
- **NIS2 24h Early Warning**: Tracked as met or missed.
- **NIS2 72h Notification**: Tracked as met or missed.
- **GDPR 72h Breach Notification**: Tracked as met or missed.

