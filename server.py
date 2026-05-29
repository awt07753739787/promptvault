"""
PromptVault 独立站 — Flask 后端
5语言（EN/CN/ID/VI/TH）+ PayPal 支付 + 自动发货
"""
import os
import sys
import json
import uuid
import hashlib
from pathlib import Path
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, send_file

BASE_DIR = Path(__file__).parent
PROJECT_DIR = BASE_DIR.parent
sys.path.insert(0, str(PROJECT_DIR))

# Load .env for PayPal credentials
try:
    from dotenv import load_dotenv
    load_dotenv(PROJECT_DIR / ".env")
except ImportError:
    pass

from paypal_api import create_order, capture_order
from i18n import get_text, get_product_desc, get_product_features, get_product_name, TRANSLATIONS

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "promptvault-dev-2026")
ORDERS_FILE = BASE_DIR / "orders.json"
SALES_LOG = BASE_DIR / "sales.log"

LANG_NAMES = {
    "en": "English", "cn": "中文", "id": "Bahasa Indonesia",
    "vi": "Tiếng Việt", "th": "ภาษาไทย",
}
VALID_LANGS = set(LANG_NAMES.keys())

# ── 产品基础数据 ──
_PRODUCT_BASE = [
    {
        "id": "ai_prompts_505",
        "icon": "🎨",
        "price": 0.99,
        "files": ["AI绘画Prompt合集.txt"],
    },
    {
        "id": "ai_startup_playbook",
        "icon": "📕",
        "price": 1.99,
        "files": ["AI创业案例库_深度分析报告.md"],
    },
    {
        "id": "ai_money_playbook",
        "icon": "🚀",
        "price": 2.99,
        "files": ["AI赚钱实战手册.md"],
    },
    {
        "id": "ai_bundle",
        "icon": "💎",
        "price": 4.99,
        "featured": True,
        "files": ["AI绘画Prompt合集.txt", "AI创业案例库_深度分析报告.md", "AI赚钱实战手册.md"],
    },
]


def _build_products(lang="en"):
    """为指定语言构建产品列表"""
    products = []
    for base in _PRODUCT_BASE:
        pid = base["id"]
        p = {
            "id": pid,
            "icon": base["icon"],
            "price": base["price"],
            "name": get_product_name(pid, lang),
            "desc": get_product_desc(pid, lang),
            "features": get_product_features(pid, lang),
            "files": base["files"],
        }
        if base.get("featured"):
            p["featured"] = True
        products.append(p)
    return products


def _save_order(order_id, product_id, payer_email, amount):
    orders = []
    if ORDERS_FILE.exists():
        orders = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
    token = hashlib.sha256(f"{order_id}-{uuid.uuid4()}".encode()).hexdigest()[:16]
    entry = {
        "order_id": order_id,
        "product_id": product_id,
        "payer_email": payer_email,
        "amount": amount,
        "time": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
        "download_token": token,
    }
    orders.append(entry)
    ORDERS_FILE.write_text(json.dumps(orders, indent=2, ensure_ascii=False), encoding="utf-8")
    _log_sale(entry)
    return entry


def _log_sale(order):
    """记录一笔新销售到 sales.log"""
    line = (
        f"[{order['time']}] SALE! ${order['amount']} | "
        f"Product: {order['product_id']} | "
        f"Payer: {order['payer_email']} | "
        f"Token: {order['download_token']}\n"
    )
    with open(SALES_LOG, "a", encoding="utf-8") as f:
        f.write(line)
    print(f"\n{'='*50}")
    print(f"  💰 NEW SALE! ${order['amount']} — {order['product_id']}")
    print(f"  Payer: {order['payer_email']}")
    print(f"  Download: /download/{order['download_token']}")
    print(f"{'='*50}\n")


def _get_order(order_id):
    if not ORDERS_FILE.exists():
        return None
    orders = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
    for o in orders:
        if o["order_id"] == order_id:
            return o
    return None


# ── 路由 ──

@app.route("/")
def index():
    lang = request.args.get("lang", "en")
    if lang not in VALID_LANGS:
        lang = "en"
    paypal_client_id = os.environ.get("PAYPAL_CLIENT_ID", "")
    products = _build_products(lang)
    return render_template("index.html", products=products,
                         paypal_client_id=paypal_client_id, lang=lang,
                         T=lambda key: get_text(key, lang),
                         LANG_NAMES=LANG_NAMES)


