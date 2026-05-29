"""
PromptVault Store — 端到端测试
测试所有路由、PayPal API、下载流程、双语切换
"""
import json
import sys
import io
import urllib.request
import urllib.error
from pathlib import Path

# Force UTF-8 on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = "http://localhost:8765"
PASS = 0
FAIL = 0
ERRORS = []


def test(name, fn):
    global PASS, FAIL
    try:
        result = fn()
        if result is True:
            PASS += 1
            print(f"  ✅ {name}")
        else:
            FAIL += 1
            msg = f"FAIL: {name} — {result}"
            ERRORS.append(msg)
            print(f"  ❌ {name} — {result}")
    except Exception as e:
        FAIL += 1
        msg = f"ERROR: {name} — {e}"
        ERRORS.append(msg)
        print(f"  💥 {name} — {e}")


def fetch(url, method="GET", data=None, headers=None):
    """Wrapper around urllib to simplify tests."""
    h = headers or {}
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, method=method)
    for k, v in h.items():
        req.add_header(k, v)
    req.add_header("Accept", "application/json, text/html, */*")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, resp.read().decode(errors="ignore"), resp.headers
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="ignore") if e.fp else ""
        return e.code, body, e.headers


def test_content(text, keywords, must_contain=True):
    """Check text contains expected keywords."""
    missing = [kw for kw in keywords if (kw in text) != must_contain]
    return missing if missing else True


# ═══════════════════════════════════════════
# 1. PAGE ROUTES
# ═══════════════════════════════════════════
print("\n── Page Routes ──")

def test_index_en():
    status, body, _ = fetch(f"{BASE}/")
    if status != 200:
        return f"HTTP {status}"
    checks = test_content(body, [
        "<!DOCTYPE html>", "PromptVault", "AI Art Prompts",
        "AI Startup Failure Playbook", "AI Money-Making Playbook",
    ])
    return checks

test("GET / (EN homepage)", test_index_en)


def test_index_cn():
    status, body, _ = fetch(f"{BASE}/?lang=cn")
    if status != 200:
        return f"HTTP {status}"
    checks = test_content(body, [
        "AI绘画提示词合集", "AI创业避坑指南", "AI赚钱实战手册", "AI全套合集",
    ])
    return checks

test("GET /?lang=cn (中文首页)", test_index_cn)


def test_download_404():
    status, body, _ = fetch(f"{BASE}/download/nonexistent")
    if status != 404:
        return f"Expected 404, got {status}"
    return True

test("GET /download/bad-token → 404", test_download_404)


# ═══════════════════════════════════════════
# 2. PAYPAL API
# ═══════════════════════════════════════════
print("\n── PayPal API ──")

def test_create_order_valid():
    """Create a PayPal order for a real product (Live API)."""
    status, body, _ = fetch(
        f"{BASE}/api/paypal/create-order",
        method="POST",
        data={"product_id": "ai_prompts_505"},
        headers={"Content-Type": "application/json"},
    )
    if status != 200:
        return f"HTTP {status}: {body[:200]}"
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return f"Not JSON: {body[:100]}"
    if "id" not in data:
        return f"No order ID: {data}"
    return True

test("POST /api/paypal/create-order (Live PayPal)", test_create_order_valid)


def test_create_order_bad_product():
    status, body, _ = fetch(
        f"{BASE}/api/paypal/create-order",
        method="POST",
        data={"product_id": "nonexistent_999"},
        headers={"Content-Type": "application/json"},
    )
    if status != 404:
        return f"Expected 404, got {status}"
    return True

test("POST /api/paypal/create-order with bad product → 404", test_create_order_bad_product)


def test_capture_fake_order():
    """Trying to capture a non-existent order should error (expected)."""
    status, body, _ = fetch(
        f"{BASE}/api/paypal/capture-order",
        method="POST",
        data={"order_id": "FAKE123456"},
        headers={"Content-Type": "application/json"},
    )
    # PayPal will return 500 because the order doesn't exist for capture
    # That's expected behavior
    if status in (500, 422, 404):
        return True
    return f"Expected error status, got {status}"

test("POST /api/paypal/capture-order (fake order → error)", test_capture_fake_order)


