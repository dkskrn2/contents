from __future__ import annotations

import json
import base64
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib import parse, request

import websocket

from .settings import Settings


class ChromeCDPError(RuntimeError):
    pass


@dataclass
class ChromePageSnapshot:
    url: str
    title: str
    text: str
    ready_state: str
    html: str = ""


class ChromeCDPTab:
    def __init__(self, websocket_url: str) -> None:
        self._conn = websocket.create_connection(websocket_url, timeout=30)
        self._next_id = 0
        self._call("Page.enable")
        self._call("Runtime.enable")

    def close(self) -> None:
        try:
            self._conn.close()
        except Exception:
            pass

    def _call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self._next_id += 1
        message_id = self._next_id
        self._conn.send(json.dumps({"id": message_id, "method": method, "params": params or {}}))
        while True:
            raw = self._conn.recv()
            payload = json.loads(raw)
            if payload.get("id") != message_id:
                continue
            if "error" in payload:
                raise ChromeCDPError(f"{method} failed: {payload['error']}")
            return payload.get("result", {})

    def evaluate(self, expression: str) -> Any:
        result = self._call(
            "Runtime.evaluate",
            {
                "expression": expression,
                "returnByValue": True,
                "awaitPromise": True,
            },
        )
        if "exceptionDetails" in result:
            raise ChromeCDPError(f"Runtime.evaluate raised an exception: {result['exceptionDetails']}")
        return result.get("result", {}).get("value")

    def capture_selector_screenshot(self, selector: str) -> bytes:
        selector_literal = json.dumps(selector)
        metrics = self.evaluate(
            f"""
(() => {{
  const node = document.querySelector({selector_literal});
  if (!node) return null;
  node.scrollIntoView({{block: "center", inline: "center"}});
  const rect = node.getBoundingClientRect();
  if (!rect || rect.width <= 0 || rect.height <= 0) return null;
  return {{
    x: Math.max(0, rect.left),
    y: Math.max(0, rect.top),
    width: Math.max(1, rect.width),
    height: Math.max(1, rect.height),
  }};
}})()
"""
        )
        if not metrics:
            raise ChromeCDPError(f"Selector screenshot target not found: {selector}")
        result = self._call(
            "Page.captureScreenshot",
            {
                "format": "png",
                "clip": {
                    "x": float(metrics["x"]),
                    "y": float(metrics["y"]),
                    "width": float(metrics["width"]),
                    "height": float(metrics["height"]),
                    "scale": 1,
                },
            },
        )
        data = result.get("data", "")
        if not data:
            raise ChromeCDPError(f"Failed to capture selector screenshot: {selector}")
        return base64.b64decode(data)

    def click_first_button_by_aria(self, labels: list[str]) -> bool:
        labels_json = json.dumps(labels)
        return bool(
            self.evaluate(
                f"""
(() => {{
  const labels = {labels_json}.map(item => item.toLowerCase());
  const buttons = Array.from(document.querySelectorAll('button'));
  const target = buttons.find((btn) => {{
    const aria = (btn.getAttribute('aria-label') || '').toLowerCase();
    const text = (btn.innerText || '').toLowerCase();
    return labels.some(label => aria.includes(label) || text.includes(label));
  }});
  if (!target) return false;
  target.click();
  return true;
}})()
"""
            )
        )

    def wait_for_text(self, *, min_length: int = 300, timeout_seconds: int = 90) -> ChromePageSnapshot:
        deadline = time.time() + timeout_seconds
        last_snapshot = ChromePageSnapshot(url="", title="", text="", ready_state="")
        expression = """
(() => {
  const candidates = Array.from(
    document.querySelectorAll("main, article, [role='main'], section")
  )
    .map((node) => (node && node.innerText ? node.innerText.trim() : ""))
    .filter(Boolean)
    .sort((a, b) => b.length - a.length);
  const text = candidates[0] || (document.body ? document.body.innerText.trim() : "");
  return {
    url: location.href,
    title: document.title,
    ready_state: document.readyState,
    text,
  };
})()
"""
        while time.time() < deadline:
            snapshot = self.evaluate(expression)
            last_snapshot = ChromePageSnapshot(
                url=snapshot.get("url", ""),
                title=snapshot.get("title", ""),
                text=snapshot.get("text", ""),
                ready_state=snapshot.get("ready_state", ""),
            )
            text = last_snapshot.text.strip()
            if "열람 권한이 없는 리포트입니다" in text:
                raise ChromeCDPError("Lilys digest page opened without an authenticated session")
            if len(text) >= min_length and last_snapshot.ready_state == "complete":
                return last_snapshot
            time.sleep(2)
        raise ChromeCDPError(
            f"Timed out waiting for digest text; last title={last_snapshot.title!r}, "
            f"ready_state={last_snapshot.ready_state!r}, text_length={len(last_snapshot.text)}"
        )

    def wait_for_selector_content(
        self,
        selector: str,
        *,
        min_text_length: int = 200,
        min_html_length: int = 1500,
        timeout_seconds: int = 120,
    ) -> ChromePageSnapshot:
        deadline = time.time() + timeout_seconds
        last_snapshot = ChromePageSnapshot(url="", title="", text="", ready_state="", html="")
        selector_literal = json.dumps(selector)
        expression = f"""
(() => {{
  const bodyText = document.body ? document.body.innerText.trim() : "";
  const node = document.querySelector({selector_literal});
  const text = node && node.innerText ? node.innerText.trim() : "";
  const html = node ? node.outerHTML : "";
  return {{
    url: location.href,
    title: document.title,
    ready_state: document.readyState,
    body_text: bodyText,
    text,
    html,
  }};
}})()
"""
        while time.time() < deadline:
            snapshot = self.evaluate(expression)
            body_text = snapshot.get("body_text", "")
            if "열람 권한이 없는 리포트입니다" in body_text:
                raise ChromeCDPError("Lilys digest page opened without an authenticated session")
            last_snapshot = ChromePageSnapshot(
                url=snapshot.get("url", ""),
                title=snapshot.get("title", ""),
                text=snapshot.get("text", ""),
                ready_state=snapshot.get("ready_state", ""),
                html=snapshot.get("html", ""),
            )
            html_lower = last_snapshot.html.lower()
            is_loading = "animate-spin" in html_lower
            if "bg-red-50" in html_lower or 'alt="warning"' in html_lower:
                return last_snapshot
            if (
                last_snapshot.ready_state == "complete"
                and last_snapshot.html.strip()
                and not is_loading
                and (
                    len(last_snapshot.text.strip()) >= min_text_length
                    or len(last_snapshot.html.strip()) >= min_html_length
                )
            ):
                return last_snapshot
            time.sleep(2)
        raise ChromeCDPError(
            f"Timed out waiting for selector {selector!r}; last title={last_snapshot.title!r}, "
            f"ready_state={last_snapshot.ready_state!r}, text_length={len(last_snapshot.text)}, "
            f"html_length={len(last_snapshot.html)}"
        )


