"""
PromptVault i18n — 5语言翻译表 (EN, CN, ID, VI, TH)
模板中用 {{ T('key', lang) }} 引用
"""
from copy import deepcopy

TRANSLATIONS = {
    # ── 导航 / 通用 ──
    "store": {
        "en": "Store", "cn": "商店", "id": "Toko", "vi": "Cửa hàng", "th": "ร้านค้า"
    },
    "blog": {
        "en": "Blog", "cn": "博客", "id": "Blog", "vi": "Blog", "th": "บล็อก"
    },
    "home": {
        "en": "Home", "cn": "首页", "id": "Beranda", "vi": "Trang chủ", "th": "หน้าแรก"
    },

    # ── 首页 ──
    "hero_title": {
        "en": "AI Digital Products · Micro Prices · Real Value",
        "cn": "AI数字产品 · 微定价 · 真价值",
        "id": "Produk Digital AI · Harga Mikro · Nilai Nyata",
        "vi": "Sản phẩm số AI · Giá siêu nhỏ · Giá trị thực",
        "th": "สินค้าดิจิทัล AI · ราคาย่อมเยา · คุณค่าจริง"
    },
    "hero_subtitle": {
        "en": "Prompts, playbooks, startup lessons — all under $5. Instant download. No subscriptions.",
        "cn": "提示词、赚钱手册、创业避坑指南——全部低于¥35，即时下载，无需订阅。",
        "id": "Prompt, playbook, pelajaran startup — semua di bawah $5. Unduh instan. Tanpa langganan.",
        "vi": "Prompt, playbook, bài học khởi nghiệp — tất cả dưới $5. Tải xuống ngay. Không đăng ký.",
        "th": "พร้อมท์, คู่มือ, บทเรียนสตาร์ทอัพ — ทั้งหมดต่ำกว่า $5 ดาวน์โหลดทันที ไม่มีสมาชิก"
    },
    "products_title": {
        "en": "Products",
        "cn": "产品",
        "id": "Produk",
        "vi": "Sản phẩm",
        "th": "สินค้า"
    },
    "buy_now": {
        "en": "Buy Now",
        "cn": "立即购买",
        "id": "Beli Sekarang",
        "vi": "Mua Ngay",
        "th": "ซื้อเลย"
    },
    "best_value": {
        "en": "Best Value",
        "cn": "最超值",
        "id": "Nilai Terbaik",
        "vi": "Giá trị nhất",
        "th": "คุ้มที่สุด"
    },
    "instant_download": {
        "en": "Instant Download",
        "cn": "即时下载",
        "id": "Unduh Instan",
        "vi": "Tải xuống ngay",
        "th": "ดาวน์โหลดทันที"
    },
    "no_subscription": {
        "en": "One-time Payment",
        "cn": "一次性付款",
        "id": "Pembayaran Sekali",
        "vi": "Thanh toán một lần",
        "th": "จ่ายครั้งเดียว"
    },
    "lifetime_access": {
        "en": "Lifetime Access",
        "cn": "永久使用",
        "id": "Akses Seumur Hidup",
        "vi": "Truy cập trọn đời",
        "th": "เข้าถึงตลอดชีพ"
    },

    # ── 信任栏 ──
    "trust_digital_goods": {
        "en": "Digital Goods · No Refunds",
        "cn": "数字商品 · 售出不退",
        "id": "Barang Digital · Tidak Ada Pengembalian",
        "vi": "Hàng kỹ thuật số · Không hoàn tiền",
        "th": "สินค้าดิจิทัล · ไม่มีการคืนเงิน"
    },
    "trust_instant_delivery": {
        "en": "Instant ZIP Delivery",
        "cn": "即时ZIP交付",
        "id": "Pengiriman ZIP Instan",
        "vi": "Giao ZIP tức thì",
        "th": "จัดส่ง ZIP ทันที"
    },
    "trust_paypal": {
        "en": "PayPal Secure",
        "cn": "PayPal安全保障",
        "id": "PayPal Aman",
        "vi": "PayPal Bảo mật",
        "th": "PayPal ปลอดภัย"
    },
    "trust_support": {
        "en": "Email Support",
        "cn": "邮件支持",
        "id": "Dukungan Email",
        "vi": "Hỗ trợ Email",
        "th": "สนับสนุนทางอีเมล"
    },

    # ── 价格标签 ──
    "price_label": {
        "en": "USD", "cn": "美元", "id": "USD", "vi": "USD", "th": "USD"
    },

    # ── 产品详情 ──
    "whats_inside": {
        "en": "What's Inside",
        "cn": "包含内容",
        "id": "Apa Isinya",
        "vi": "Bên trong có gì",
        "th": "มีอะไรข้างใน"
    },
    "features": {
        "en": "Features",
        "cn": "特点",
        "id": "Fitur",
        "vi": "Tính năng",
        "th": "คุณสมบัติ"
    },

    # ── FAQ ──
    "faq_title": {
        "en": "FAQ",
        "cn": "常见问题",
        "id": "Pertanyaan Umum",
        "vi": "Câu hỏi thường gặp",
        "th": "คำถามที่พบบ่อย"
    },
    "faq_q1": {
        "en": "What will I receive?",
        "cn": "我会收到什么？",
        "id": "Apa yang akan saya terima?",
        "vi": "Tôi sẽ nhận được gì?",
        "th": "ฉันจะได้รับอะไร?"
    },
    "faq_a1": {
        "en": "A ZIP file with the complete product. Instant download after payment.",
        "cn": "一个包含完整产品的ZIP文件，付款后即时下载。",
        "id": "File ZIP berisi produk lengkap. Unduh instan setelah pembayaran.",
        "vi": "Một file ZIP chứa sản phẩm đầy đủ. Tải xuống ngay sau khi thanh toán.",
        "th": "ไฟล์ ZIP ที่มีสินค้าครบถ้วน ดาวน์โหลดทันทีหลังชำระเงิน"
    },
    "faq_q2": {
        "en": "Can I get a refund?",
        "cn": "可以退款吗？",
        "id": "Bisa refund?",
        "vi": "Có được hoàn tiền không?",
        "th": "ขอคืนเงินได้ไหม?"
    },
    "faq_a2": {
        "en": "Due to the digital nature of our products, all sales are final. No refunds. Please read the description carefully before purchasing.",
        "cn": "数字商品特性，售出一律不退。请购买前仔细阅读产品说明。",
        "id": "Karena sifat produk digital, semua penjualan bersifat final. Tidak ada pengembalian. Silakan baca deskripsi dengan teliti sebelum membeli.",
        "vi": "Do tính chất kỹ thuật số, tất cả giao dịch là cuối cùng. Không hoàn tiền. Vui lòng đọc kỹ mô tả trước khi mua.",
        "th": "เนื่องจากเป็นสินค้าดิจิทัล การขายทั้งหมดถือเป็นที่สิ้นสุด ไม่มีการคืนเงิน กรุณาอ่านรายละเอียดให้ดีก่อนซื้อ"
    },
    "faq_q3": {
        "en": "How do I pay?",
        "cn": "如何支付？",
        "id": "Bagaimana cara bayar?",
        "vi": "Làm sao để thanh toán?",
        "th": "ชำระเงินอย่างไร?"
    },
    "faq_a3": {
        "en": "We use PayPal. You can pay with any credit/debit card or PayPal account.",
        "cn": "使用PayPal支付，支持信用卡/借记卡或PayPal账户。",
        "id": "Kami menggunakan PayPal. Anda bisa bayar dengan kartu kredit/debit atau akun PayPal.",
        "vi": "Chúng tôi dùng PayPal. Bạn có thể thanh toán bằng thẻ tín dụng/ghi nợ hoặc tài khoản PayPal.",
        "th": "เราใช้ PayPal คุณสามารถชำระด้วยบัตรเครดิต/เดบิตหรือบัญชี PayPal"
    },
    "faq_q4": {
        "en": "Can I resell these products?",
        "cn": "可以转售吗？",
        "id": "Boleh dijual kembali?",
        "vi": "Có được bán lại không?",
        "th": "ขายต่อได้ไหม?"
    },
    "faq_a4": {
        "en": "Personal use only. Redistribution or resale is not allowed.",
        "cn": "仅限个人使用，禁止转售或二次分发。",
        "id": "Hanya untuk penggunaan pribadi. Dilarang mendistribusikan ulang atau menjual kembali.",
        "vi": "Chỉ dùng cá nhân. Không được phân phối lại hoặc bán lại.",
        "th": "สำหรับใช้ส่วนตัวเท่านั้น ห้ามแจกจ่ายหรือขายต่อ"
    },

    # ── Footer ──
    "footer_text": {
        "en": "Digital goods, no refunds",
        "cn": "数字商品，售出不退",
        "id": "Barang digital, tidak ada pengembalian",
        "vi": "Hàng kỹ thuật số, không hoàn tiền",
        "th": "สินค้าดิจิทัล ไม่มีการคืนเงิน"
    },
    "footer_contact": {
        "en": "Contact: promptvault.store@gmail.com",
        "cn": "联系：promptvault.store@gmail.com",
        "id": "Kontak: promptvault.store@gmail.com",
        "vi": "Liên hệ: promptvault.store@gmail.com",
        "th": "ติดต่อ: promptvault.store@gmail.com"
    },

    # ── Blog ──
    "blog_title": {
        "en": "Blog",
        "cn": "博客",
        "id": "Blog",
        "vi": "Blog",
        "th": "บล็อก"
    },
    "blog_subtitle": {
        "en": "AI monetization, prompt tips, startup lessons — real insights",
        "cn": "AI赚钱、提示词技巧、创业经验 — 干货文章",
        "id": "Monetisasi AI, tips prompt, pelajaran startup — wawasan nyata",
        "vi": "Kiếm tiền AI, mẹo prompt, bài học khởi nghiệp — kiến thức thực tế",
        "th": "การสร้างรายได้ด้วย AI, เคล็ดลับพร้อมท์, บทเรียนสตาร์ทอัพ — ข้อมูลจริง"
    },
    "blog_no_posts": {
        "en": "No posts yet. Check back soon!",
        "cn": "暂无文章，敬请期待",
        "id": "Belum ada artikel. Kunjungi lagi nanti!",
        "vi": "Chưa có bài viết. Quay lại sớm nhé!",
        "th": "ยังไม่มีบทความ กลับมาใหม่เร็วๆ นี้!"
    },

    # ── Blog Post ──
    "blog_cta_title": {
        "en": "Want the full package?",
        "cn": "想获取完整内容？",
        "id": "Ingin paket lengkapnya?",
        "vi": "Muốn trọn bộ đầy đủ?",
        "th": "ต้องการแพ็คเกจเต็มไหม?"
    },
    "blog_cta_desc": {
        "en": "This article is based on our digital product — with way more tips and case studies inside.",
        "cn": "这篇文章的内容来自我们的数字产品，包含更多实用技巧和案例。",
        "id": "Artikel ini berdasarkan produk digital kami — dengan lebih banyak tips dan studi kasus di dalamnya.",
        "vi": "Bài viết này dựa trên sản phẩm số của chúng tôi — với nhiều mẹo và case study hơn bên trong.",
        "th": "บทความนี้อ้างอิงจากสินค้าดิจิทัลของเรา — มีเคล็ดลับและกรณีศึกษาเพิ่มเติมอีกมากมายภายใน"
    },
    "blog_browse_products": {
        "en": "Browse Products",
        "cn": "查看产品",
        "id": "Lihat Produk",
        "vi": "Xem Sản phẩm",
        "th": "ดูสินค้า"
    },

    # ── Download ──
    "payment_confirmed": {
        "en": "Payment Confirmed",
        "cn": "付款确认",
        "id": "Pembayaran Dikonfirmasi",
        "vi": "Thanh toán Đã Xác nhận",
        "th": "ยืนยันการชำระเงิน"
    },
    "download_zip": {
        "en": "Download ZIP",
        "cn": "下载 ZIP",
        "id": "Unduh ZIP",
        "vi": "Tải ZIP",
        "th": "ดาวน์โหลด ZIP"
    },
    "back_to_store": {
        "en": "Back to Store",
        "cn": "返回商店",
        "id": "Kembali ke Toko",
        "vi": "Quay lại Cửa hàng",
        "th": "กลับไปที่ร้านค้า"
    },
    "download_info": {
        "en": "Digital goods · No refunds · Bookmark to re-download",
        "cn": "数字商品售出不退 · 收藏页面随时重新下载",
        "id": "Barang digital · Tidak ada refund · Bookmark untuk unduh ulang",
        "vi": "Hàng kỹ thuật số · Không hoàn tiền · Đánh dấu để tải lại",
        "th": "สินค้าดิจิทัล · ไม่คืนเงิน · บุ๊กมาร์กเพื่อดาวน์โหลดซ้ำ"
    },

    # ── 产品名称（双语 → 五语）──
    "product_ai_prompts_name": {
        "en": "500+ AI Art Prompts",
        "cn": "AI绘画提示词合集",
        "id": "500+ Prompt Seni AI",
        "vi": "500+ Prompt Nghệ thuật AI",
        "th": "500+ พร้อมท์ศิลปะ AI"
    },
    "product_startup_name": {
        "en": "AI Startup Failure Playbook",
        "cn": "AI创业避坑指南",
        "id": "Playbook Kegagalan Startup AI",
        "vi": "Cẩm nang Thất bại Startup AI",
        "th": "คู่มือความล้มเหลวสตาร์ทอัพ AI"
    },
    "product_money_name": {
        "en": "AI Money-Making Playbook",
        "cn": "AI赚钱实战手册",
        "id": "Playbook Cuan AI",
        "vi": "Cẩm nang Kiếm tiền AI",
        "th": "คู่มือทำเงินด้วย AI"
    },
    "product_bundle_name": {
        "en": "Complete AI Bundle",
        "cn": "AI全套合集",
        "id": "Paket Lengkap AI",
        "vi": "Bộ Trọn gói AI",
        "th": "แพ็คเกจ AI ครบชุด"
    },
    # Bundle bonus text
    "bundle_bonus": {
        "en": "+ Bonus: 50 YouTube Scripts",
        "cn": "+ 赠品：50个YouTube视频脚本",
        "id": "+ Bonus: 50 Skrip YouTube",
        "vi": "+ Tặng: 50 Kịch bản YouTube",
        "th": "+ โบนัส: 50 สคริปต์ YouTube"
    },
    "bundle_save": {
        "en": "Save 30% vs buying separately",
        "cn": "比单买省30%",
        "id": "Hemat 30% dibanding beli terpisah",
        "vi": "Tiết kiệm 30% so với mua lẻ",
        "th": "ประหยัด 30% เมื่อเทียบกับซื้อแยก"
    },
}

