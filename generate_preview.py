"""Generate standalone preview.html with light theme."""
from pathlib import Path

PRODUCTS = [
    {
        "id": "ai_prompts_505",
        "icon": "🎨",
        "name_en": "500+ AI Art Prompts",
        "name_cn": "AI绘画提示词合集",
        "price": 0.99,
        "desc_en": "505 hand-tested prompts. Bilingual CN/EN. Works with Midjourney, Stable Diffusion, DALL-E, Leonardo AI. 18 style categories.",
        "desc_cn": "505条实测AI绘画提示词，中英双语，18种风格（写实、二次元、赛博朋克、水墨、像素、美食、产品摄影等），兼容Midjourney/Stable Diffusion/DALL-E。",
        "features_en": ["505 tested prompts", "18 style categories", "Bilingual Chinese + English", "MJ / SD / DALL-E compatible", "Free lifetime updates"],
        "features_cn": ["505条实测提示词", "18种风格分类", "中英双语对照", "全平台通用", "永久免费更新"],
    },
    {
        "id": "ai_startup_playbook",
        "icon": "📕",
        "name_en": "AI Startup Failure Playbook",
        "name_cn": "AI创业避坑指南",
        "price": 1.99,
        "desc_en": "5,522 real startup post-mortems analyzed. 5 fatal death patterns every founder must know. 30 classic case studies with actionable checklists.",
        "desc_cn": "分析5522个真实创业失败案例，提炼5大死亡模式，30个经典案例精讲，附行动清单。基于真实的3亿美元教训。",
        "features_en": ["5 Death Patterns analyzed", "30 classic case studies", "Actionable checklists", "$300M+ lessons distilled", "PDF + Markdown formats"],
        "features_cn": ["5大失败模式深度解析", "30个经典案例", "可执行避坑清单", "300M美元教训总结", "PDF + Markdown双格式"],
    },
    {
        "id": "ai_money_playbook",
        "icon": "🚀",
        "name_en": "AI Money-Making Playbook",
        "name_cn": "AI赚钱实战手册",
        "price": 2.99,
        "desc_en": "3 proven AI monetization paths: eCommerce cross-border, SaaS from 0 to 1, AI content business. Real revenue numbers and step-by-step SOPs.",
        "desc_cn": "3条验证过的AI赚钱路径：跨境电商、AI SaaS从0到1、AI内容变现，含真实收入数据、操作SOP、工具清单。不是理论，是做出来的。",
        "features_en": ["AI + eCommerce strategy", "AI + SaaS from 0 to 1", "AI + Content monetization", "Real revenue numbers", "Step-by-step SOPs + tools"],
        "features_cn": ["AI+电商出海全流程", "AI+SaaS零基础起步", "AI+内容变现实操", "真实收入数据公开", "完整SOP+工具推荐"],
    },
    {
        "id": "ai_bundle",
        "icon": "💎",
        "name_en": "Complete AI Bundle",
        "name_cn": "AI全套合集",
        "price": 4.99,
        "desc_en": "All 3 products + exclusive bonus: 50 YouTube video scripts. Everything you need to start an AI-powered side business.",
        "desc_cn": "打包以上全部3个产品 + 独家赠品：50个YouTube视频脚本模板。一套搞定AI副业所需的一切。比单买省30%。",
        "features_en": ["500+ AI Prompts ($0.99)", "AI Startup Playbook ($1.99)", "AI Money Playbook ($2.99)", "Bonus: 50 YT video scripts", "Save 30% vs buying separately"],
        "features_cn": ["AI绘画提示词合集", "AI创业避坑指南", "AI赚钱实战手册", "赠品：50个视频脚本", "比单买省30%"],
        "featured": True,
    },
]

