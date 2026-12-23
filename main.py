import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        await page.goto("https://privatekeys.pw/keys/bitcoin")

        for i in range(10): # 10 बार कोशिश करेगा
            try:
                # 'Random' बटन पर क्लिक करें
                await page.click("text=Random")
                await asyncio.sleep(2)

                # यहाँ से आप पहले एड्रेस का बैलेंस चेक कर सकते हैं
                print(f"Attempt {i+1} done")
            except Exception as e:
                print(f"Error: {e}")
            await asyncio.sleep(1)—
