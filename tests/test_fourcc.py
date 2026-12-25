from types import SimpleNamespace

from gopro2gpx import fourCC


def test_recognized_camera_metadata(capsys):
    for key in ("MNOR", "OCNF", "EVTG", "GPDP"):
        record = SimpleNamespace(fourCC=key, rawdata=b"\x00\x01")
        assert fourCC.Manage(record) == record.rawdata
    assert capsys.readouterr().out == ""


def test_unrecognized_metadata_still_warns(capsys):
    record = SimpleNamespace(fourCC="????", rawdata=b"\x01")
    assert fourCC.Manage(record) is False
    assert "????" in capsys.readouterr().out
