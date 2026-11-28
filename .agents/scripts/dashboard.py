import ctypes
import json
import os
import platform
import re
import shutil
import subprocess
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UI_FILE = ROOT / ".agents" / "dashboard" / "index.html"
PORT = int(os.environ.get("DASHBOARD_PORT", "4321"))

def run_cmd(cmd: list[str]) -> tuple[bool, str]:
    try:
        res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=3)
        return res.returncode == 0, res.stdout.strip()
    except Exception:
        return False, ""

def get_memory_info() -> dict:
    if platform.system() == "Windows":
        try:
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]
            stat = MEMORYSTATUSEX()
            stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat))
            total_gb = round(stat.ullTotalPhys / (1024 ** 3), 1)
            used_gb = round((stat.ullTotalPhys - stat.ullAvailPhys) / (1024 ** 3), 1)
            return {"used_gb": used_gb, "total_gb": total_gb, "percent": stat.dwMemoryLoad}
        except Exception:
            pass
    return {"used_gb": None, "total_gb": None, "percent": None}

def parse_profile() -> dict:
    profile = {"tier": "AUTO", "deployment": "AUTO", "teacher_mode": "ON"}
    agents_file = ROOT / "AGENTS.md"
    if agents_file.exists():
        text = agents_file.read_text(encoding="utf-8", errors="replace")
        for key, field in [("PROJECT_TIER", "tier"), ("DEPLOYMENT_TARGET", "deployment"), ("TEACHER_MODE", "teacher_mode")]:
            m = re.search(rf"{key}:\*\*\s*`([^`]+)`", text)
            if m:
                profile[field] = m.group(1)
    return profile

def collect_state() -> dict:
    tracker_path = ROOT / "docs" / "tracker-state.json"
    tracker = json.loads(tracker_path.read_text(encoding="utf-8")) if tracker_path.exists() else {"project": ROOT.name, "work_packages": []}
    links_path = ROOT / "docs" / "dashboard-links.json"
    links = json.loads(links_path.read_text(encoding="utf-8")) if links_path.exists() else {}

    ok_b, branch = run_cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    ok_s, status_out = run_cmd(["git", "status", "-s"])
    ok_l, log_out = run_cmd(["git", "log", "-n", "6", "--pretty=format:%h|%s|%cr"])
    commits = [dict(zip(["hash", "msg", "when"], line.split("|", 2))) for line in log_out.splitlines() if "|" in line] if ok_l else []

    ok_pr, pr_out = run_cmd(["gh", "pr", "list", "--limit", "5", "--json", "number,title,state,url"])
    prs = json.loads(pr_out) if ok_pr and pr_out.startswith("[") else []

    disk = shutil.disk_usage(ROOT)
    disk_info = {
        "used_gb": round(disk.used / (1024 ** 3), 1),
        "free_gb": round(disk.free / (1024 ** 3), 1),
        "total_gb": round(disk.total / (1024 ** 3), 1),
        "percent": round((disk.used / disk.total) * 100, 1) if disk.total else 0,
    }

    ok_d, docker_out = run_cmd(["docker", "ps", "--format", "{{.Names}}|{{.Status}}|{{.Ports}}"])
    containers = [dict(zip(["name", "status", "ports"], l.split("|", 2))) for l in docker_out.splitlines() if "|" in l] if ok_d else []

    return {
        "repo_name": ROOT.name,
        "profile": parse_profile(),
        "tracker": tracker,
        "links": links,
        "git": {"branch": branch if ok_b else "unknown", "dirty_count": len(status_out.splitlines()) if ok_s and status_out else 0, "commits": commits, "prs": prs},
        "system": {"os": platform.platform(terse=True), "disk": disk_info, "memory": get_memory_info(), "docker_active": ok_d, "containers": containers},
    }

class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return
    def do_GET(self):
        if self.path == "/api/state":
            payload = json.dumps(collect_state()).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(payload)
        else:
            html = UI_FILE.read_bytes() if UI_FILE.exists() else b"<h1>Dashboard UI missing</h1>"
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(html)

if __name__ == "__main__":
    url = f"http://127.0.0.1:{PORT}"
    print(f"Agentic Command Center running at {url} (Press Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nDashboard stopped.")
