"""Unit and integration tests for zoth-flavor CLI and local Studio server."""

from __future__ import annotations

import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIN = ROOT / "bin" / "zoth-flavor"
STUDIO_SERVER = ROOT / "share" / "studio" / "server.py"


def run_flavor(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    e = dict(os.environ)
    e["ZOTH_FLAVOR_DATA"] = str(ROOT / "share")
    if env:
        e.update(env)
    return subprocess.run(["python3", str(BIN), *args], capture_output=True, text=True, env=e, check=False)


def test_status_and_doctor_json(tmp_path: Path):
    env = {"HOME": str(tmp_path), "XDG_STATE_HOME": str(tmp_path / "state"), "XDG_CONFIG_HOME": str(tmp_path / "cfg")}
    st = run_flavor("status", "--json", env=env)
    assert st.returncode == 0, st.stderr
    data = json.loads(st.stdout)
    assert data["version"] == "1.0.0"
    assert len(data["arsenal"]["kali_2026_4"]) == 5

    doc = run_flavor("doctor", "--json", env=env)
    assert doc.returncode == 0, doc.stdout
    doc_data = json.loads(doc.stdout)
    assert doc_data["ok"] is True


def test_enable_accessibility_and_clean_disable(tmp_path: Path):
    env = {
        "HOME": str(tmp_path),
        "XDG_STATE_HOME": str(tmp_path / "state"),
        "XDG_CONFIG_HOME": str(tmp_path / "cfg"),
        "XDG_CURRENT_DESKTOP": "GENERIC",
    }
    bashrc = tmp_path / ".bashrc"
    bashrc.write_text("# user original config\nexport FOO=bar\n")

    en = run_flavor(
        "enable",
        "--reality", "matrix",
        "--cursor-size", "48",
        "--scale", "1.25",
        "--high-contrast",
        "--reduced-motion",
        "--screen-reader",
        "--json",
        env=env,
    )
    assert en.returncode == 0, en.stderr
    en_data = json.loads(en.stdout)
    assert en_data["ok"] is True
    assert en_data["state"]["enabled"] is True
    assert en_data["state"]["cursor_size"] == 48
    assert en_data["state"]["high_contrast"] is True
    assert "# >>> zoth-flavor >>>" in bashrc.read_text()
    assert (tmp_path / ".config/gtk-3.0/gtk.css").exists()

    dis = run_flavor("disable", "--json", env=env)
    assert dis.returncode == 0, dis.stderr
    dis_data = json.loads(dis.stdout)
    assert dis_data["ok"] is True
    assert dis_data["state"]["enabled"] is False
    assert "# >>> zoth-flavor >>>" not in bashrc.read_text()
    assert "export FOO=bar" in bashrc.read_text()


def test_studio_server_health_and_api(tmp_path: Path):
    port = 13849
    env = dict(os.environ)
    env.update({
        "HOME": str(tmp_path),
        "XDG_STATE_HOME": str(tmp_path / "state"),
        "XDG_CONFIG_HOME": str(tmp_path / "cfg"),
        "ZOTH_FLAVOR_DATA": str(ROOT / "share"),
    })
    proc = subprocess.Popen(["python3", str(STUDIO_SERVER), "--port", str(port)], env=env)
    try:
        for _ in range(20):
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=1) as r:
                    body = json.loads(r.read().decode())
                    assert body["status"] == "ok"
                    break
            except Exception:
                time.sleep(0.15)
        else:
            raise AssertionError("studio server did not start")

        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/arsenal", timeout=3) as r:
            arsenal = json.loads(r.read().decode())
            assert arsenal["kali_2026_4_total"] == 5

        with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=3) as r:
            html = r.read().decode()
            assert "Zoth Studio Workstation" in html
            assert "https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X" in html
    finally:
        proc.terminate()
        proc.wait(timeout=5)
