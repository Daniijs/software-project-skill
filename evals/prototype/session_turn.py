"""Send one turn of a usability session to a host assistant and log it.

Usage: python -I evals/prototype/session_turn.py HOST WORKSPACE LOG TASK NEW|CONT "message"

Unlike run_trials.py, the replies are not fixed: whoever runs the session reads each reply and
writes the next message. NEW starts a new host session; CONT continues the last one. Each turn
(prompt, reply, files in the workspace after it, seconds) is appended to LOG, a JSON list. The
session id is kept next to LOG, outside the workspace. Install the prototype skill in the
workspace first, as described in docs/design/usability-trials.md.
"""
import json, pathlib, shutil, subprocess, sys, time

host, ws, log, task, mode, prompt = sys.argv[1:7]
ws, log = pathlib.Path(ws), pathlib.Path(log)
state = log.with_suffix(".session")
session = state.read_text().strip() if mode == "CONT" and state.exists() else None

exe = shutil.which(host)
if host == "claude":
    cmd = [exe, "-p", prompt, "--output-format", "json", "--permission-mode", "acceptEdits"]
    if session: cmd += ["--resume", session]
else:
    cmd = [exe, "-p", prompt, "--output-format", "json", "--mode", "accept-edits"]
    if session: cmd += ["--conversation", session]
t = time.time()
proc = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, encoding="utf-8", timeout=900)
secs = round(time.time() - t, 1)
try:
    data = json.loads(proc.stdout)
except json.JSONDecodeError:
    data = {"raw": proc.stdout[-3000:], "stderr": proc.stderr[-1500:]}
reply = (data.get("result") if host == "claude" else data.get("response")) or json.dumps(data)[:3000]
sid = data.get("session_id") if host == "claude" else data.get("conversation_id")
if sid: state.write_text(sid)
for form in {str(ws), str(ws).replace("\\", "/")}:
    reply = reply.replace(form, "<workspace>")
files = sorted(str(p.relative_to(ws)).replace("\\", "/") for p in ws.rglob("*")
               if p.is_file() and p.relative_to(ws).parts[0] not in (".claude", ".agents"))
entries = json.loads(log.read_text(encoding="utf-8")) if log.exists() else []
entries.append({"task": task, "new_session": mode == "NEW", "prompt": prompt, "reply": reply,
                "files_after": files, "seconds": secs})
log.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(f"[{secs}s] files: {files}\n{reply}")
