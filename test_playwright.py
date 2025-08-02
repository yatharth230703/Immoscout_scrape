#!/usr/bin/env python3
"""
Test Playwright Installation
============================
Simple test script to verify Playwright is working correctly.
"""

import asyncio
from playwright.async_api import async_playwright
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def test_playwright():
    """Test basic Playwright functionality."""
    
    logger.info("🧪 Testing Playwright installation...")
    
    try:
        async with async_playwright() as p:
            # Test browser launch
            browser = await p.chromium.launch(headless=True)
            logger.info("✅ Browser launched successfully")
            
            # Test page creation
            page = await browser.new_page()
            logger.info("✅ Page created successfully")
            
            # Test navigation
            await page.goto("https://www.google.com", timeout=10000)
            logger.info("✅ Navigation successful")
            
            # Test screenshot
            await page.screenshot(path="test_screenshot.png")
            logger.info("✅ Screenshot taken successfully")
            
            # Cleanup
            await page.close()
            await browser.close()
            logger.info("✅ Cleanup completed")
            
        logger.info("🎉 All Playwright tests passed!")
        return True
        
    except Exception as e:
        logger.error(f"❌ Playwright test failed: {e}")
        return False

async def main():
    """Main test function."""
    
    logger.info("🚀 Starting Playwright test...")
    
    success = await test_playwright()
    
    if success:
        logger.info("✅ Playwright is ready to use!")
        logger.info("📝 You can now run the main stealth script: python playwright_Stealth_try.py")
    else:
        logger.error("❌ Playwright test failed. Please check your installation.")
        logger.info("💡 Try running: playwright install")

if __name__ == "__main__":
    asyncio.run(main()) 