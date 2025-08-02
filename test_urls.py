#!/usr/bin/env python3
"""
ImmoScout24 URL Testing Script
==============================
Test different approaches to access ImmoScout24 URLs
"""

import requests
import time
import random
from fake_useragent import UserAgent
from bs4 import BeautifulSoup
import re

def test_direct_access():
    """Test direct access without proxies."""
    
    print("🔍 TESTING DIRECT ACCESS")
    print("=" * 50)
    
    urls = [
        "https://www.immobilienscout24.de/Suche/de/bayern/muenchen/wohnung-kaufen",
        "https://www.immobilienscout24.de/Suche/de/hamburg/hamburg/wohnung-kaufen"
    ]
    
    ua = UserAgent()
    
    for url in urls:
        print(f"\n📍 Testing: {url}")
        
        headers = {
            'User-Agent': ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'de-DE,de;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            print(f"   Status: {response.status_code}")
            print(f"   Length: {len(response.text)} bytes")
            
            if response.status_code == 200:
                # Check for captchas
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Check for reCAPTCHA
                recaptcha = soup.find('div', {'class': 'g-recaptcha'})
                if recaptcha:
                    print("   🎯 Found reCAPTCHA")
                
                # Check for hCaptcha
                hcaptcha = soup.find('div', {'class': 'h-captcha'})
                if hcaptcha:
                    print("   🎯 Found hCaptcha")
                
                # Check for bot detection
                if "bot" in response.text.lower() or "blocked" in response.text.lower():
                    print("   ❌ Bot detection detected")
                else:
                    print("   ✅ No bot detection")
                    
            elif response.status_code == 401:
                print("   ❌ Authentication required")
            elif response.status_code == 403:
                print("   ❌ Access forbidden")
            else:
                print(f"   ❌ HTTP {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Error: {e}")

def test_with_proxies():
    """Test access with residential proxies."""
    
    print("\n🔍 TESTING WITH PROXIES")
    print("=" * 50)
    
    proxies = [
        "64.137.96.74:6641:hbjklxxc:xluh5w9kc81w",
        "216.10.27.159:6837:hbjklxxc:xluh5w9kc81w",
        "136.0.207.84:6661:hbjklxxc:xluh5w9kc81w"
    ]
    
    urls = [
        "https://www.immobilienscout24.de/Suche/de/bayern/muenchen/wohnung-kaufen",
        "https://www.immobilienscout24.de/Suche/de/hamburg/hamburg/wohnung-kaufen"
    ]
    
    ua = UserAgent()
    
    for proxy_str in proxies:
        parts = proxy_str.split(":")
        proxy_url = f"http://{parts[2]}:{parts[3]}@{parts[0]}:{parts[1]}"
        
        print(f"\n🛡️ Testing proxy: {parts[0]}")
        
        for url in urls:
            print(f"   📍 URL: {url.split('/')[-1]}")
            
            headers = {
                'User-Agent': ua.random,
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'de-DE,de;q=0.9,en;q=0.8',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1'
            }
            
            proxies_dict = {
                'http': proxy_url,
                'https': proxy_url
            }
            
            try:
                response = requests.get(url, headers=headers, proxies=proxies_dict, timeout=15)
                print(f"   Status: {response.status_code}")
                print(f"   Length: {len(response.text)} bytes")
                
                if response.status_code == 200:
                    if "bot" in response.text.lower() or "blocked" in response.text.lower():
                        print("   ❌ Bot detection detected")
                    else:
                        print("   ✅ No bot detection")
                        
                elif response.status_code == 401:
                    print("   ❌ Authentication required")
                elif response.status_code == 403:
                    print("   ❌ Access forbidden")
                else:
                    print(f"   ❌ HTTP {response.status_code}")
                    
            except Exception as e:
                print(f"   ❌ Error: {e}")
            
            time.sleep(random.uniform(2, 5))

def analyze_page_structure():
    """Analyze page structure for selectors."""
    
    print("\n🔍 ANALYZING PAGE STRUCTURE")
    print("=" * 50)
    
    # Test with a working proxy
    proxy_str = "64.137.96.74:6641:hbjklxxc:xluh5w9kc81w"
    parts = proxy_str.split(":")
    proxy_url = f"http://{parts[2]}:{parts[3]}@{parts[0]}:{parts[1]}"
    
    url = "https://www.immobilienscout24.de/Suche/de/bayern/muenchen/wohnung-kaufen"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'de-DE,de;q=0.9,en;q=0.8'
    }
    
    proxies = {
        'http': proxy_url,
        'https': proxy_url
    }
    
    try:
        response = requests.get(url, headers=headers, proxies=proxies, timeout=15)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            print(f"✅ Page loaded: {len(response.text)} bytes")
            
            # Look for property-related elements
            selectors_to_check = [
                '[data-item-id]',
                '.result-list-entry',
                'article[data-id]',
                '[class*="result-list"]',
                '[class*="property-item"]',
                '[class*="listing"]'
            ]
            
            print("\n🔍 Checking selectors:")
            for selector in selectors_to_check:
                elements = soup.select(selector)
                if elements:
                    print(f"   ✅ {selector}: {len(elements)} elements")
                else:
                    print(f"   ❌ {selector}: No elements")
            
            # Look for price patterns
            price_elements = soup.find_all(string=re.compile(r'€|EUR', re.I))
            print(f"\n💰 Price indicators: {len(price_elements)}")
            
            # Look for captchas
            captcha_patterns = [
                'g-recaptcha',
                'h-captcha',
                'captcha'
            ]
            
            print("\n🎯 Captcha detection:")
            for pattern in captcha_patterns:
                elements = soup.find_all(string=re.compile(pattern, re.I))
                if elements:
                    print(f"   ⚠️ {pattern}: {len(elements)} matches")
                else:
                    print(f"   ✅ {pattern}: No matches")
            
            # Save sample HTML for analysis
            with open('sample_page.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
            print(f"\n💾 Sample HTML saved to: sample_page.html")
            
        else:
            print(f"❌ Failed to load page: HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    """Main testing function."""
    
    print("🔍 IMMOSCOUT24 URL TESTING")
    print("=" * 80)
    print("Testing different access methods to ImmoScout24")
    print()
    
    # Test direct access
    test_direct_access()
    
    # Test with proxies
    test_with_proxies()
    
    # Analyze page structure
    analyze_page_structure()
    
    print("\n🎯 TESTING COMPLETE")
    print("=" * 50)
    print("Check the results above to understand the challenges")
    print("Use this information to implement the scraper")

if __name__ == "__main__":
    main() 