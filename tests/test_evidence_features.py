"""Recognition-signal values in the evidence table: three-valued cells, and the derived binding field is never a signal."""

from src.analyse.build_aggregates import RECOGNITION_SIGNALS


def test_recognition_signal_values_and_binding_is_not_a_signal(pipeline_outputs):
    for r in pipeline_outputs.table("evidence_features_by_platform"):
        assert "binding_publication_decision" not in RECOGNITION_SIGNALS
        for signal in RECOGNITION_SIGNALS:
            assert r[signal] in ("true", "false", "unknown", ""), (r["row_id"], signal, r[signal])
