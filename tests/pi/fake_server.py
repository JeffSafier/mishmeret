"""A fake OpenAI-compatible chat endpoint for the pi tests (tests/test_pi_role.py): each request answers with the next
tool call of the script in argv[2] (a JSON list of [tool name, arguments]), counted by the tool results the request
already holds, then with a plain "done". Port in argv[1]; every request's tool results are appended to argv[3] as JSON
lines. No model is called."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

port, script, log = int(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        results = [m for m in body.get("messages", []) if m.get("role") == "tool"]
        with open(log, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"results": [str(m.get("content")) for m in results], "body": json.dumps(body)}) + "\n")
        n = len(results)
        # A COMPACTION (notes/PLAN-BRIEF-HOOK.md): FAKE_PROMPT_TOKENS reported with the first tool call fills the
        # context past pi's threshold, so pi compacts before its next call; its summary request (no tools) gets text
        used = int(os.environ.get("FAKE_PROMPT_TOKENS") or 1) if n == 0 else 1
        if "tools" not in body:
            delta, finish = {"role": "assistant", "content": "a placeholder summary of the run"}, "stop"
        elif n < len(script):
            name, args = script[n]
            delta = {"role": "assistant", "tool_calls": [{"index": 0, "id": f"call{n}", "type": "function",
                                                           "function": {"name": name, "arguments": json.dumps(args)}}]}
            finish = "tool_calls"
        else:
            delta, finish = {"role": "assistant", "content": "done"}, "stop"
        chunks = [{"id": "x", "object": "chat.completion.chunk", "model": "fake-chat",
                   "choices": [{"index": 0, "delta": delta, "finish_reason": None}]},
                  {"id": "x", "object": "chat.completion.chunk", "model": "fake-chat",
                   "choices": [{"index": 0, "delta": {}, "finish_reason": finish}],
                   "usage": {"prompt_tokens": used, "completion_tokens": 1, "total_tokens": used + 1}}]
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for c in chunks:
            self.wfile.write(f"data: {json.dumps(c)}\n\n".encode())
        self.wfile.write(b"data: [DONE]\n\n")


ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