class ChromeCDPBrowser:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.base_url = f"http://127.0.0.1:{settings.chrome_remote_debug_port}"

    def _chrome_executable(self) -> Path:
        candidates = [
            Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
            Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
            Path.home() / "AppData" / "Local" / "Google" / "Chrome" / "Application" / "chrome.exe",
        ]
        for candidate in candidates:
            if candidate.exists():
                return candidate
        raise ChromeCDPError("Chrome executable not found")

    def _request_json(self, url: str, *, method: str = "GET") -> dict[str, Any] | list[dict[str, Any]]:
        req = request.Request(url, method=method, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"})
        with request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def ensure_running(self) -> None:
        try:
            self._request_json(f"{self.base_url}/json/version")
            return
        except Exception:
            pass

        subprocess.run(["taskkill", "/IM", "chrome.exe", "/F"], capture_output=True, check=False)
        time.sleep(2)
        self._launch_debug_chrome()
        if self._wait_for_debug_port(timeout_seconds=20):
            return
        raise ChromeCDPError(
            "Chrome remote debugging port did not become available after launching the "
            "Default Chrome profile with debugging enabled."
        )

    def _launch_debug_chrome(self) -> None:
        chrome_path = self._chrome_executable()
        argument_list = [
            "--remote-debugging-address=127.0.0.1",
            f"--remote-debugging-port={self.settings.chrome_remote_debug_port}",
            "--remote-allow-origins=*",
            f"--user-data-dir={self.settings.chrome_user_data_dir}",
            f"--profile-directory={self.settings.chrome_profile_directory_name}",
            "--no-first-run",
            "--no-default-browser-check",
            "--new-window",
            "about:blank",
        ]
        quoted = ",".join(f"'{arg}'" for arg in argument_list)
        command = (
            f"Start-Process -FilePath '{chrome_path}' "
            f"-ArgumentList @({quoted})"
        )
        subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            capture_output=True,
            check=True,
            text=True,
        )

    def _wait_for_debug_port(self, *, timeout_seconds: int) -> bool:
        deadline = time.time() + timeout_seconds
        while time.time() < deadline:
            try:
                self._request_json(f"{self.base_url}/json/version")
                return True
            except Exception:
                time.sleep(1)
        return False

    def open_tab(self, url: str) -> ChromeCDPTab:
        encoded = parse.quote(url, safe="")
        created = self._request_json(f"{self.base_url}/json/new?{encoded}", method="PUT")
        websocket_url = str(created.get("webSocketDebuggerUrl", ""))
        if not websocket_url:
            raise ChromeCDPError(f"webSocketDebuggerUrl missing for {url}")
        return ChromeCDPTab(websocket_url)

    def open_url(self, url: str) -> dict[str, Any]:
        encoded = parse.quote(url, safe="")
        created = self._request_json(f"{self.base_url}/json/new?{encoded}", method="PUT")
        if not isinstance(created, dict):
            raise ChromeCDPError(f"Failed to open URL in Chrome: {url}")
        return created

    def close_target(self, target_id: str) -> None:
        if not target_id:
            return
        try:
            self._request_json(f"{self.base_url}/json/close/{target_id}")
        except Exception:
            pass

    def close_created_page(self, created: dict[str, Any] | None) -> None:
        if not created:
            return
        self.close_target(str(created.get("id", "") or ""))
