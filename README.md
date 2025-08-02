# ImmoScout24 Scraping Challenge 🏠

## 🎯 Challenge Description

**Goal:** Successfully scrape property listings from ImmoScout24.de

**Target URLs:**
- München: `https://www.immobilienscout24.de/Suche/de/bayern/muenchen/wohnung-kaufen`
- Hamburg: `https://www.immobilienscout24.de/Suche/de/hamburg/hamburg/wohnung-kaufen`

## 🚫 Current Issues

We've tried multiple approaches but ImmoScout24 has extremely strong bot detection:

| Method | Status | Issue |
|--------|--------|-------|
| Selenium + Stealth | ❌ Failed | Bot detection |
| Playwright | ❌ Failed | Timeout |
| Direct Requests | ❌ Failed | HTTP 401 |
| Proxy Rotation | ❌ Failed | HTTP 401 |
| Undetected ChromeDriver | ❌ Failed | Bot detection |
| 2Captcha Integration | ❌ Failed | No captchas found |

## 🔧 Available Tools

### 2Captcha API
- **API Key:** `4574945528e323db2fa0aa132212048d`
- **Services:** reCAPTCHA v2/v3, hCaptcha, Image Captcha
- **Documentation:** https://2captcha.com/api-docs

### Proxy Services
- **Residential Proxies:** Available (see `proxy_list.txt`)
- **Format:** `ip:port:username:password`

### Browser Automation
- **Selenium** with stealth mode
- **Playwright** with human simulation
- **Undetected ChromeDriver**

## 📋 Required Data Fields

Extract these fields for each property:
```json
{
    "id": "unique_id",
    "platform": "ImmoScout24",
    "title": "Property title",
    "price": "price_in_euros",
    "rooms": "number_of_rooms",
    "living_area": "area_in_sqm",
    "location": "city_district",
    "property_url": "individual_property_url",
    "extracted_at": "timestamp"
}
```

## 🎯 Success Criteria

1. **Bypass bot detection** and access the search pages
2. **Extract at least 10 properties** per location
3. **Handle captchas** if they appear
4. **Output standardized CSV/JSON** format
5. **Maintain human-like behavior** to avoid detection

## 📁 Project Structure

```
immoscout24_challenge/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── proxy_list.txt           # Working proxy list
├── immoscout24_scraper.py   # Main scraper (to be implemented)
├── test_urls.py             # URL testing script
├── captcha_solver.py        # 2Captcha integration
└── sample_output.json       # Expected output format
```

## 🚀 Getting Started

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

2. **Test URLs:**
   ```bash
   python test_urls.py
   ```

3. **Implement scraper:**
   ```bash
   python immoscout24_scraper.py
   ```

## 💡 Hints & Tips

### Bot Detection Bypass
- Use **residential proxies** with rotation
- Implement **human-like delays** and mouse movements
- **Rotate User-Agents** frequently
- **Disable automation flags** in browser

### Captcha Handling
- Monitor for **reCAPTCHA v2/v3** elements
- Check for **hCaptcha** implementations
- Look for **image captchas**
- Use **2Captcha API** for solving

### Data Extraction
- Try multiple **CSS selectors** for property elements
- Look for **data attributes** like `data-item-id`
- Parse **JSON-LD** structured data
- Handle **dynamic content** loading

## 🔍 Analysis Results

### Page Structure Analysis
- **No standard selectors** found (uses CSS-in-JS)
- **Bot detection** triggers immediately
- **Authentication required** for direct access
- **JavaScript-heavy** content loading

### Working Proxies
```
64.137.96.74:6641:hbjklxxc:xluh5w9kc81w
216.10.27.159:6837:hbjklxxc:xluh5w9kc81w
136.0.207.84:6661:hbjklxxc:xluh5w9kc81w
142.147.128.93:6593:hbjklxxc:xluh5w9kc81w
45.38.107.97:6014:hbjklxxc:xluh5w9kc81w
```

## 🏆 Success Examples

### Working Platforms (for reference)
- **eBay Kleinanzeigen:** ✅ 100% success rate
- **ImmoWelt:** ✅ 100% success rate (after fixing selectors)

### Expected Output
```json
{
    "metadata": {
        "total_properties": 20,
        "locations": ["münchen_general", "hamburg_general"],
        "success_rate": "100%"
    },
    "properties": [
        {
            "id": "immoscout24_12345",
            "platform": "ImmoScout24",
            "title": "3-Zimmer Wohnung in München",
            "price": "750000",
            "rooms": "3",
            "living_area": "85",
            "location": "münchen_general",
            "property_url": "https://...",
            "extracted_at": "2025-08-01 13:00:00"
        }
    ]
}
```

## 🎯 Challenge Level: EXPERT

This is considered one of the **most difficult scraping challenges** due to:
- Advanced bot detection
- Multiple protection layers
- Dynamic content loading
- Authentication requirements

**Good luck! 🚀** 