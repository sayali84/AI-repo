import requests
import sys
import json
from datetime import datetime

class AIBackendTester:
    def __init__(self, base_url="https://tech-radar-finance.preview.emergentagent.com"):
        self.base_url = base_url
        self.tests_run = 0
        self.tests_passed = 0

    def run_test(self, name, method, endpoint, expected_status, data=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=30)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=30)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                
                # Try to parse JSON response
                try:
                    json_response = response.json()
                    print(f"Response keys: {list(json_response.keys()) if isinstance(json_response, dict) else 'Not a dict'}")
                    return True, json_response
                except:
                    print("Response is not valid JSON")
                    return True, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"Response: {response.text[:200]}...")
                return False, {}

        except requests.exceptions.Timeout:
            print(f"❌ Failed - Request timed out after 30 seconds")
            return False, {}
        except requests.exceptions.ConnectionError:
            print(f"❌ Failed - Connection error (server may be down)")
            return False, {}
        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test the root endpoint"""
        success, response = self.run_test(
            "Root Endpoint",
            "GET",
            "",
            200
        )
        return success

    def test_ai_companies_endpoint(self):
        """Test AI companies endpoint"""
        success, response = self.run_test(
            "AI Companies Endpoint",
            "GET",
            "api/ai-companies",
            200
        )
        
        if success and response:
            # Validate response structure
            if 'success' in response and 'data' in response:
                companies = response['data']
                print(f"✅ Found {len(companies)} companies")
                
                # Check if we have the expected companies
                expected_companies = ['Razorpay', 'ClearTax', 'KredX', 'EnKash', 'FlexiLoans']
                found_companies = [company.get('company_name', '') for company in companies]
                print(f"Companies found: {found_companies}")
                
                # Validate company structure
                if companies:
                    first_company = companies[0]
                    required_fields = ['id', 'company_name', 'age_years', 'funding_amount', 
                                     'key_capabilities', 'ap_workflows', 'clients', 'partners']
                    missing_fields = [field for field in required_fields if field not in first_company]
                    if missing_fields:
                        print(f"⚠️  Missing fields in company data: {missing_fields}")
                    else:
                        print("✅ Company data structure is valid")
                
                return True
            else:
                print("❌ Invalid response structure - missing 'success' or 'data' fields")
                return False
        
        return success

    def test_llm_leaderboard_endpoint(self):
        """Test LLM leaderboard endpoint"""
        success, response = self.run_test(
            "LLM Leaderboard Endpoint",
            "GET",
            "api/llm-leaderboard",
            200
        )
        
        if success and response:
            # Validate response structure
            if 'success' in response and 'data' in response:
                models = response['data']
                print(f"✅ Found {len(models)} LLM models")
                
                # Check if models are sorted by overall_score
                if len(models) > 1:
                    scores = [model.get('overall_score', 0) for model in models]
                    is_sorted = all(scores[i] >= scores[i+1] for i in range(len(scores)-1))
                    if is_sorted:
                        print("✅ Models are correctly sorted by overall_score")
                    else:
                        print("⚠️  Models may not be sorted correctly by overall_score")
                
                # Validate model structure
                if models:
                    first_model = models[0]
                    required_fields = ['id', 'model_name', 'provider', 'overall_score', 
                                     'reasoning_score', 'coding_score', 'math_score', 'language_score']
                    missing_fields = [field for field in required_fields if field not in first_model]
                    if missing_fields:
                        print(f"⚠️  Missing fields in model data: {missing_fields}")
                    else:
                        print("✅ Model data structure is valid")
                        print(f"Top model: {first_model.get('model_name')} ({first_model.get('overall_score')})")
                
                return True
            else:
                print("❌ Invalid response structure - missing 'success' or 'data' fields")
                return False
        
        return success

    def test_refresh_data_endpoint(self):
        """Test refresh data endpoint"""
        success, response = self.run_test(
            "Refresh Data Endpoint",
            "POST",
            "api/refresh-data",
            200
        )
        
        if success and response:
            if 'success' in response and 'message' in response:
                print(f"✅ Refresh successful: {response.get('message')}")
                return True
            else:
                print("❌ Invalid response structure for refresh endpoint")
                return False
        
        return success

def main():
    print("🚀 Starting AI Dashboard Backend Tests")
    print("=" * 50)
    
    # Setup
    tester = AIBackendTester()
    
    # Run all tests
    print("\n📋 Running Backend API Tests...")
    
    # Test root endpoint
    tester.test_root_endpoint()
    
    # Test AI companies endpoint
    tester.test_ai_companies_endpoint()
    
    # Test LLM leaderboard endpoint  
    tester.test_llm_leaderboard_endpoint()
    
    # Test refresh data endpoint
    tester.test_refresh_data_endpoint()
    
    # Print final results
    print("\n" + "=" * 50)
    print(f"📊 Final Results: {tester.tests_passed}/{tester.tests_run} tests passed")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All backend tests passed! Backend is working correctly.")
        return 0
    else:
        print(f"❌ {tester.tests_run - tester.tests_passed} tests failed. Backend has issues.")
        return 1

if __name__ == "__main__":
    sys.exit(main())