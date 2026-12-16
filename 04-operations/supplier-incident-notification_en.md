# Supplier and Processor Incident Notification Workflow

## Objective

Bring incidents originating at an MSP, SaaS provider, cloud provider, processor or other supplier into the organisation's incident command process early enough to support independent impact assessment and regulatory decisions.

## Required supplier contact record

Maintain, for each material supplier:
- 24/7 security incident contact and escalation route.
- Contractual notification period and the event that starts it.
- Required notification channel and minimum information.
- Service, systems, data, locations and customer populations supported.
- Subcontractors and material dependencies.
- Evidence preservation, cooperation and update obligations.
- Named internal service owner, procurement contact, Legal and security escalation.

## Notification handling

1. Receive and preserve the original supplier notice, headers, attachments and portal event history.
2. Record supplier awareness time, notice dispatch time, organisation receipt time and acknowledgement time separately.
3. Request the supplier's current incident facts: affected services, start and detection estimates, containment, data categories, jurisdictions, customers, subcontractors, indicators and next update.
4. Open or link an internal incident record. Do not treat the supplier's severity label as the organisation's regulatory classification.
5. Assess NIS2, DORA and GDPR independently using the organisation's own facts and legal triggers. A processor's GDPR notice to the controller is a separate event from the controller's Article 33 notification decision.
6. Escalate missed contractual deadlines, incomplete information or suspected material impact to the supplier owner, Legal, Compliance, DPO and incident commander.
7. Record each request, response, decision, report and acknowledgement with UTC timestamps.
8. Continue reassessment as supplier facts change. Preserve prior classifications and report versions.

## Control principle

Supplier contracts and notification SLAs improve detection and escalation. They do not automatically start, replace, extend or suspend statutory reporting periods, and they do not transfer the regulated entity's accountability. DORA permits reporting outsourcing in defined circumstances but leaves the financial entity responsible.

## Exercise scenarios

- Supplier detects an intrusion but delays customer notification.
- Processor reports possible personal data exposure before the controller can confirm scope.
- Cloud service outage affects a critical or important function.
- Supplier's first report understates impact; later evidence changes classification.
- Supplier misses a contractual notification deadline while a statutory deadline is running.

For each exercise, verify the timeline, ownership, escalation, evidence preservation and separate legal assessments.
