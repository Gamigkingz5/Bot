import asyncio
import requests
from playwright.async_api import async_playwright

BOT_TOKEN = "9130472340:AAGGIf3dsojoam_67SWoQ2yn6cNcFfoueis"
CHAT_ID = "7955605042"

async def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message})

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await (await browser.new_context(user_agent="Mozilla/5.0")).new_page()
        await page.goto("https://privatekeys.pw/keys/bitcoin")

        for i in range(100):
            try:
                await page.click("text=Random")
                await asyncio.sleep(2)
                page_url = await page.url()

                balance_text = await page.inner_text("span.balance")
                if "0.00000000" not in balance_text and "0" not in balance_text:
                    await send_telegram_message(f"Balance Found! {balance_text}\nLink: {page_url}")
                else:
                    print(f"Attempt {i+1}: Zero balance")
            except Exception as e:
                print(f"Error: {e}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
