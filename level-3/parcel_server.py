"""Local MCP server that gives Claude the lookup_parcel tool.

Uses only the Python standard library. Claude Code starts this program and
talks to it over stdin/stdout (one JSON-RPC message per line). It runs only
on this Mac, makes no network calls, and needs no keys or passwords.

Register it (run this yourself, from any folder):
    claude mcp add parcels -- python3 /Users/dylandominguez/Desktop/level-2-starter/level-3/parcel_server.py
"""

import json
import sys

sys.dont_write_bytecode = True  # don't leave a __pycache__ folder in level-3/
from lookup_parcel import lookup_parcel  # noqa: E402

SERVER_NAME = "parcels"
SERVER_VERSION = "0.1.0"
DEFAULT_PROTOCOL_VERSION = "2025-06-18"

TOOL = {
    "name": "lookup_parcel",
    "description": (
        "Look up a parcel record by street address in the 250-record Wake County "
        "sample (parcel-sample-wake.csv). Call this whenever someone asks about a "
        "specific address or road. Returns site_address, city, zip, owner_name, "
        "acreage, last_sale_date and last_sale_price for each match. Give a full "
        "address (e.g. '9696 Buck Jones Rd') for one parcel, or a road with no house "
        "number (e.g. 'Buck Jones Rd') for every parcel on it. Answer only from what "
        "this tool returns. If it returns 'No parcel found for that address.', tell "
        "the person no parcel was found and do not give an owner, acreage or any other "
        "detail from your own knowledge. If several records come back, list them all "
        "with city and zip and let the person choose; do not pick one. A field shown "
        "as 'not recorded' is blank in the record, not zero."
    ),
    "inputSchema": {
        "type": "object",
        "properties": {
            "address": {
                "type": "string",
                "description": "Street address, e.g. '9696 Buck Jones Rd' or 'Buck Jones Rd'.",
            },
            "city": {
                "type": "string",
                "description": "Optional city, used to narrow down several matches.",
            },
            "zip": {
                "type": "string",
                "description": "Optional zip code, used to narrow down several matches.",
            },
        },
        "required": ["address"],
    },
}


def _call_tool(params: dict) -> dict:
    if params.get("name") != TOOL["name"]:
        return {
            "content": [{"type": "text", "text": f"Unknown tool: {params.get('name')}"}],
            "isError": True,
        }
    args = params.get("arguments") or {}
    result = lookup_parcel(
        str(args.get("address", "")),
        city=args.get("city"),
        zip=args.get("zip"),
    )
    if isinstance(result, str):
        text = result  # exactly "No parcel found for that address."
    else:
        text = json.dumps({"match_count": len(result), "records": result}, indent=2)
    return {"content": [{"type": "text", "text": text}], "isError": False}


def _handle(message: dict):
    """Return a response dict, or None for notifications."""
    method = message.get("method")
    msg_id = message.get("id")
    params = message.get("params") or {}

    if msg_id is None:
        return None  # notification (e.g. notifications/initialized): no reply

    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion", DEFAULT_PROTOCOL_VERSION),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call":
        try:
            result = _call_tool(params)
        except Exception as exc:  # report errors to Claude instead of crashing
            result = {"content": [{"type": "text", "text": f"lookup_parcel failed: {exc}"}], "isError": True}
    else:
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}

    return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            response = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        else:
            response = _handle(message)
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
