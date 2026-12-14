def clean_status(status: str) -> str:
    cleaned = status.strip().lower()
    if not cleaned:
        return "unknown"
    if cleaned.startswith("fail"):
        return "fail"
    return "success"


def failure_rate(statuses: list[str]) -> float:
    if not statuses:
        return 0.0
    cleaned = [clean_status(s) for s in statuses]
    fails = cleaned.count("fail")
    return round(100 * fails / len(cleaned), 1)


def test_ai_code_checks() -> None:
    assert clean_status(" FAILED ") == "fail"
    assert clean_status("Success ") == "success"
    assert clean_status("") == "unknown"
    assert failure_rate([]) == 0.0
    assert failure_rate(["FAIL", " success", "Fail ", "success"]) == 50.0


if __name__ == "__main__":
    test_ai_code_checks()
    print("All AI code verification checks passed.")
