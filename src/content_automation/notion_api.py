from __future__ import annotations

import json
from typing import Any
from urllib import error, request


class NotionAPIError(RuntimeError):
    pass


class NotionAPI:
    def __init__(self, token: str, version: str = "2026-03-11") -> None:
        self.token = token
        self.version = version
        self.base_url = "https://api.notion.com/v1"
        self._opener = request.build_opener(request.ProxyHandler({}))

    def _request(self, method: str, path: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        data = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = request.Request(
            url=f"{self.base_url}{path}",
            data=data,
            method=method,
            headers={
                "Authorization": f"Bearer {self.token}",
                "Notion-Version": self.version,
                "Content-Type": "application/json",
            },
        )
        try:
            with self._opener.open(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            raise NotionAPIError(f"{method} {path} failed: {exc.code} {raw}") from exc
        except error.URLError as exc:
            raise NotionAPIError(f"{method} {path} failed: {exc.reason}") from exc

    def get_me(self) -> dict[str, Any]:
        return self._request("GET", "/users/me")

    def create_database(self, parent_page_id: str, title: str, properties: dict[str, Any], description: str = "") -> dict[str, Any]:
        payload = {
            "parent": {"type": "page_id", "page_id": parent_page_id},
            "title": [{"type": "text", "text": {"content": title}}],
            "description": ([{"type": "text", "text": {"content": description}}] if description else []),
            "initial_data_source": {"properties": properties},
        }
        return self._request("POST", "/databases", payload)

    def retrieve_database(self, database_id: str) -> dict[str, Any]:
        return self._request("GET", f"/databases/{database_id}")

    def retrieve_data_source(self, data_source_id: str) -> dict[str, Any]:
        return self._request("GET", f"/data_sources/{data_source_id}")

    def create_page(self, data_source_id: str, properties: dict[str, Any]) -> dict[str, Any]:
        payload = {"parent": {"data_source_id": data_source_id}, "properties": properties}
        return self._request("POST", "/pages", payload)

    def retrieve_page(self, page_id: str) -> dict[str, Any]:
        return self._request("GET", f"/pages/{page_id}")

    def update_page(self, page_id: str, properties: dict[str, Any]) -> dict[str, Any]:
        payload = {"properties": properties}
        return self._request("PATCH", f"/pages/{page_id}", payload)

    def query_data_source(self, data_source_id: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        return self._request("POST", f"/data_sources/{data_source_id}/query", payload or {})
