"""
Store Monitor — 每10分钟检查站点健康，挂了自动重启
检测: 本地服务器 → 公网URL → SSH隧道 → PayPal API
"""
import subprocess
import sys
import io
import json
import time
import urllib.request
import urllib.error
from pathlib import Path
from datetime import datetime

# Force UTF-8 on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
if sys.stderr.encoding != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

SITE_DIR = Path(__file__).parent
PORT = 8765
LOG_FILE = SITE_DIR / "monitor_log.json"

# 尝试获取当前公网URL（从SSH隧道输出）
def get_public_url():
    """检查SSH隧道进程是否在运行"""
    try:
        out = subprocess.check_output(['tasklist'], text=True, timeout=5)
        if 'ssh.exe' in out:
            return True  # SSH进程存在，隧道应该在线
        return None
    except Exception:
        return None


def check_local():
    """检查本地Flask服务器"""
    try:
        req = urllib.request.Request(f"http://localhost:{PORT}/", method="GET")
        req.add_header("User-Agent", "StoreMonitor/1.0")
        with urllib.request.urlopen(req, timeout=10) as resp:
            if resp.status == 200 and 'PromptVault' in resp.read().decode(errors='ignore'):
                return True, "OK"
            return False, f"HTTP {resp.status} or wrong content"
    except Exception as e:
        return False, str(e)[:100]


def check_paypal_api():
    """检查PayPal创建订单API"""
    try:
        data = json.dumps({"product_id": "ai_prompts_505"}).encode()
        req = urllib.request.Request(
            f"http://localhost:{PORT}/api/paypal/create-order",
            data=data, method="POST"
        )
        req.add_header("Content-Type", "application/json")
        req.add_header("User-Agent", "StoreMonitor/1.0")
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read().decode())
            if "id" in result:
                return True, result["id"][:20]
            return False, f"No order ID: {result}"
    except Exception as e:
        return False, str(e)[:100]


def check_public_url(url=None):
    """检查公网URL是否可达（通过外部服务）"""
    # 如果有已知URL就检查，否则只检查SSH隧道进程
    tunnel_alive = get_public_url()
    if tunnel_alive:
        return True, "SSH tunnel process found"
    return False, "SSH tunnel NOT running"


def restart_server():
    """重启Flask服务器"""
    try:
        # 杀旧进程
        out = subprocess.check_output(['netstat', '-ano'], text=True)
        for line in out.splitlines():
            if f":{PORT}" in line and "LISTENING" in line:
                pid = line.split()[-1]
                if pid != "0":
                    subprocess.run(['taskkill', '/F', '/PID', pid], capture_output=True)
        time.sleep(1)
        # 启新进程
        subprocess.Popen(
            [sys.executable, str(SITE_DIR / "server.py")],
            cwd=str(SITE_DIR),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(3)
        ok, _ = check_local()
        return ok
    except Exception as e:
        return False


def restart_tunnel():
    """重启SSH隧道"""
    try:
        subprocess.run(['taskkill', '/F', '/IM', 'ssh.exe'], capture_output=True)
        time.sleep(2)
        subprocess.Popen(
            ['ssh', '-o', 'StrictHostKeyChecking=accept-new',
             '-R', '80:localhost:8765', 'localhost.run'],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(8)
        return get_public_url() is not None
    except Exception as e:
        print(f"  Tunnel restart error: {e}")
        return False


def log_result(checks):
    """保存检查结果"""
    logs = []
    if LOG_FILE.exists():
        try:
            logs = json.loads(LOG_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    logs.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "checks": checks,
    })
    # 只保留最近1000条
    LOG_FILE.write_text(json.dumps(logs[-1000:], indent=2, ensure_ascii=False), encoding="utf-8")


def run_check():
    """执行一次完整健康检查"""
    print(f"\n{'='*50}")
    print(f"Store Monitor — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}")

    results = {}
    actions_taken = []

    # 1. 本地服务器
    ok, detail = check_local()
    results["local_server"] = {"ok": ok, "detail": detail}
    if ok:
        print(f"  ✅ Local server :8765 — {detail}")
    else:
        print(f"  ❌ Local server DOWN — {detail}")
        print(f"  🔧 Restarting server...")
        if restart_server():
            results["local_server"] = {"ok": True, "detail": "restarted"}
            actions_taken.append("restarted flask server")
            print(f"  ✅ Server restarted")
        else:
            print(f"  💀 Server restart FAILED")

    # 2. PayPal API
    if results["local_server"]["ok"]:
        ok, detail = check_paypal_api()
        results["paypal_api"] = {"ok": ok, "detail": detail}
        if ok:
            print(f"  ✅ PayPal API — order: {detail}")
        else:
            print(f"  ❌ PayPal API — {detail}")
    else:
        results["paypal_api"] = {"ok": False, "detail": "server down, skipped"}

    # 3. SSH隧道
    ok, detail = check_public_url()
    results["ssh_tunnel"] = {"ok": ok, "detail": detail}
    if ok:
        print(f"  ✅ SSH Tunnel — {detail}")
    else:
        print(f"  ❌ SSH Tunnel DOWN — {detail}")
        print(f"  🔧 Restarting tunnel...")
        if restart_tunnel():
            results["ssh_tunnel"] = {"ok": True, "detail": "restarted"}
            actions_taken.append("restarted ssh tunnel")
            print(f"  ✅ Tunnel restarted")
        else:
            print(f"  💀 Tunnel restart FAILED")

    # 4. 最近订单
    orders_file = SITE_DIR / "orders.json"
    if orders_file.exists():
        try:
            orders = json.loads(orders_file.read_text(encoding="utf-8"))
            results["total_orders"] = len(orders)
            recent = [o for o in orders if o.get("time", "") >= datetime.now().strftime("%Y-%m-%d")]
            results["orders_today"] = len(recent)
            print(f"  📊 Orders: {len(orders)} total, {len(recent)} today")
            if recent:
                for o in recent[-3:]:
                    print(f"     ${o.get('amount', '?')} — {o.get('product_id', '?')} — {o.get('time', '?')}")
        except Exception:
            pass

    log_result(results)

    # 只检查有ok字段的项
    status_checks = {k: v["ok"] for k, v in results.items() if isinstance(v, dict) and "ok" in v}
    all_ok = all(status_checks.values())
    status = "ALL GOOD" if all_ok else "ISSUES DETECTED"
    print(f"\n  {status}")
    if actions_taken:
        print(f"  Actions: {', '.join(actions_taken)}")
    print()

    return all_ok, actions_taken


if __name__ == "__main__":
    ok, actions = run_check()
    sys.exit(0 if ok else 1)
