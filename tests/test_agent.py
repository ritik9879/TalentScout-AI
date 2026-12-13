from agent import Narrative


def test_narrative_fallback():
    result = Narrative(
        summary="Analysis based on available postings.",
        suggested_title="Software Engineer"
    )

    assert result.outlook == "Undetermined"
    assert result.reason.strip()


def test_narrative_empty_results():
    result = Narrative(
        summary="No relevant postings were verified.",
        suggested_title="Software Engineer"
    )

    assert result.outlook == "Undetermined"
    assert result.suggested_title == "Software Engineer"
