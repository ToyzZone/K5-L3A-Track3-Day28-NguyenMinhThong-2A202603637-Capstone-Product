"""ST1 · Lõi → tool qua GATEWAY THẬT của Lab 24 (ResilientGateway: retry có giới hạn, khoá idempotency phía client)."""
from __future__ import annotations

import asyncio
import random
import sys
import types


def _stub_module(name: str, **attrs) -> None:
    """ponytail: chỉ dựng đúng các tên mà lab24_resilience dùng để so kiểu ngoại lệ, khi máy chưa cài gói thật."""
    parts = name.split(".")
    for i in range(1, len(parts) + 1):
        sys.modules.setdefault(".".join(parts[:i]), types.ModuleType(".".join(parts[:i])))
    for k, v in attrs.items():
        setattr(sys.modules[name], k, v)


try:
    import httpx2  # noqa: F401
except ImportError:
    _stub_module("httpx2", TransportError=type("TransportError", (Exception,), {}),
                 HTTPStatusError=type("HTTPStatusError", (Exception,), {}))
try:
    from mcp.shared.exceptions import MCPError  # noqa: F401
except ImportError:
    _stub_module("mcp.shared.exceptions", MCPError=type("MCPError", (Exception,), {}))

from stretch.vendor.lab24_resilience import ResilientGateway, RetryPolicy  # noqa: E402


async def _no_sleep(_: float) -> None:
    return None


def execute(*, case_id: str, decision: dict, server) -> list[dict]:
    sent: list[dict] = []
    outcome = decision["outcome"]
    if outcome == "ASK_BACK":
        server.request_info(case_id, decision.get("ask_field", "order_id"))
        return sent
    if outcome == "DENY":
        server.close_case(case_id, decision.get("reason", ""))
        return sent

    class TicketTool:                     # EvidenceSource của Lab 24, trỏ vào máy chủ phiếu
        async def list_tools(self) -> list[str]:
            return ["create_ticket"]

        async def call(self, tool_name: str, *, case_id: str, **arguments):
            req = {"case_id": case_id, **arguments, "approver": None}
            sent.append(dict(req))
            return server.create_ticket(req)

    gw = ResilientGateway(TicketTool(), RetryPolicy(max_attempts=2), sleep=_no_sleep, rng=random.Random(0))
    asyncio.run(gw.call("create_ticket", case_id=case_id, order_id=decision["order_id"],
                        amount=decision["amount"], status=outcome))
    return sent