@app.route("/api/paypal/create-order", methods=["POST"])
def api_create_order():
    data = request.get_json()
    product_id = data.get("product_id", "")
    products = _build_products("en")
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    try:
        order = create_order(product_id, product["name"], product["price"])
        return jsonify({"id": order["id"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/paypal/capture-order", methods=["POST"])
def api_capture_order():
    data = request.get_json()
    order_id = data.get("order_id", "")
    try:
        capture = capture_order(order_id)
        payer = capture.get("payer", {})
        payer_email = payer.get("email_address", "")
        units = capture.get("purchase_units", [{}])[0]
        product_id = units.get("reference_id", "")
        amount = units.get("payments", {}).get("captures", [{}])[0].get("amount", {}).get("value", "0")
        _save_order(order_id, product_id, payer_email, amount)
        order = _get_order(order_id)
        return jsonify({
            "status": "completed",
            "download_token": order["download_token"] if order else "",
            "product_id": product_id,
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/download/<token>")
def download_page(token):
    if not ORDERS_FILE.exists():
        return "Order not found", 404
    orders = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
    order = next((o for o in orders if o["download_token"] == token), None)
    if not order:
        return "Invalid download link", 404
    lang = request.args.get("lang", "en")
    if lang not in VALID_LANGS:
        lang = "en"
    products = _build_products(lang)
    product = next((p for p in products if p["id"] == order["product_id"]), {})
    return render_template("download.html", order=order, product=product, lang=lang,
                         T=lambda key: get_text(key, lang))


@app.route("/api/download/<token>")
def api_download(token):
    if not ORDERS_FILE.exists():
        return "Not found", 404
    orders = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
    order = next((o for o in orders if o["download_token"] == token), None)
    if not order:
        return "Invalid link", 404
    product = next((p for p in _build_products("en") if p["id"] == order["product_id"]), None)
    if not product:
        return "Product not found", 404
    import zipfile, io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for fname in product.get("files", []):
            for search_dir in ["design_assets", "."]:
                fpath = PROJECT_DIR / "digital_products" / search_dir / fname
                if fpath.exists():
                    zf.write(str(fpath), fname)
                    break
    buf.seek(0)
    safe_name = product["name"].replace(" ", "_")[:50]
    return send_file(buf, mimetype="application/zip", as_attachment=True,
                     download_name=f"{safe_name}.zip")


@app.route("/api/revenue")
def api_revenue():
    from paypal_api import get_today_revenue
    rev = get_today_revenue()
    return jsonify({"today_revenue_usd": rev, "timestamp": datetime.utcnow().isoformat()})


@app.route("/api/sales")
def api_sales():
    """查看最近销售记录"""
    if not ORDERS_FILE.exists():
        return jsonify({"sales": [], "total": 0})
    orders = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
    total = sum(float(o.get("amount", 0)) for o in orders)
    return jsonify({
        "sales": orders[-20:],
        "total_orders": len(orders),
        "total_revenue": round(total, 2),
    })


# ── 博客（SEO流量来源）──

BLOG_DIR = BASE_DIR / "blog"
BLOG_DIR_L10N = BASE_DIR / "blog_l10n"


def _load_blog_posts():
    """加载所有博客文章（按日期倒序），包含多语言文章"""
    posts = []
    for blog_dir in [BLOG_DIR, BLOG_DIR_L10N]:
        if not blog_dir.exists():
            continue
        for fpath in sorted(blog_dir.glob("*.json"), reverse=True):
            try:
                post = json.loads(fpath.read_text(encoding="utf-8"))
                post["slug"] = fpath.stem
                posts.append(post)
            except Exception:
                pass
    # 按日期排序
    posts.sort(key=lambda p: p.get("date", ""), reverse=True)
    return posts


@app.route("/blog")
def blog_index():
    lang = request.args.get("lang", "en")
    if lang not in VALID_LANGS:
        lang = "en"
    posts = _load_blog_posts()
    return render_template("blog.html", posts=posts, lang=lang,
                         T=lambda key: get_text(key, lang),
                         LANG_NAMES=LANG_NAMES)


@app.route("/blog/<slug>")
def blog_post(slug):
    lang = request.args.get("lang", "en")
    if lang not in VALID_LANGS:
        lang = "en"
    fpath = BLOG_DIR / f"{slug}.json"
    if not fpath.exists():
        fpath = BLOG_DIR_L10N / f"{slug}.json"
    if not fpath.exists():
        return "Post not found", 404
    post = json.loads(fpath.read_text(encoding="utf-8"))
    return render_template("blog_post.html", post=post, lang=lang,
                         T=lambda key: get_text(key, lang))


if __name__ == "__main__":
    from waitress import serve
    port = int(os.environ.get("SITE_PORT", "8765"))
    print(f"[PromptVault] Store at http://localhost:{port}")
    serve(app, host="0.0.0.0", port=port, threads=4)