def card_html(p):
    fc = ' featured' if p.get('featured') else ''
    badge = ' data-badge="BEST VALUE"' if p.get('featured') else ''
    cny = round(p['price'] * 7.25, 2)
    usd_str = f"{p['price']:.2f}"
    cny_str = f"{cny:.2f}"
    feats_en = ''.join(f'<li>{f}</li>' for f in p['features_en'])
    feats_cn = ''.join(f'<li>{f}</li>' for f in p['features_cn'])

    return f'''
      <div class="card{fc}"{badge}>
        <span class="icon">{p['icon']}</span>
        <h3 class="en">{p['name_en']}</h3>
        <h3 class="cn hidden">{p['name_cn']}</h3>
        <p class="desc en">{p['desc_en']}</p>
        <p class="desc cn hidden">{p['desc_cn']}</p>
        <div class="price-row"><span class="price">${usd_str}</span><small>USD</small></div>
        <div class="cny en">≈ ¥{cny_str} CNY</div>
        <div class="cny cn hidden">≈ ¥{cny_str} 人民币</div>
        <ul class="features en">{feats_en}</ul>
        <ul class="features cn hidden">{feats_cn}</ul>
        <a class="btn btn-primary en" href="#" onclick="alert('This is a preview. The live site has PayPal checkout.')">Buy Now — ${usd_str}</a>
        <a class="btn btn-primary cn hidden" href="#" onclick="alert('这是预览页面。正式网站支持PayPal支付。')">立即购买 — ¥{cny_str}</a>
      </div>'''

