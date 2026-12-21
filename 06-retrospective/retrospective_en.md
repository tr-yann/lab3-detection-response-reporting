[Lire en Français](retrospective_fr.md) | English Version

# Retrospective: Lab 3

## What Worked Well
- **Regulatory Convergence Mapping:** The classification matrix made the overlapping requirements of NIS2, DORA, and GDPR very clear. It is the most valuable document for a SOC manager facing a real incident.
- **Practical templates:** The ANSSI, ACPR and CNIL-oriented templates provide structured starting points for translating technical findings into reporting inputs. They are not official forms or ready-to-submit filings; entity-specific legal and regulatory validation is required.
- **Automation:** The SOAR YAML documents a proposed decision flow; it does not automatically block threats in this lab. Automated containment would require tested integrations, approval gates, monitoring and rollback controls. No MTTR reduction is claimed.

## What I Would Do Differently
- **Testing the Flow:** I would run a tabletop exercise. I would present a simulated incident to the team and measure how long it takes them to classify it using the matrix and fill out the three reports.
- **Log Sources:** The current setup uses standard Linux logs. In a production financial environment, I would also integrate AWS CloudTrail and Microsoft Entra ID logs for broader coverage.

## Residual Risks
- The detection rules in this lab are basic. A production environment requires continuous threat hunting and tuning to reduce the false positive rate.
- The reporting templates are drafted but have not been reviewed by legal counsel or the DPO. In a real scenario, legal must sign off on all external communications.

## Next Steps
- Move beyond individual labs and consolidate the portfolio. Write an article summarizing how the three labs (Risk, Cloud Architecture, and SecOps) combine to form a complete cybersecurity strategy.

## Evidence and interpretation note

The report templates are structured starting points, not ready-to-submit regulatory filings. They require entity-specific legal review, competent-authority confirmation and evidence before use. The SOAR YAML is a reference workflow specification; it does not automatically block threats in the deployed lab. Do not claim an MTTR reduction without a measured baseline and repeatable exercise.
