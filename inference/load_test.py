"""Load test: what happens when 1, 4 and 8 people ask one model at the same time?

It pretends to be many users (the "concurrent" pattern) and measures:
  TTFT       time to first token: how long until the first word
  per user   how fast the words arrive for one person
  total      words per second for everybody together (throughput)
"""
import json
import threading
import time
import urllib.request

URL = "http://127.0.0.1:9931/v1/chat/completions"
MAX_TOKENS = 200  # every user gets the same answer length, so the test is fair
TOPICS = ["an API gateway", "a load balancer", "a database index", "a message queue",
          "a cache", "a firewall", "a container", "a web server"]


def ask(user, start_line, results):
    """One pretend user: send a question and time every word that comes back."""
    body = {
        "messages": [{"role": "user", "content": f"Explain {TOPICS[user]} in detail."}],
        "max_tokens": MAX_TOKENS,
        "stream": True,                             # send words one by one
        "stream_options": {"include_usage": True},  # tell us the token count at the end
    }
    request = urllib.request.Request(
        URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        start_line.wait()  # everyone waits here, then starts together
        begin = time.perf_counter()
        first = last = None
        tokens = 0
        with urllib.request.urlopen(request, timeout=300) as reply:
            for line in reply:
                if not line.startswith(b"data: ") or b"[DONE]" in line:
                    continue
                part = json.loads(line[6:])
                if part.get("usage"):
                    tokens = part["usage"]["completion_tokens"]
                for choice in part.get("choices", []):
                    delta = choice.get("delta", {})
                    if delta.get("content") or delta.get("reasoning_content"):
                        last = time.perf_counter()
                        first = first or last
        results[user] = (begin, first - begin, last, tokens, (tokens - 1) / (last - first))
    except Exception as error:
        print(f"  user {user + 1} failed: {error}")


def run(users):
    """Send `users` questions at the same moment and return the numbers."""
    results = {}
    start_line = threading.Barrier(users)
    threads = [threading.Thread(target=ask, args=(u, start_line, results)) for u in range(users)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results


def main():
    print("Warming up...")
    if not run(1):
        print("No answer. Is llama-server running on port 8080?")
        return
    print("\n| Users | First word, fastest | First word, slowest | Speed per user | Total speed |")
    print("|---|---|---|---|---|")
    for users in (1, 4, 8):
        r = run(users)
        if not r:
            continue
        waits = sorted(x[1] for x in r.values())
        speed = sum(x[4] for x in r.values()) / len(r)
        seconds = max(x[2] for x in r.values()) - min(x[0] for x in r.values())
        total = sum(x[3] for x in r.values()) / seconds
        print(f"| {users} | {waits[0]:.2f} s | {waits[-1]:.2f} s | {speed:.0f} tok/s | {total:.0f} tok/s |")


if __name__ == "__main__":
    main()
