# -*- coding: utf-8 -*-
"""
capture.py — Edge CDP 逐帧渲染（本项目专用，独立于 07 引擎）

用法:
    python scripts/capture.py --html 02-讲习引擎-试作/lecture.html \
        --frames 03-成片/frames --start-index 0 --end-index 3120 --port 9510

- 页面需暴露 window.__film.seek(t)
- 帧写入 frames/{index:05d}.jpg
- 支持多进程并行：不同进程传不同的 --start-index/--end-index/--port
"""
import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
import urllib.request

import websocket  # websocket-client

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FW, FH = 1920, 1080


def wait_port(url, tries=160):
    for _ in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=1) as r:
                return json.load(r)
        except Exception:
            time.sleep(0.25)
    return None


class CDP:
    def __init__(self, ws_url):
        self.ws = websocket.create_connection(ws_url, timeout=120,
                                              max_size=128 * 1024 * 1024)
        self.id = 0

    def send(self, method, params=None):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method,
                                 "params": params or {}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == self.id:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})

    def close(self):
        try:
            self.ws.close()
        except Exception:
            pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True)
    ap.add_argument("--frames", required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--duration", type=float, default=104.0)
    ap.add_argument("--start-index", type=int, default=0)
    ap.add_argument("--end-index", type=int, default=-1)
    ap.add_argument("--port", type=int, default=9510)
    ap.add_argument("--quality", type=int, default=92)
    a = ap.parse_args()

    html = os.path.abspath(a.html)
    url = Path(html).as_uri() + "?export=1"
    fdir = os.path.abspath(a.frames)
    os.makedirs(fdir, exist_ok=True)
    total = int(round(a.duration * a.fps))
    end = a.end_index if a.end_index >= 0 else total
    end = min(end, total)

    prof = tempfile.mkdtemp(prefix="edge_cap_")
    proc = subprocess.Popen(
        [EDGE, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--hide-scrollbars", "--no-first-run", "--disable-extensions",
         "--disable-background-networking", "--mute-audio",
         f"--remote-debugging-port={a.port}", "--remote-allow-origins=*",
         f"--user-data-dir={prof}", f"--window-size={FW},{FH}", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        if not wait_port(f"http://127.0.0.1:{a.port}/json/version"):
            sys.exit("浏览器没起来")
        targets = wait_port(f"http://127.0.0.1:{a.port}/json/list")
        page = next((t for t in (targets or []) if t.get("type") == "page"), None)
        if page is None:
            sys.exit("没有页面目标")
        cdp = CDP(page["webSocketDebuggerUrl"])
        cdp.send("Page.enable")
        cdp.send("Runtime.enable")
        cdp.send("Emulation.setDeviceMetricsOverride",
                 {"width": FW, "height": FH, "deviceScaleFactor": 1, "mobile": False})
        cdp.send("Page.navigate", {"url": url})
        time.sleep(1.2)
        for _ in range(120):
            r = cdp.send("Runtime.evaluate",
                         {"expression": "!!(window.__film && window.__film.seek && window.__ready)",
                          "returnByValue": True})
            if r.get("result", {}).get("value"):
                break
            time.sleep(0.1)
        else:
            sys.exit("页面未就绪（window.__film 不存在）")

        t0 = time.time()
        done = 0
        for i in range(a.start_index, end):
            p = os.path.join(fdir, f"{i:05d}.jpg")
            if os.path.exists(p):
                continue
            cdp.send("Runtime.evaluate", {
                "expression": "new Promise(r => { window.__film.seek(%f); "
                              "requestAnimationFrame(() => requestAnimationFrame(() => r(1))); })" % (i / a.fps),
                "awaitPromise": True, "returnByValue": True})
            shot = cdp.send("Page.captureScreenshot",
                            {"format": "jpeg", "quality": a.quality})
            with open(p, "wb") as f:
                f.write(base64.b64decode(shot["data"]))
            done += 1
            if done % 100 == 0:
                dt = time.time() - t0
                print(f"  [{a.start_index}-{end}] {done}/{end - a.start_index}  "
                      f"{dt / done * 1000:.0f} ms/帧", flush=True)
        dt = time.time() - t0
        print(f"完成 {done} 帧，用时 {dt:.0f}s（{dt / max(1, done) * 1000:.0f} ms/帧）", flush=True)
        cdp.close()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except Exception:
            proc.kill()
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    main()
