[Lire en Français](metrics-dashboard_fr.md) | English Version

# SOC Metrics Dashboard

## Purpose and measurement status
These measures support operational review; they do not, by themselves, prove that a SOC is effective. Targets below are illustrative internal service objectives, not statutory deadlines or measured results. Record the measurement period, alert population, source systems, clock quality and exclusions for every report.

## 1. Mean Time to Detect (MTTD)
- **Illustrative target:** Less than 15 minutes for the defined critical-alert population.
- **Definition:** Time from the best-supported event-occurrence timestamp to the first actionable detection/alert timestamp.
- **Measurement controls:** Validate source clock synchronisation and ingestion delay. Report median and 90th/95th percentile as well as mean; identify events with missing or unreliable timestamps rather than silently excluding them.

## 2. Response and containment time
Report these as separate measures:
- **Time to first response:** From actionable alert creation to the first recorded analyst or incident-team action.
- **Time to containment:** From actionable alert creation to verified containment of the affected asset, identity or activity.
- **Illustrative internal target:** Less than one hour for the defined critical-alert population, where operationally appropriate.
- Do not define containment as an automatic firewall block. The Lab 3 SOAR YAML is a reference workflow specification; it is not an implemented production integration. Record the actual containment action, authority, verification and timestamp.

## 3. False-positive rate
- **Definition:** Alerts reviewed and closed as false positives divided by all alerts reviewed in the same defined population and period.
- **Controls:** State the denominator, deduplicate correlated alerts and distinguish false positives from benign true positives, duplicates and unresolved alerts. Do not report a rate until an accountable analyst has classified the alerts.

## 4. Regulatory reporting timeliness
Track separate applicability decisions, legal triggers, deadlines and outcomes:
- **NIS2:** Early warning and subsequent reporting stages only where the entity and incident fall within scope and the incident is significant.
- **DORA:** Initial, intermediate and final reporting stages only for a DORA-covered financial entity and a reportable ICT-related incident.
- **GDPR Article 33:** Notification only where a personal data breach is likely to result in a risk to individuals; where required, without undue delay and, where feasible, within 72 hours after controller awareness.

Report legal compliance separately from internal escalation and service-level targets. A missed internal target is not automatically a missed statutory deadline, and vice versa.

## Current evidence status
The repository defines metric concepts and illustrative targets. It does not publish measured production baselines or claim a verified MTTD, containment time, false-positive rate or regulatory reporting performance. Populate the dashboard only from retained, reproducible incident and workflow records.
