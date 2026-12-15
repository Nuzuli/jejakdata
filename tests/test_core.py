from jejakdata.core import (
    check_email,
    check_phone,
    check_username,
    mask_phone,
    normalize_phone,
)

OK_RESOLVER = lambda d: "1.2.3.4"


def boom(domain):
    raise OSError("no dns")


def test_email_known_domain_scores_high():
    r = check_email("budi.santoso@gmail.com", resolver=OK_RESOLVER)
    assert r.score == 100
    assert r.target == "bu***@gmail.com"


def test_email_invalid_format():
    assert check_email("bukan-email").score == 0


def test_email_disposable_domain_penalized():
    r = check_email("x@mailinator.com", resolver=OK_RESOLVER)
    assert r.score == 50


def test_email_unknown_domain_and_no_dns():
    r = check_email("x@domain-aneh.example", resolver=boom)
    assert r.score == 60


def test_email_indonesian_messages():
    r = check_email("bukan-email", lang="id")
    assert "tidak valid" in r.findings[0].message


def test_normalize_phone_variants():
    assert normalize_phone("0812-3456-7890") == "+6281234567890"
    assert normalize_phone("+62 812 3456 7890") == "+6281234567890"
    assert normalize_phone("6281234567890") == "+6281234567890"


def test_normalize_phone_rejects_landline_and_short():
    assert normalize_phone("0215551234") is None
    assert normalize_phone("08123") is None
    assert normalize_phone("hello") is None


def test_check_phone_operator_and_masking():
    r = check_phone("081234567890")
    assert r.details["operator"] == "Telkomsel"
    assert "345678" not in r.target
    assert r.score == 100


def test_check_phone_indosat():
    assert check_phone("085712345678").details["operator"] == "Indosat"


def test_mask_phone():
    assert mask_phone("+6281234567890") == "+6281***890"


def test_username_found_not_found_unverified():
    def fake(url):
        if "github" in url:
            return 200
        if "gitlab" in url:
            return 404
        return None
    r = check_username("budi", fetcher=fake)
    assert r.details["platforms"]["GitHub"] == "found"
    assert r.details["platforms"]["GitLab"] == "not_found"
    assert r.details["platforms"]["Instagram"] == "unverified"
    assert r.score == 92


def test_username_invalid():
    assert check_username("a b!").score == 0


def test_report_to_dict():
    d = check_phone("081234567890").to_dict()
    assert d["kind"] == "hp" and d["score"] == 100
