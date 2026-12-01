"""Tester for kursappen."""

import app


def test_roten_svarar_med_halsning_och_version():
    halsning, version = app.las_miljo({})
    status, content_type, kropp = app.bygg_svar("/", halsning, version)
    assert status == 200
    assert "json" in content_type
    assert b'"halsning": "hej"' in kropp
    assert b'"version": "0.1.0"' in kropp


def test_halsa_svarar_ok():
    status, content_type, kropp = app.bygg_svar("/halsa", "hej", "0.1.0")
    assert status == 200
    assert content_type.startswith("text/plain")
    assert kropp == b"ok"


def test_okand_sokvag_svarar_saknas():
    status, _, kropp = app.bygg_svar("/finns-inte", "hej", "0.1.0")
    assert status == 404
    assert kropp == b"saknas"
