from app.services import settings as svc


def test_get_idempotent(session):
    first = svc.get_settings(session)
    second = svc.get_settings(session)
    assert first.id == second.id
    assert isinstance(first.disappear_seconds, int)
    assert isinstance(first.opacity_pct, int)


def test_update(session):
    svc.update_settings(session, disappear_seconds=120, opacity_pct=70)
    row = svc.get_settings(session)
    assert row.disappear_seconds == 120
    assert row.opacity_pct == 70
