#!/usr/bin/env python3
"""
2Captcha Integration for ImmoScout24
====================================
Handle different types of captchas using 2captcha API
"""

import time
import base64
import requests
from twocaptcha import TwoCaptcha
from bs4 import BeautifulSoup
import re

class CaptchaSolver:
    """2Captcha solver for ImmoScout24."""
    
    def __init__(self, api_key="4574945528e323db2fa0aa132212048d"):
        self.api_key = api_key
        self.solver = TwoCaptcha(api_key)
        
        print(f"🔑 2Captcha initialized with API key: {api_key[:10]}...")
    
    def solve_recaptcha_v2(self, site_key: str, page_url: str) -> str:
        """Solve reCAPTCHA v2."""
        
        print(f"🔍 Solving reCAPTCHA v2...")
        print(f"   Site Key: {site_key}")
        print(f"   URL: {page_url}")
        
        try:
            result = self.solver.recaptcha(
                sitekey=site_key,
                url=page_url
            )
            
            if result and 'code' in result:
                print(f"✅ reCAPTCHA v2 solved!")
                return result['code']
            else:
                print(f"❌ reCAPTCHA v2 solving failed")
                return None
                
        except Exception as e:
            print(f"❌ reCAPTCHA v2 error: {e}")
            return None
    
    def solve_recaptcha_v3(self, site_key: str, page_url: str, action: str = "submit") -> str:
        """Solve reCAPTCHA v3."""
        
        print(f"🔍 Solving reCAPTCHA v3...")
        print(f"   Site Key: {site_key}")
        print(f"   Action: {action}")
        print(f"   URL: {page_url}")
        
        try:
            result = self.solver.recaptcha(
                sitekey=site_key,
                url=page_url,
                version='v3',
                action=action,
                score=0.7
            )
            
            if result and 'code' in result:
                print(f"✅ reCAPTCHA v3 solved!")
                return result['code']
            else:
                print(f"❌ reCAPTCHA v3 solving failed")
                return None
                
        except Exception as e:
            print(f"❌ reCAPTCHA v3 error: {e}")
            return None
    
    def solve_hcaptcha(self, site_key: str, page_url: str) -> str:
        """Solve hCaptcha."""
        
        print(f"🔍 Solving hCaptcha...")
        print(f"   Site Key: {site_key}")
        print(f"   URL: {page_url}")
        
        try:
            result = self.solver.hcaptcha(
                sitekey=site_key,
                url=page_url
            )
            
            if result and 'code' in result:
                print(f"✅ hCaptcha solved!")
                return result['code']
            else:
                print(f"❌ hCaptcha solving failed")
                return None
                
        except Exception as e:
            print(f"❌ hCaptcha error: {e}")
            return None
    
    def solve_image_captcha(self, image_base64: str) -> str:
        """Solve image captcha."""
        
        print(f"🔍 Solving image captcha...")
        
        try:
            result = self.solver.image(image_base64)
            
            if result and 'code' in result:
                print(f"✅ Image captcha solved!")
                return result['code']
            else:
                print(f"❌ Image captcha solving failed")
                return None
                
        except Exception as e:
            print(f"❌ Image captcha error: {e}")
            return None
    
    def detect_captchas(self, html_content: str) -> dict:
        """Detect different types of captchas in HTML."""
        
        print("🔍 Detecting captchas in HTML...")
        
        soup = BeautifulSoup(html_content, 'html.parser')
        captchas = {}
        
        # Check for reCAPTCHA v2
        recaptcha_v2 = soup.find('div', {'class': 'g-recaptcha'})
        if recaptcha_v2:
            site_key = recaptcha_v2.get('data-sitekey')
            if site_key:
                captchas['recaptcha_v2'] = {
                    'site_key': site_key,
                    'element': recaptcha_v2
                }
                print(f"   🎯 Found reCAPTCHA v2: {site_key}")
        
        # Check for reCAPTCHA v3
        recaptcha_v3_pattern = r'data-sitekey="([^"]+)".*?data-action="([^"]+)"'
        recaptcha_v3_match = re.search(recaptcha_v3_pattern, html_content)
        if recaptcha_v3_match:
            site_key = recaptcha_v3_match.group(1)
            action = recaptcha_v3_match.group(2)
            captchas['recaptcha_v3'] = {
                'site_key': site_key,
                'action': action
            }
            print(f"   🎯 Found reCAPTCHA v3: {site_key}, action: {action}")
        
        # Check for hCaptcha
        hcaptcha = soup.find('div', {'class': 'h-captcha'})
        if hcaptcha:
            site_key = hcaptcha.get('data-sitekey')
            if site_key:
                captchas['hcaptcha'] = {
                    'site_key': site_key,
                    'element': hcaptcha
                }
                print(f"   🎯 Found hCaptcha: {site_key}")
        
        # Check for image captchas
        image_captcha_pattern = r'<img[^>]*captcha[^>]*src="([^"]+)"'
        image_captcha_match = re.search(image_captcha_pattern, html_content)
        if image_captcha_match:
            image_url = image_captcha_match.group(1)
            captchas['image_captcha'] = {
                'image_url': image_url
            }
            print(f"   🎯 Found image captcha: {image_url}")
        
        if not captchas:
            print("   ✅ No captchas detected")
        
        return captchas
    
    def solve_all_captchas(self, html_content: str, page_url: str) -> dict:
        """Detect and solve all captchas on the page."""
        
        print("🔍 Solving all captchas...")
        
        captchas = self.detect_captchas(html_content)
        solutions = {}
        
        for captcha_type, captcha_data in captchas.items():
            print(f"\n🎯 Solving {captcha_type}...")
            
            if captcha_type == 'recaptcha_v2':
                solution = self.solve_recaptcha_v2(
                    captcha_data['site_key'], 
                    page_url
                )
                if solution:
                    solutions['recaptcha_v2'] = solution
            
            elif captcha_type == 'recaptcha_v3':
                solution = self.solve_recaptcha_v3(
                    captcha_data['site_key'],
                    page_url,
                    captcha_data['action']
                )
                if solution:
                    solutions['recaptcha_v3'] = solution
            
            elif captcha_type == 'hcaptcha':
                solution = self.solve_hcaptcha(
                    captcha_data['site_key'],
                    page_url
                )
                if solution:
                    solutions['hcaptcha'] = solution
            
            elif captcha_type == 'image_captcha':
                # Download image and convert to base64
                try:
                    response = requests.get(captcha_data['image_url'])
                    if response.status_code == 200:
                        image_base64 = base64.b64encode(response.content).decode('utf-8')
                        solution = self.solve_image_captcha(image_base64)
                        if solution:
                            solutions['image_captcha'] = solution
                except Exception as e:
                    print(f"   ❌ Error downloading image: {e}")
            
            # Wait between captcha solving
            time.sleep(2)
        
        return solutions

