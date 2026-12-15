from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPS = ROOT / "04-operations"


def test_regulatory_matrix_separates_regime_specific_triggers_and_deadlines():
    en = (OPS / "nis2-dora-gdpr-reporting-matrix_en.md").read_text(encoding="utf-8")
    fr = (OPS / "nis2-dora-gdpr-reporting-matrix_fr.md").read_text(encoding="utf-8")
    for term in ("24 hours after awareness", "4 hours after classification", "no later than 24 hours after awareness", "72 hours after controller awareness"):
        assert term.lower() in en.lower()
    for term in ("24 h après la prise de connaissance", "4 h suivant la classification", "72 h suivant la notification initiale"):
        assert term in fr


def test_supplier_workflow_preserves_distinct_supplier_and_entity_timestamps():
    en = (OPS / "supplier-incident-notification_en.md").read_text(encoding="utf-8")
    fr = (OPS / "supplier-incident-notification_fr.md").read_text(encoding="utf-8")
    for term in ("supplier awareness time", "notice dispatch time", "organisation receipt time", "contractual notification"):
        assert term in en
    for term in ("prise de connaissance du fournisseur", "réception par l'organisation", "délais contractuels"):
        assert term in fr


def test_incident_timeline_template_records_all_regulatory_triggers():
    en = (OPS / "incident-timeline-record_en.md").read_text(encoding="utf-8")
    fr = (OPS / "incident-timeline-record_fr.md").read_text(encoding="utf-8")
    for term in ("NIS2 significant-incident decision", "DORA major-incident classification", "Controller awareness of personal data breach"):
        assert term in en
    for term in ("Décision sur le caractère significatif NIS2", "Classification DORA en incident majeur", "Prise de connaissance d'une violation"):
        assert term in fr
