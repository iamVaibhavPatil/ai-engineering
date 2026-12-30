"""Minimal stdio teaching pair for one fixed MCP transcript, revision 2025-06-18."""
import json
import subprocess
import sys

VERSION = "2025-06-18"
TOOL = {"name":"runbook", "inputSchema":{"type":"object","properties":{},
                                          "additionalProperties":False}}


def serve():
    state = "new"
    for line in sys.stdin:
        msg = json.loads(line)
        method, params = msg["method"], msg.get("params", {})
        if "id" not in msg:
            if method == "notifications/initialized" and state == "waiting":
                state = "ready"
            continue
        reply = {"jsonrpc":"2.0","id":msg["id"]}
        if method == "initialize" and state == "new":
            reply["result"] = {"protocolVersion":VERSION,"capabilities":{"tools":{}},
                                "serverInfo":{"name":"docs","version":"1"}}
            state = "waiting"
        elif state != "ready":
            reply["error"] = {"code":-32600,"message":"not initialized"}
        elif method == "tools/list":
            reply["result"] = {"tools":[TOOL]}
        elif method == "tools/call":
            if params != {"name":"runbook","arguments":{}}:
                reply["error"] = {"code":-32602,"message":"invalid arguments"}
            else:
                reply["result"] = {"content":[{"type":"text","text":"Retry after 30 minutes."}]}
        else:
            reply["error"] = {"code":-32601,"message":"unknown method"}
        print(json.dumps(reply), flush=True)


def client():
    hello = {"protocolVersion":VERSION,"capabilities":{},"clientInfo":{"name":"book","version":"1"}}
    with subprocess.Popen([sys.executable,__file__,"--serve"],stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE,text=True) as child:
        def rpc(method, params, seq=None):
            msg = {"jsonrpc":"2.0","method":method,"params":params}
            if seq is not None:
                msg["id"] = seq
            print(json.dumps(msg),file=child.stdin,flush=True)
            if seq is None:
                return
            response = json.loads(child.stdout.readline())
            assert response["id"] == seq
            return response
        try:
            info = rpc("initialize",hello,1)["result"]
            assert info["protocolVersion"] == VERSION and "tools" in info["capabilities"]
            rpc("notifications/initialized",{})
            assert rpc("tools/list",{},2)["result"]["tools"] == [TOOL]
            result = rpc("tools/call",{"name":"runbook","arguments":{}},3)
            assert result["result"]["content"][0]["text"] == "Retry after 30 minutes."
            print(result)
            bad = rpc("tools/call",{"name":"runbook","arguments":{"extra":1}},4)
            assert bad["error"]["code"] == -32602
        finally:
            child.stdin.close()
        assert child.wait(timeout=5) == 0


if __name__ == "__main__":
    if "--serve" in sys.argv:
        serve()
    else:
        client()