def test_captcha_detection():
    """Test captcha detection with sample HTML."""
    
    print("🧪 TESTING CAPTCHA DETECTION")
    print("=" * 50)
    
    # Sample HTML with different captchas
    sample_html = """
    <html>
        <head>
            <script src="https://www.google.com/recaptcha/api.js"></script>
        </head>
        <body>
            <!-- reCAPTCHA v2 -->
            <div class="g-recaptcha" data-sitekey="6Lc_XXXXXX"></div>
            
            <!-- reCAPTCHA v3 -->
            <script>
                grecaptcha.ready(function() {
                    grecaptcha.execute('6Lc_YYYYYY', {action: 'submit'});
                });
            </script>
            
            <!-- hCaptcha -->
            <div class="h-captcha" data-sitekey="10000000-ffff-ffff-ffff-000000000001"></div>
            
            <!-- Image captcha -->
            <img src="/captcha/image.php" alt="captcha">
        </body>
    </html>
    """
    
    solver = CaptchaSolver()
    captchas = solver.detect_captchas(sample_html)
    
    print(f"\n📊 Detected {len(captchas)} captcha types:")
    for captcha_type, data in captchas.items():
        print(f"   - {captcha_type}: {data}")

def main():
    """Main function for testing."""
    
    print("🔑 2CAPTCHA INTEGRATION FOR IMMOSCOUT24")
    print("=" * 80)
    print("Testing captcha detection and solving capabilities")
    print()
    
    # Test captcha detection
    test_captcha_detection()
    
    print("\n🎯 USAGE EXAMPLES:")
    print("=" * 50)
    print("1. Initialize solver:")
    print("   solver = CaptchaSolver('your_api_key')")
    print()
    print("2. Detect captchas:")
    print("   captchas = solver.detect_captchas(html_content)")
    print()
    print("3. Solve specific captcha:")
    print("   solution = solver.solve_recaptcha_v2(site_key, page_url)")
    print()
    print("4. Solve all captchas:")
    print("   solutions = solver.solve_all_captchas(html_content, page_url)")

if __name__ == "__main__":
    main() 