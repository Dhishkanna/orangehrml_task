import requests
import json
import time
from datetime import datetime


BASE_URL = "https://jsonplaceholder.typicode.com/posts"
HEADERS = {"Content-Type": "application/json"}


results = []
html_report = "<html><head><title>API Test Report</title></head><body>"
html_report += f"<h1>API Functional and Performance Test - {datetime.now()}</h1><table border='1'><tr><th>Method</th><th>Status</th><th>Time (s)</th><th>Response</th></tr>"


def log_result(method, status, elapsed, response_snip):
    results.append({
        "method": method,
        "status": status,
        "response_time_sec": round(elapsed, 2),
        "response_snippet": response_snip
    })
    html_row = f"<tr><td>{method}</td><td>{status}</td><td>{elapsed:.2f}</td><td>{response_snip}</td></tr>"
    global html_report
    html_report += html_row




start = time.time()
res = requests.get(BASE_URL)
elapsed = time.time() - start
log_result("GET", "PASS" if res.status_code == 200 and elapsed < 2 else "FAIL", elapsed, res.text[:100])


post_data = {"title": "foo", "body": "bar", "userId": 1}
start = time.time()
res = requests.post(BASE_URL, headers=HEADERS, data=json.dumps(post_data))
elapsed = time.time() - start
post_id = res.json().get("id", 101)
log_result("POST", "PASS" if res.status_code == 201 and elapsed < 2 else "FAIL", elapsed, res.text[:100])


update_data = {"id": post_id, "title": "updated title", "body": "updated body", "userId": 1}
start = time.time()
res = requests.put(f"{BASE_URL}/{post_id}", headers=HEADERS, data=json.dumps(update_data))
elapsed = time.time() - start
log_result("PUT", "PASS" if res.status_code == 200 and elapsed < 2 else "FAIL", elapsed, res.text[:100])


patch_data = {"title": "patched title"}
start = time.time()
res = requests.patch(f"{BASE_URL}/{post_id}", headers=HEADERS, data=json.dumps(patch_data))
elapsed = time.time() - start
log_result("PATCH", "PASS" if res.status_code == 200 and elapsed < 2 else "FAIL", elapsed, res.text[:100])


start = time.time()
res = requests.delete(f"{BASE_URL}/{post_id}")
elapsed = time.time() - start
log_result("DELETE", "PASS" if res.status_code == 200 and elapsed < 2 else "FAIL", elapsed, res.text[:100])



neg_tests = [
    {
        "method": "GET",
        "url": "https://jsonplaceholder.typicode.com/invalid-endpoint",
        "expected_status": 404
    },
    {
        "method": "POST",
        "url": BASE_URL,
        "payload": {"wrong": "input"},
        "expected_status": 201  # Fake API still returns 201
    },
    {
        "method": "PUT",
        "url": f"{BASE_URL}/99999",
        "payload": {"title": "nonexistent update"},
        "expected_status": 200
    },
    {
        "method": "DELETE",
        "url": f"{BASE_URL}/99999",
        "expected_status": 200
    }
]

for test in neg_tests:
    method = test["method"]
    url = test["url"]
    expected = test["expected_status"]
    payload = test.get("payload", None)

    start = time.time()
    if method == "GET":
        resp = requests.get(url)
    elif method == "POST":
        resp = requests.post(url, headers=HEADERS, data=json.dumps(payload))
    elif method == "PUT":
        resp = requests.put(url, headers=HEADERS, data=json.dumps(payload))
    elif method == "DELETE":
        resp = requests.delete(url)
    else:
        continue
    elapsed = time.time() - start
    status = "PASS" if resp.status_code == expected and elapsed < 2 else "FAIL"
    snippet = resp.text[:100]
    log_result(f"NEG-{method}", status, elapsed, snippet)



html_report += "</table></body></html>"

with open("api_test_report.html", "w") as html_file:
    html_file.write(html_report)

with open("api_test_report.json", "w") as json_file:
    json.dump(results, json_file, indent=4)

print("✅ Reports generated: api_test_report.html, api_test_report.json")
