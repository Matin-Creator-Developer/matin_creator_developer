import os

fa_card = """
            <!-- Hunter Bot -->
            <article class="ui-card reveal">
                <h2>🎯 شکارچی بازار (Hunter Bot)</h2>
                <p>
                    ربات هوشمند و ۲۴ ساعته رصد لحظه‌ای قیمت ارزهای جهانی، طلای ۱۸ و ۲۴ عیار، سکه، نقره و رمزارزهای مهم. مجهز به سیستم هشدار خودکار (قیمت هدف و حساسیت به گرونی/ارزونی) روی زیرساخت Serverless کلودفلر.
                </p>
                <div class="skill-tags" style="margin-top:14px;">
                    <span class="skill-tag">Cloudflare Workers</span>
                    <span class="skill-tag">D1 SQLite</span>
                    <span class="skill-tag">Telegram & Bale</span>
                    <span class="skill-tag">Cron Triggers</span>
                </div>
                <div class="btn-row">
                    <a href="https://t.me/Dollar_Extract_Bot" target="_blank" class="action-btn" style="background:#229ED9;color:#fff;">
                        <img src="telegram.png" alt="تلگرام" class="store-icon" onerror="this.style.display='none'"> ربات تلگرام
                    </a>
                    <a href="https://ble.ir/dollar_hunter_bot" target="_blank" class="action-btn" style="background:#00B894;color:#fff;">
                        <img src="bale.png" alt="بله" class="store-icon" onerror="this.style.display='none'"> ربات بله (بدون فیلترشکن)
                    </a>
                </div>
            </article>"""

en_card = """
            <!-- Hunter Bot -->
            <article class="ui-card reveal">
                <h2>🎯 Hunter Bot</h2>
                <p>
                    A 24/7 serverless financial monitoring bot for Telegram and Bale. Tracks live global currencies, 18K/24K gold, silver, and top cryptocurrencies with automated target-price and volatility alerts every 5 minutes.
                </p>
                <div class="skill-tags" style="margin-top:14px;">
                    <span class="skill-tag">Cloudflare Workers</span>
                    <span class="skill-tag">D1 SQLite</span>
                    <span class="skill-tag">Telegram & Bale</span>
                    <span class="skill-tag">Serverless</span>
                </div>
                <div class="btn-row">
                    <a href="https://t.me/Dollar_Extract_Bot" target="_blank" class="action-btn" style="background:#229ED9;color:#fff;">
                        <img src="telegram.png" alt="Telegram" class="store-icon" onerror="this.style.display='none'"> Telegram Bot
                    </a>
                    <a href="https://ble.ir/dollar_hunter_bot" target="_blank" class="action-btn" style="background:#00B894;color:#fff;">
                        <img src="bale.png" alt="Bale" class="store-icon" onerror="this.style.display='none'"> Bale Bot
                    </a>
                </div>
            </article>"""

def inject_card(filename, card_html):
    if not os.path.exists(filename):
        print(f"❌ فایل {filename} پیدا نشد!")
        return

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    if "<!-- Hunter Bot -->" in content:
        print(f"⚠️ کارت Hunter Bot قبلاً توی {filename} اضافه شده!")
        return

    target = "        </section>\n    </main>"
    if target not in content:
        print(f"❌ ساختار {filename} با الگو نخوند، هیچی تغییر نکرد.")
        return

    new_content = content.replace(target, f"{card_html}\n{target}", 1)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"✅ کارت Hunter Bot با موفقیت به {filename} اضافه شد!")

inject_card("fa.projects.html", fa_card)
inject_card("en.projects.html", en_card)