# ── 产品描述（每个产品 × 5种语言）──
PRODUCT_DESCRIPTIONS = {
    "ai_prompts_505": {
        "desc": {
            "en": "505 hand-tested prompts. Bilingual CN/EN. Works with Midjourney, Stable Diffusion, DALL-E, Leonardo AI. 18 style categories — photorealism, anime, cyberpunk, ink wash, pixel art, food, product shots, and more.",
            "cn": "505条实测AI绘画提示词，中英双语，18种风格（写实、二次元、赛博朋克、水墨、像素、美食、产品摄影等），兼容Midjourney/Stable Diffusion/DALL-E，附赠免费AI工具推荐。",
            "id": "505 prompt teruji. Dua bahasa CN/EN. Kompatibel dengan Midjourney, Stable Diffusion, DALL-E, Leonardo AI. 18 kategori gaya — fotorealisme, anime, cyberpunk, lukisan tinta, pixel art, makanan, foto produk, dan lainnya.",
            "vi": "505 prompt đã kiểm chứng. Song ngữ CN/EN. Tương thích Midjourney, Stable Diffusion, DALL-E, Leonardo AI. 18 danh mục phong cách — chân thực, anime, cyberpunk, tranh mực, pixel art, ẩm thực, chụp sản phẩm, v.v.",
            "th": "505 พร้อมท์ที่ทดสอบแล้ว สองภาษา CN/EN ใช้ได้กับ Midjourney, Stable Diffusion, DALL-E, Leonardo AI 18 หมวดหมู่สไตล์ — เหมือนจริง, อนิเมะ, ไซเบอร์พังค์, ภาพวาดหมึก, พิกเซลอาร์ต, อาหาร, ภาพสินค้า และอื่นๆ"
        },
        "features": {
            "en": ["505 tested prompts", "18 style categories", "Bilingual Chinese + English", "MJ / SD / DALL-E compatible", "Free lifetime updates"],
            "cn": ["505条实测提示词", "18种风格分类", "中英双语对照", "全平台通用", "永久免费更新"],
            "id": ["505 prompt teruji", "18 kategori gaya", "Dua bahasa China + Inggris", "Kompatibel MJ/SD/DALL-E", "Update gratis seumur hidup"],
            "vi": ["505 prompt đã kiểm chứng", "18 danh mục phong cách", "Song ngữ Trung + Anh", "Tương thích MJ/SD/DALL-E", "Cập nhật miễn phí trọn đời"],
            "th": ["505 พร้อมท์ที่ทดสอบแล้ว", "18 หมวดหมู่สไตล์", "สองภาษา จีน + อังกฤษ", "ใช้ได้กับ MJ/SD/DALL-E", "อัปเดตฟรีตลอดชีพ"]
        },
    },
    "ai_startup_playbook": {
        "desc": {
            "en": "5,522 real startup post-mortems analyzed. 5 fatal death patterns every founder must know. 30 classic case studies with actionable checklists. Based on real cases with $300M+ in combined losses.",
            "cn": "分析5522个真实创业失败案例，提炼5大死亡模式，30个经典案例精讲，附行动清单。基于真实的3亿美元教训——在你烧钱之前，先看看别人怎么烧没的。",
            "id": "5.522 post-mortem startup nyata dianalisis. 5 pola kematian fatal yang harus diketahui setiap pendiri. 30 studi kasus klasik dengan checklist aksi. Berdasarkan kasus nyata dengan kerugian gabungan $300M+.",
            "vi": "5.522 bài học thất bại startup thực tế được phân tích. 5 kiểu chết phổ biến mọi founder phải biết. 30 case study kinh điển kèm danh sách hành động. Dựa trên các vụ thất bại thực với tổng thiệt hại $300M+.",
            "th": "วิเคราะห์ 5,522 การชันสูตรสตาร์ทอัพจริง 5 รูปแบบความตายที่ผู้ก่อตั้งทุกคนต้องรู้ 30 กรณีศึกษาคลาสสิกพร้อมรายการตรวจสอบที่นำไปใช้ได้ อ้างอิงจากกรณีจริงที่สูญเสียรวมกันกว่า $300M+"
        },
        "features": {
            "en": ["5 Death Patterns analyzed", "30 classic case studies", "Actionable checklists", "$300M+ lessons distilled", "PDF + Markdown formats"],
            "cn": ["5大失败模式深度解析", "30个经典案例", "可执行避坑清单", "300M美元教训总结", "PDF + Markdown双格式"],
            "id": ["5 Pola Kematian dianalisis", "30 studi kasus klasik", "Checklist yang bisa ditindaklanjuti", "Pelajaran $300M+ disaring", "Format PDF + Markdown"],
            "vi": ["5 Kiểu thất bại được phân tích", "30 case study kinh điển", "Danh sách hành động cụ thể", "Bài học $300M+ được đúc kết", "Định dạng PDF + Markdown"],
            "th": ["วิเคราะห์ 5 รูปแบบความตาย", "30 กรณีศึกษาคลาสสิก", "รายการตรวจสอบที่นำไปใช้ได้", "บทเรียน $300M+ ที่กลั่นกรองแล้ว", "รูปแบบ PDF + Markdown"]
        },
    },
    "ai_money_playbook": {
        "desc": {
            "en": "3 proven AI monetization paths: eCommerce cross-border, SaaS from 0 to 1, AI content business. Real revenue numbers, step-by-step SOPs, tool recommendations. All battle-tested by real makers.",
            "cn": "3条验证过的AI赚钱路径：跨境电商（Shopee/Lazada/OZON实操）、AI SaaS从0到1、AI内容变现，含真实收入数据、操作SOP、工具清单。不是理论，是做出来的。",
            "id": "3 jalur monetisasi AI teruji: eCommerce lintas batas, SaaS dari 0 ke 1, bisnis konten AI. Data pendapatan nyata, SOP langkah demi langkah, rekomendasi tools. Semua sudah diuji oleh pelaku nyata.",
            "vi": "3 con đường kiếm tiền AI đã chứng minh: eCommerce xuyên biên giới, SaaS từ 0 đến 1, kinh doanh nội dung AI. Số liệu doanh thu thực, SOP từng bước, gợi ý công cụ. Tất cả đã được kiểm chứng bởi người làm thực tế.",
            "th": "3 เส้นทางสร้างรายได้ด้วย AI ที่พิสูจน์แล้ว: อีคอมเมิร์ซข้ามพรมแดน, SaaS จาก 0 ถึง 1, ธุรกิจเนื้อหา AI ตัวเลขรายได้จริง, SOP ทีละขั้นตอน, คำแนะนำเครื่องมือ ทั้งหมดผ่านการทดสอบโดยผู้ทำจริง"
        },
        "features": {
            "en": ["AI + eCommerce strategy", "AI + SaaS from 0 to 1", "AI + Content monetization", "Real revenue numbers", "Step-by-step SOPs + tools"],
            "cn": ["AI+电商出海全流程", "AI+SaaS零基础起步", "AI+内容变现实操", "真实收入数据公开", "完整SOP+工具推荐"],
            "id": ["Strategi AI + eCommerce", "AI + SaaS dari 0 ke 1", "AI + Monetisasi konten", "Data pendapatan nyata", "SOP langkah demi langkah + tools"],
            "vi": ["Chiến lược AI + eCommerce", "AI + SaaS từ 0 đến 1", "AI + Kiếm tiền nội dung", "Số liệu doanh thu thực", "SOP từng bước + công cụ"],
            "th": ["กลยุทธ์ AI + อีคอมเมิร์ซ", "AI + SaaS จาก 0 ถึง 1", "AI + การสร้างรายได้จากเนื้อหา", "ตัวเลขรายได้จริง", "SOP ทีละขั้นตอน + เครื่องมือ"]
        },
    },
    "ai_bundle": {
        "desc": {
            "en": "All 3 products + exclusive bonus: 50 YouTube video scripts for AI content creators. Everything you need to start an AI-powered side business — from prompts, to startup lessons, to monetization playbooks.",
            "cn": "打包以上全部3个产品 + 独家赠品：50个YouTube视频脚本模板。从AI绘画到创业避坑到赚钱实操，一套搞定AI副业所需的一切。比单买省30%。",
            "id": "Semua 3 produk + bonus eksklusif: 50 skrip video YouTube untuk kreator konten AI. Semua yang Anda butuhkan untuk memulai bisnis sampingan AI — dari prompt, pelajaran startup, hingga playbook monetisasi.",
            "vi": "Tất cả 3 sản phẩm + quà tặng độc quyền: 50 kịch bản video YouTube cho nhà sáng tạo nội dung AI. Mọi thứ bạn cần để bắt đầu kinh doanh phụ với AI — từ prompt, bài học startup, đến cẩm nang kiếm tiền.",
            "th": "ทั้ง 3 สินค้า + โบนัสพิเศษ: 50 สคริปต์วิดีโอ YouTube สำหรับครีเอเตอร์เนื้อหา AI ทุกสิ่งที่คุณต้องการเพื่อเริ่มธุรกิจเสริมด้วย AI — จากพร้อมท์, บทเรียนสตาร์ทอัพ, ถึงคู่มือสร้างรายได้"
        },
        "features": {
            "en": ["500+ AI Prompts ($0.99)", "AI Startup Playbook ($1.99)", "AI Money Playbook ($2.99)", "Bonus: 50 YT video scripts", "Save 30% vs buying separately"],
            "cn": ["AI绘画提示词合集", "AI创业避坑指南", "AI赚钱实战手册", "赠品：50个视频脚本", "比单买省30%"],
            "id": ["500+ Prompt AI ($0.99)", "Playbook Startup AI ($1.99)", "Playbook Cuan AI ($2.99)", "Bonus: 50 skrip video YT", "Hemat 30% vs beli terpisah"],
            "vi": ["500+ Prompt AI ($0.99)", "Cẩm nang Startup AI ($1.99)", "Cẩm nang Kiếm tiền AI ($2.99)", "Tặng: 50 kịch bản video YT", "Tiết kiệm 30% so với mua lẻ"],
            "th": ["500+ พร้อมท์ AI ($0.99)", "คู่มือสตาร์ทอัพ AI ($1.99)", "คู่มือทำเงิน AI ($2.99)", "โบนัส: 50 สคริปต์วิดีโอ YT", "ประหยัด 30% vs ซื้อแยก"]
        },
    },
}


def get_text(key, lang="en"):
    """获取翻译文本"""
    table = TRANSLATIONS.get(key, {})
    return table.get(lang, table.get("en", key))


def get_product_desc(product_id, lang="en"):
    """获取产品描述"""
    pd = PRODUCT_DESCRIPTIONS.get(product_id, {})
    return pd.get("desc", {}).get(lang, pd.get("desc", {}).get("en", ""))


def get_product_features(product_id, lang="en"):
    """获取产品特性列表"""
    pd = PRODUCT_DESCRIPTIONS.get(product_id, {})
    return pd.get("features", {}).get(lang, pd.get("features", {}).get("en", []))


def get_product_name(product_id, lang="en"):
    """获取产品名称"""
    key_map = {
        "ai_prompts_505": "product_ai_prompts_name",
        "ai_startup_playbook": "product_startup_name",
        "ai_money_playbook": "product_money_name",
        "ai_bundle": "product_bundle_name",
    }
    key = key_map.get(product_id, "")
    return get_text(key, lang) if key else ""