cards = ''.join(card_html(p) for p in PRODUCTS)

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PromptVault — AI Tools & Guides</title>
<style>
  :root {{
    --bg: #f9fafb; --card: #ffffff; --border: #e5e7eb;
    --text: #111827; --dim: #6b7280; --accent: #6c5ce7;
    --accent2: #8b7cf0; --green: #10b981; --pink: #ec4899; --orange: #f59e0b;
  }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background: var(--bg); color: var(--text); font-family: 'Inter','Segoe UI',system-ui,sans-serif; min-height:100vh; line-height:1.6; }}
  .container {{ max-width:1100px; margin:0 auto; padding:0 24px; }}

  nav {{ background:#fff; border-bottom:1px solid var(--border); padding:14px 0; position:sticky; top:0; z-index:100; box-shadow:0 1px 3px rgba(0,0,0,0.04); }}
  nav .container {{ display:flex; align-items:center; justify-content:space-between; }}
  .logo {{ font-size:22px; font-weight:800; color:var(--accent); letter-spacing:-0.5px; }}
  .lang-btns {{ display:flex; gap:8px; }}
  .lang-btn {{ padding:6px 14px; border-radius:6px; border:1px solid var(--border); background:#fff; color:var(--dim); cursor:pointer; font-size:13px; font-weight:600; transition:all 0.2s; }}
  .lang-btn.active {{ background:#f5f3ff; color:var(--accent); border-color:var(--accent); }}
  .lang-btn:hover:not(.active) {{ border-color:var(--accent); color:var(--accent); }}

  .hero {{ text-align:center; padding:80px 0 60px; background:linear-gradient(180deg, #f5f3ff 0%, #f9fafb 100%); }}
  .hero h1 {{ font-size:clamp(32px,5vw,48px); font-weight:900; letter-spacing:-1px; margin-bottom:16px; line-height:1.2; color:#0f172a; }}
  .hero .gradient {{ background:linear-gradient(135deg, #6c5ce7, #8b5cf6, #10b981); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }}
  .hero .sub {{ color:var(--dim); font-size:18px; max-width:600px; margin:0 auto; }}

  .trust {{ display:flex; justify-content:center; gap:48px; flex-wrap:wrap; padding:28px 0; background:#fff; border-bottom:1px solid var(--border); }}
  .trust-item {{ text-align:center; }}
  .trust-item .icon {{ font-size:22px; margin-bottom:4px; }}
  .trust-item .label {{ font-size:12px; color:var(--dim); font-weight:600; }}

  .products {{ padding:60px 0; }}
  .section-title {{ text-align:center; font-size:28px; font-weight:800; margin-bottom:8px; color:#0f172a; }}
  .section-sub {{ text-align:center; color:var(--dim); margin-bottom:40px; font-size:14px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(270px, 1fr)); gap:24px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:32px 28px; transition:all 0.3s; position:relative; display:flex; flex-direction:column; box-shadow:0 1px 3px rgba(0,0,0,0.04); }}
  .card:hover {{ border-color:var(--accent); transform:translateY(-4px); box-shadow:0 12px 30px rgba(0,0,0,0.08); }}
  .card.featured {{ border-color:var(--accent); border-width:2px; background:linear-gradient(160deg, #fff 0%, #f5f3ff 100%); }}
  .card.featured::before {{ content:attr(data-badge); position:absolute; top:-12px; right:20px; background:linear-gradient(135deg, var(--accent), var(--accent2)); color:#fff; font-size:10px; font-weight:700; padding:4px 12px; border-radius:6px; letter-spacing:0.5px; }}
  .card .icon {{ font-size:42px; margin-bottom:14px; display:block; }}
  .card h3 {{ font-size:19px; font-weight:700; margin-bottom:10px; color:#111827; }}
  .card .price-row {{ display:flex; align-items:baseline; gap:6px; margin:12px 0 4px; }}
  .card .price {{ font-size:32px; font-weight:800; color:#111827; }}
  .card .price small {{ font-size:14px; color:var(--dim); font-weight:500; }}
  .card .cny {{ color:var(--dim); font-size:13px; margin-bottom:16px; }}
  .card .desc {{ color:var(--dim); font-size:14px; margin-bottom:16px; line-height:1.65; flex:1; }}
  .card .features {{ list-style:none; margin-bottom:20px; }}
  .card .features li {{ padding:4px 0; font-size:13px; color:var(--dim); }}
  .card .features li::before {{ content:"✓ "; color:var(--green); font-weight:700; }}
  .btn {{ display:block; text-align:center; padding:14px 0; border-radius:10px; font-weight:700; font-size:15px; cursor:pointer; border:none; transition:all 0.2s; text-decoration:none; width:100%; }}
  .btn-primary {{ background:linear-gradient(135deg, var(--accent), var(--accent2)); color:#fff; }}
  .btn-primary:hover {{ transform:translateY(-1px); box-shadow:0 8px 25px rgba(108,92,231,0.35); }}

  .faq {{ padding:40px 0 60px; max-width:700px; margin:0 auto; }}
  .faq h2 {{ text-align:center; font-size:24px; margin-bottom:32px; color:#0f172a; }}
  .faq-item {{ background:#fff; border:1px solid var(--border); border-radius:10px; padding:20px 24px; margin-bottom:10px; box-shadow:0 1px 2px rgba(0,0,0,0.03); }}
  .faq-q {{ font-weight:700; font-size:15px; cursor:pointer; display:flex; justify-content:space-between; align-items:center; }}
  .faq-a {{ color:var(--dim); font-size:14px; margin-top:8px; line-height:1.7; display:none; }}
  .faq-a.open {{ display:block; }}
  .faq-q .arrow {{ transition:transform 0.2s; color:var(--accent); }}
  .faq-q.open .arrow {{ transform:rotate(180deg); }}

  footer {{ text-align:center; padding:32px 0; border-top:1px solid var(--border); color:var(--dim); font-size:12px; background:#fff; }}

  .hidden {{ display:none; }}

  @media (max-width:600px) {{
    .hero {{ padding:48px 0 32px; }}
    .trust {{ gap:24px; }}
    .grid {{ grid-template-columns:1fr; }}
  }}
</style>
</head>
<body>

<nav>
  <div class="container">
    <div class="logo">PromptVault</div>
    <div class="lang-btns">
      <button class="lang-btn active" onclick="switchLang('en')">EN</button>
      <button class="lang-btn" onclick="switchLang('cn')">中文</button>
    </div>
  </div>
</nav>

<section class="hero">
  <div class="container">
    <h1 class="en">AI Tools That <span class="gradient">Make Money</span></h1>
    <h1 class="cn hidden">用AI赚钱，从<span class="gradient">一份指南</span>开始</h1>
    <p class="sub en">Battle-tested AI prompts, startup playbooks, and monetization guides. One-time payment, lifetime access.</p>
    <p class="sub cn hidden">实测AI提示词、创业避坑指南、赚钱实战手册。一次购买，永久有效。</p>
  </div>
</section>

<div class="trust">
  <div class="trust-item"><div class="icon">🔒</div><div class="label en">Secure Payment</div><div class="label cn hidden">安全支付</div></div>
  <div class="trust-item"><div class="icon">⚡</div><div class="label en">Instant Download</div><div class="label cn hidden">即时下载</div></div>
  <div class="trust-item"><div class="icon">🔄</div><div class="label en">30-Day Refund</div><div class="label cn hidden">30天退款</div></div>
  <div class="trust-item"><div class="icon">📦</div><div class="label en">Lifetime Updates</div><div class="label cn hidden">永久更新</div></div>
</div>

<section class="products">
  <div class="container">
    <h2 class="section-title en">Digital Products</h2>
    <h2 class="section-title cn hidden">数字产品</h2>
    <p class="section-sub en">One-time purchase · Instant download · Lifetime access</p>
    <p class="section-sub cn hidden">一次购买 · 即时下载 · 永久有效</p>
    <div class="grid">
{cards}
    </div>
  </div>
</section>

<section class="faq">
  <h2 class="en">Frequently Asked Questions</h2>
  <h2 class="cn hidden">常见问题</h2>

  <div class="faq-item">
    <div class="faq-q" onclick="this.classList.toggle('open');this.nextElementSibling.classList.toggle('open')">
      <span class="en">What will I receive after payment?</span>
      <span class="cn hidden">付款后我会收到什么？</span>
      <span class="arrow">▼</span>
    </div>
    <div class="faq-a">
      <span class="en">You'll get a ZIP file containing all the digital products you purchased — prompts, playbooks, and guides in Markdown/PDF format. Instant download after payment confirmation.</span>
      <span class="cn hidden">你会收到一个ZIP压缩包，内含你购买的所有数字产品——提示词、指南、手册（Markdown/PDF格式）。付款确认后即时下载。</span>
    </div>
  </div>
  <div class="faq-item">
    <div class="faq-q" onclick="this.classList.toggle('open');this.nextElementSibling.classList.toggle('open')">
      <span class="en">Can I get a refund?</span>
      <span class="cn hidden">可以退款吗？</span>
      <span class="arrow">▼</span>
    </div>
    <div class="faq-a">
      <span class="en">Yes. 30-day no-questions-asked refund policy. If you're not satisfied for any reason, just reply to your order confirmation email and we'll refund you within 24 hours.</span>
      <span class="cn hidden">可以。30天无理由退款。如果不满意，只需回复订单确认邮件，24小时内退款。</span>
    </div>
  </div>
  <div class="faq-item">
    <div class="faq-q" onclick="this.classList.toggle('open');this.nextElementSibling.classList.toggle('open')">
      <span class="en">What payment methods do you accept?</span>
      <span class="cn hidden">支持哪些支付方式？</span>
      <span class="arrow">▼</span>
    </div>
    <div class="faq-a">
      <span class="en">We accept PayPal, which supports Visa, Mastercard, Amex, and most international debit/credit cards. You don't need a PayPal account to pay by card.</span>
      <span class="cn hidden">我们接受PayPal支付，支持Visa、Mastercard、Amex及大部分国际借记卡/信用卡。无需PayPal账户也可用卡支付。</span>
    </div>
  </div>
  <div class="faq-item">
    <div class="faq-q" onclick="this.classList.toggle('open');this.nextElementSibling.classList.toggle('open')">
      <span class="en">Will I receive future updates?</span>
      <span class="cn hidden">以后更新要另外付费吗？</span>
      <span class="arrow">▼</span>
    </div>
    <div class="faq-a">
      <span class="en">All updates are free for life. When we add new prompts or case studies, you can re-download the latest version from your download page anytime.</span>
      <span class="cn hidden">所有更新永久免费。我们添加新提示词或案例后，你可以随时从下载页面重新获取最新版本。</span>
    </div>
  </div>
</section>

<footer>
  <div class="container">
    <p>&copy; 2026 PromptVault. All rights reserved. | Secure payments via PayPal</p>
  </div>
</footer>

<script>
function switchLang(lang) {{
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.en, .cn').forEach(el => {{
    if (el.classList.contains('en')) el.classList.toggle('hidden', lang !== 'en');
    if (el.classList.contains('cn')) el.classList.toggle('hidden', lang !== 'cn');
  }});
  document.querySelectorAll('.lang-btn').forEach(b => {{
    if ((lang==='en' && b.textContent.trim()==='EN') || (lang==='cn' && b.textContent.trim()==='中文')) {{
      b.classList.add('active');
    }}
  }});
}}
</script>

</body>
</html>'''

out = Path(__file__).parent / "preview.html"
out.write_text(HTML, encoding="utf-8")
print(f"OK — {len(HTML)} bytes → {out}")
