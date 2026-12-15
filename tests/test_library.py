import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from validate_library import validate  # noqa: E402

HEADER = "id,brand,brief_file,canvas,platform,ide_besar,tuas_berubah,tool,status,ctr,catatan,folder\n"


def write(tmp_path, rows):
    p = tmp_path / "log.csv"
    p.write_text(HEADER + "".join(rows), encoding="utf-8")
    return p


def test_real_log_is_valid():
    assert validate() == []


def test_valid_row(tmp_path):
    p = write(tmp_path, ["1,B,brief.md,1080x1350,Meta 4:5,satu ide,fokus|headline|layout,Gemini Nano Banana,draft,,,\n"])
    assert validate(p) == []


def test_too_few_levers(tmp_path):
    p = write(tmp_path, ["1,B,brief.md,1080x1350,Meta 4:5,satu ide,warna|fokus,Gemini Nano Banana,draft,,,\n"])
    assert any("kurang dari" in e for e in validate(p))


def test_unknown_lever_and_status(tmp_path):
    p = write(tmp_path, ["1,B,brief.md,1080x1350,Meta 4:5,ide,fokus|headline|layout|font,Gemini Nano Banana,aneh,,,\n"])
    errs = validate(p)
    assert any("tuas tidak dikenal" in e for e in errs) and any("status" in e for e in errs)


def test_duplicate_id(tmp_path):
    row = "1,B,brief.md,1080x1350,Meta 4:5,ide,fokus|headline|layout,Gemini Nano Banana,draft,,,\n"
    p = write(tmp_path, [row, row])
    assert any("id duplikat" in e for e in validate(p))
