"""Verify that inline citations in a model answer match retrieved chunk IDs."""

import re

CITATION_PATTERN = re.compile(r"source:\s*([a-zA-Z0-9_\-]+)")


def extract_cited_ids(answer: str) -> set[str]:
    """Return all unique chunk IDs cited as [source: <id>, page <n>]."""
    return set(CITATION_PATTERN.findall(answer))


def verify_citations(answer: str, retrieved_ids: set[str]) -> tuple[bool, set[str], set[str]]:
    """Check that every cited ID exists in retrieved_ids.

    Returns:
        (is_valid, cited_ids, missing_ids)
    """
    cited_ids = extract_cited_ids(answer)
    missing_ids = cited_ids - retrieved_ids
    return (len(missing_ids) == 0, cited_ids, missing_ids)


if __name__ == "__main__":
    # Quick self-test with one valid answer and one answer containing a fake citation
    sample_retrieved = {
        "club_handbook_sample__p01__c04",
        "placement_rules_sample__p01__c01",
        "placement_rules_sample__p01__c02",
    }

    valid_answer = (
        "Cancellations made less than 48 hours before the event receive a 50% refund "
        "or a transfer to the next event [source: club_handbook_sample__p01__c04, page 1]."
    )
    ok, cited, missing = verify_citations(valid_answer, sample_retrieved)
    print(f"Valid check   -> ok={ok}, cited={sorted(cited)}, missing={sorted(missing)}")

    fake_answer = (
        "Late cancellations get a 90% refund [source: invented_policy__p09__c01, page 9]."
    )
    ok, cited, missing = verify_citations(fake_answer, sample_retrieved)
    print(f"Invalid check -> ok={ok}, cited={sorted(cited)}, missing={sorted(missing)}")
