"""
Cliente mínimo para a API REST do Apache Superset.

Recursos:
- Login JWT (usuário/senha) com refresh automático em 401, ou API key
- Cookie de sessão + token CSRF automáticos para POST/PUT/DELETE
- Paginação de listagens com o parâmetro `q` (JSON aceito pelo Flask-AppBuilder)

Requisitos: Python 3.9+ e `pip install requests`
Variáveis de ambiente: SUPERSET_URL, SUPERSET_USER, SUPERSET_PASSWORD (ou SUPERSET_API_KEY)
"""
from __future__ import annotations

import json
import os
from typing import Any, Iterator

import requests


class SupersetError(RuntimeError):
    def __init__(self, status: int, body: str):
        super().__init__(f"HTTP {status}: {body[:500]}")
        self.status = status
        self.body = body


class SupersetClient:
    def __init__(
        self,
        base_url: str,
        username: str | None = None,
        password: str | None = None,
        provider: str = "db",
        api_key: str | None = None,
        verify: bool | str = True,
        timeout: float = 60,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.username, self.password, self.provider = username, password, provider
        self.api_key = api_key
        self.timeout = timeout
        self.session = requests.Session()          # guarda o cookie "session"
        self.session.verify = verify
        self.access_token: str | None = api_key
        self.refresh_token: str | None = None
        self.csrf_token: str | None = None
        if not api_key:
            self.login()

    # ---------- autenticação ----------
    def login(self) -> None:
        r = self.session.post(
            f"{self.base_url}/api/v1/security/login",
            json={"username": self.username, "password": self.password,
                  "provider": self.provider, "refresh": True},
            timeout=self.timeout,
        )
        if r.status_code != 200:
            raise SupersetError(r.status_code, r.text)
        data = r.json()
        self.access_token = data["access_token"]
        self.refresh_token = data.get("refresh_token")
        self.csrf_token = None

    def _refresh(self) -> bool:
        if self.api_key:
            return False
        if self.refresh_token:
            r = self.session.post(
                f"{self.base_url}/api/v1/security/refresh",
                headers={"Authorization": f"Bearer {self.refresh_token}"},
                timeout=self.timeout,
            )
            if r.status_code == 200:
                self.access_token = r.json()["access_token"]
                self.csrf_token = None
                return True
        self.login()  # refresh falhou: login completo
        return True

    def _ensure_csrf(self) -> str:
        if not self.csrf_token:
            self.csrf_token = self.request("GET", "/api/v1/security/csrf_token/")["result"]
        return self.csrf_token

    # ---------- requisição genérica ----------
    def request(self, method: str, path: str, *, params: dict | None = None,
                json_body: Any = None, files: Any = None, raw: bool = False,
                _retry: bool = True) -> Any:
        method = method.upper()
        headers = {"Authorization": f"Bearer {self.access_token}", "Accept": "application/json"}
        if method in ("POST", "PUT", "PATCH", "DELETE"):
            headers["X-CSRFToken"] = self._ensure_csrf()
            headers["Referer"] = self.base_url
        r = self.session.request(method, f"{self.base_url}{path}", headers=headers,
                                 params=params, json=json_body, files=files, timeout=self.timeout)
        if r.status_code == 401 and _retry and self._refresh():
            return self.request(method, path, params=params, json_body=json_body,
                                files=files, raw=raw, _retry=False)
        if r.status_code >= 400:
            raise SupersetError(r.status_code, r.text)
        if raw:
            return r.content
        return r.json() if r.content else None

    # ---------- helpers ----------
    @staticmethod
    def q(obj: Any) -> str:
        """Serializa o parâmetro `q`. JSON é aceito pelo FAB; para Rison use `prison.dumps(obj)`."""
        return json.dumps(obj, separators=(",", ":"))

    def iter_list(self, resource: str, filters: list[dict] | None = None,
                  page_size: int = 100, **extra: Any) -> Iterator[dict]:
        """Itera por todas as páginas de GET /api/v1/<resource>/."""
        page = 0
        while True:
            query = {"page": page, "page_size": page_size, **extra}
            if filters:
                query["filters"] = filters
            data = self.request("GET", f"/api/v1/{resource}/", params={"q": self.q(query)})
            yield from data["result"]
            if (page + 1) * page_size >= data["count"]:
                break
            page += 1

    def chart_data(self, chart_id: int, fmt: str = "json") -> Any:
        return self.request("GET", f"/api/v1/chart/{chart_id}/data/", params={"format": fmt},
                            raw=(fmt != "json"))

    def execute_sql(self, database_id: int, sql: str, schema: str | None = None,
                    limit: int | None = 1000) -> dict:
        body = {"database_id": database_id, "sql": sql, "runAsync": False}
        if schema:
            body["schema"] = schema
        if limit:
            body["queryLimit"] = limit
        return self.request("POST", "/api/v1/sqllab/execute/", json_body=body)

    def guest_token(self, embedded_uuid: str, rls_clause: str | None = None,
                    username: str = "convidado") -> str:
        body = {
            "user": {"username": username, "first_name": "Convidado", "last_name": "Embed"},
            "resources": [{"type": "dashboard", "id": embedded_uuid}],
            "rls": [{"clause": rls_clause}] if rls_clause else [],
        }
        return self.request("POST", "/api/v1/security/guest_token/", json_body=body)["token"]

    def export_dashboards(self, ids: list[int]) -> bytes:
        """Retorna o ZIP de exportação (YAML) dos dashboards."""
        return self.request("GET", "/api/v1/dashboard/export/", params={"q": self.q(ids)}, raw=True)


if __name__ == "__main__":
    client = SupersetClient(
        os.environ.get("SUPERSET_URL", "http://localhost:8088"),
        username=os.environ.get("SUPERSET_USER", "admin"),
        password=os.environ.get("SUPERSET_PASSWORD", "admin"),
        api_key=os.environ.get("SUPERSET_API_KEY") or None,
    )

    print("== Dashboards com 'vendas' no título ==")
    for d in client.iter_list("dashboard", filters=[{"col": "dashboard_title", "opr": "ct", "value": "vendas"}],
                              page_size=2):
        print(f"  #{d['id']}: {d['dashboard_title']}")

    print("== Dados do gráfico 1 ==")
    print(" ", client.chart_data(1)["result"][0]["data"])

    print("== SQL Lab ==")
    print(" ", client.execute_sql(1, "SELECT 1 AS ok")["data"])

    print("== Guest token ==")
    print(" ", client.guest_token("00000000-0000-0000-0000-000000000000", "cliente_id = 123"))