# ═══════════════════════════════════════════
# 3. DOWNLOAD FLOW (simulated)
# ═══════════════════════════════════════════
print("\n── Download Flow ──")

def test_download_flow():
    """Simulate a full purchase→download flow by writing a test order."""
    orders_file = Path(__file__).parent / "orders.json"
    # Read existing
    try:
        existing = json.loads(orders_file.read_text(encoding="utf-8"))
    except Exception:
        existing = []

    test_order = {
        "order_id": "TEST_ORDER_001",
        "product_id": "ai_bundle",
        "payer_email": "test@example.com",
        "amount": "4.99",
        "time": "2026-05-29 12:00:00",
        "download_token": "test_token_abc123",
    }
    existing.append(test_order)
    orders_file.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")

    # 1. Download page
    status, body, _ = fetch(f"{BASE}/download/test_token_abc123")
    if status != 200:
        return f"Download page HTTP {status}: {body[:100]}"
    if "Download" not in body and "下载" not in body:
        return f"Download page missing key content: {body[:300]}"

    # 2. Check Chinese version
    status_cn, body_cn, _ = fetch(f"{BASE}/download/test_token_abc123?lang=cn")
    if "下载" not in body_cn:
        return f"Chinese download page missing 下载"

    # 3. ZIP download
    status_zip, zip_body, headers = fetch(f"{BASE}/api/download/test_token_abc123")
    if status_zip != 200:
        return f"ZIP download HTTP {status_zip}: {zip_body[:100]}"
    ct = headers.get("Content-Type", "")
    if "zip" not in ct and "octet" not in ct:
        return f"Wrong Content-Type: {ct}"

    # Cleanup
    existing = [o for o in existing if o["order_id"] != "TEST_ORDER_001"]
    orders_file.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")

    return True

test("Full download flow (page + ZIP)", test_download_flow)


# ═══════════════════════════════════════════
# 4. BILINGUAL CONSISTENCY
# ═══════════════════════════════════════════
print("\n── Bilingual Checks ──")

def test_en_cn_parity():
    """Both language versions should render all 4 products."""
    _, en, _ = fetch(f"{BASE}/")
    _, cn, _ = fetch(f"{BASE}/?lang=cn")

    # EN page should have English product names
    en_checks = ["AI Art Prompts", "AI Startup", "AI Money", "Complete AI Bundle"]
    for name in en_checks:
        if name not in en:
            return f"EN page missing: {name}"

    # CN page should have Chinese product names
    cn_checks = ["AI绘画提示词合集", "AI创业避坑指南", "AI赚钱实战手册", "AI全套合集"]
    for name in cn_checks:
        if name not in cn:
            return f"CN page missing: {name}"

    return True

test("EN/CN pages both show all 4 products", test_en_cn_parity)


# ═══════════════════════════════════════════
# 5. REVENUE API
# ═══════════════════════════════════════════
print("\n── Revenue API ──")

def test_revenue_api():
    status, body, _ = fetch(f"{BASE}/api/revenue")
    if status != 200:
        return f"HTTP {status}"
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return f"Not JSON: {body[:100]}"
    if "today_revenue_usd" not in data:
        return f"Missing today_revenue_usd: {data}"
    if "timestamp" not in data:
        return f"Missing timestamp"
    return True

test("GET /api/revenue", test_revenue_api)


# ═══════════════════════════════════════════
# 6. STATIC FILES (if any)
# ═══════════════════════════════════════════
print("\n── HTTP Headers ──")

def test_no_cache_for_dynamic():
    """Dynamic pages should not be cached aggressively."""
    status, _, headers = fetch(f"{BASE}/")
    # Just check the response has proper HTML content-type
    ct = headers.get("Content-Type", "")
    if "html" not in ct.lower():
        return f"Wrong Content-Type: {ct}"
    return True

test("Content-Type is text/html", test_no_cache_for_dynamic)


# ═══════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════
print("\n" + "=" * 50)
print(f"Results: {PASS} passed, {FAIL} failed, {len(ERRORS)} errors")
if ERRORS:
    print("\nFailures:")
    for e in ERRORS:
        print(f"  - {e}")
    sys.exit(1)
else:
    print("All tests passed! 🎉")
    sys.exit(0)
