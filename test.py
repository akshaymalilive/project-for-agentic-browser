import asyncio
from playwright.async_api import async_playwright

async def debug_amazon():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # Keep headless=False to see what's happening
        page = await browser.new_page()
        
        print("Going to Amazon...")
        await page.goto("https://amazon.com", wait_until="networkidle")
        
        # Check what URL we actually landed on
        current_url = page.url
        print(f"Current URL: {current_url}")
        
        # Take a screenshot to see what's on the page
        await page.screenshot(path="debug_amazon.png")
        print("Screenshot saved as debug_amazon.png")
        
        # Check if search box exists with different selectors
        selectors_to_try = [
            "#twotabsearchtextbox",
            "[name='field-keywords']",
            "input[placeholder*='Search']",
            "[role='searchbox']",
            ".nav-input",
            "#nav-search input"
        ]
        
        for selector in selectors_to_try:
            try:
                element = await page.wait_for_selector(selector, timeout=2000)
                if element:
                    print(f"✅ Found element with selector: {selector}")
                    
                    # Get element info
                    tag_name = await element.evaluate("el => el.tagName")
                    id_attr = await element.get_attribute("id")
                    name_attr = await element.get_attribute("name")
                    placeholder = await element.get_attribute("placeholder")
                    
                    print(f"   Tag: {tag_name}")
                    print(f"   ID: {id_attr}")
                    print(f"   Name: {name_attr}")
                    print(f"   Placeholder: {placeholder}")
                    break
            except:
                print(f"❌ Could not find element with selector: {selector}")
        
        # Check page title to confirm we're on the right page
        title = await page.title()
        print(f"Page title: {title}")
        
        # Wait a bit so you can see the browser
        await page.wait_for_timeout(10000)
        await browser.close()

asyncio.run(debug_amazon())