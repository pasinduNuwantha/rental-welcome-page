#!/usr/bin/env python3
"""
Backend API Testing for Luxury Dress Rental System
Tests all dress management endpoints and data integrity
"""

import requests
import json
import sys
from datetime import datetime
from typing import Dict, List, Any
import uuid

class DressAPITester:
    def __init__(self):
        # Get backend URL from frontend .env file
        with open('/app/frontend/.env', 'r') as f:
            for line in f:
                if line.startswith('REACT_APP_BACKEND_URL='):
                    self.base_url = line.split('=')[1].strip()
                    break
        
        self.api_url = f"{self.base_url}/api"
        self.dresses_url = f"{self.api_url}/dresses/"
        self.test_results = []
        
        print(f"Testing backend API at: {self.api_url}")
        print("=" * 60)

    def log_test(self, test_name: str, passed: bool, details: str = ""):
        """Log test results"""
        status = "✅ PASS" if passed else "❌ FAIL"
        self.test_results.append({
            'test': test_name,
            'passed': passed,
            'details': details
        })
        print(f"{status} {test_name}")
        if details:
            print(f"    {details}")

    def test_api_health(self) -> bool:
        """Test basic API connectivity"""
        try:
            response = requests.get(f"{self.api_url}/", timeout=10)
            if response.status_code == 200:
                data = response.json()
                expected_fields = ["message", "version"]
                has_fields = all(field in data for field in expected_fields)
                self.log_test("API Health Check", has_fields, 
                            f"Status: {response.status_code}, Response: {data}")
                return has_fields
            else:
                self.log_test("API Health Check", False, 
                            f"Status: {response.status_code}")
                return False
        except Exception as e:
            self.log_test("API Health Check", False, f"Error: {str(e)}")
            return False

    def test_cors_headers(self) -> bool:
        """Test CORS headers for frontend access"""
        try:
            response = requests.options(self.dresses_url, timeout=10)
            cors_headers = {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'DELETE, GET, HEAD, OPTIONS, PATCH, POST, PUT',
                'Access-Control-Allow-Headers': '*'
            }
            
            cors_ok = True
            missing_headers = []
            
            for header, expected_value in cors_headers.items():
                actual_value = response.headers.get(header, '')
                if header == 'Access-Control-Allow-Origin' and actual_value != '*':
                    cors_ok = False
                    missing_headers.append(f"{header}: expected '*', got '{actual_value}'")
                elif header == 'Access-Control-Allow-Methods' and 'GET' not in actual_value:
                    cors_ok = False
                    missing_headers.append(f"{header}: missing GET method")
            
            self.log_test("CORS Headers", cors_ok, 
                        f"Missing/incorrect: {missing_headers}" if missing_headers else "All CORS headers present")
            return cors_ok
        except Exception as e:
            self.log_test("CORS Headers", False, f"Error: {str(e)}")
            return False

    def test_get_all_dresses(self) -> tuple[bool, List[Dict]]:
        """Test GET /api/dresses endpoint"""
        try:
            response = requests.get(self.dresses_url, timeout=10)
            
            if response.status_code != 200:
                self.log_test("GET All Dresses", False, 
                            f"Status: {response.status_code}")
                return False, []
            
            dresses = response.json()
            
            # Validate response is a list
            if not isinstance(dresses, list):
                self.log_test("GET All Dresses", False, 
                            "Response is not a list")
                return False, []
            
            # Check if we have the expected 5 seeded dresses
            if len(dresses) < 5:
                self.log_test("GET All Dresses", False, 
                            f"Expected at least 5 dresses, got {len(dresses)}")
                return False, dresses
            
            self.log_test("GET All Dresses", True, 
                        f"Retrieved {len(dresses)} dresses")
            return True, dresses
            
        except Exception as e:
            self.log_test("GET All Dresses", False, f"Error: {str(e)}")
            return False, []

    def test_dress_data_structure(self, dresses: List[Dict]) -> bool:
        """Test dress data structure and required fields"""
        if not dresses:
            self.log_test("Dress Data Structure", False, "No dresses to validate")
            return False
        
        required_fields = [
            'id', 'name', 'description', 'image', 'theme_color', 
            'accent_color', 'price_per_day', 'size_available', 
            'category', 'is_featured', 'is_available', 'created_at'
        ]
        
        validation_errors = []
        
        for i, dress in enumerate(dresses[:3]):  # Test first 3 dresses
            # Check required fields
            missing_fields = [field for field in required_fields if field not in dress]
            if missing_fields:
                validation_errors.append(f"Dress {i+1} missing fields: {missing_fields}")
            
            # Validate field types and values
            if 'id' in dress and not isinstance(dress['id'], str):
                validation_errors.append(f"Dress {i+1} id should be string")
            
            if 'name' in dress and not isinstance(dress['name'], str):
                validation_errors.append(f"Dress {i+1} name should be string")
            
            if 'price_per_day' in dress and not isinstance(dress['price_per_day'], (int, float)):
                validation_errors.append(f"Dress {i+1} price_per_day should be number")
            
            if 'size_available' in dress and not isinstance(dress['size_available'], list):
                validation_errors.append(f"Dress {i+1} size_available should be list")
            
            if 'is_featured' in dress and not isinstance(dress['is_featured'], bool):
                validation_errors.append(f"Dress {i+1} is_featured should be boolean")
            
            if 'is_available' in dress and not isinstance(dress['is_available'], bool):
                validation_errors.append(f"Dress {i+1} is_available should be boolean")
        
        success = len(validation_errors) == 0
        self.log_test("Dress Data Structure", success, 
                    f"Validation errors: {validation_errors}" if validation_errors else "All fields valid")
        return success

    def test_get_dress_by_id(self, dresses: List[Dict]) -> bool:
        """Test GET /api/dresses/{id} endpoint"""
        if not dresses:
            self.log_test("GET Dress by ID", False, "No dresses available for testing")
            return False
        
        # Test with first dress ID
        test_dress = dresses[0]
        dress_id = test_dress['id']
        
        try:
            response = requests.get(f"{self.dresses_url}/{dress_id}", timeout=10)
            
            if response.status_code != 200:
                self.log_test("GET Dress by ID", False, 
                            f"Status: {response.status_code}")
                return False
            
            dress = response.json()
            
            # Validate returned dress matches expected structure
            if dress['id'] != dress_id:
                self.log_test("GET Dress by ID", False, 
                            f"ID mismatch: expected {dress_id}, got {dress['id']}")
                return False
            
            # Check key fields match
            key_fields = ['name', 'description', 'price_per_day']
            for field in key_fields:
                if dress.get(field) != test_dress.get(field):
                    self.log_test("GET Dress by ID", False, 
                                f"Field {field} mismatch")
                    return False
            
            self.log_test("GET Dress by ID", True, 
                        f"Successfully retrieved dress: {dress['name']}")
            return True
            
        except Exception as e:
            self.log_test("GET Dress by ID", False, f"Error: {str(e)}")
            return False

    def test_get_nonexistent_dress(self) -> bool:
        """Test GET /api/dresses/{id} with non-existent ID"""
        fake_id = str(uuid.uuid4())
        
        try:
            response = requests.get(f"{self.dresses_url}/{fake_id}", timeout=10)
            
            # Should return 404 for non-existent dress
            if response.status_code == 404:
                self.log_test("GET Non-existent Dress", True, 
                            "Correctly returned 404 for non-existent dress")
                return True
            else:
                self.log_test("GET Non-existent Dress", False, 
                            f"Expected 404, got {response.status_code}")
                return False
                
        except Exception as e:
            self.log_test("GET Non-existent Dress", False, f"Error: {str(e)}")
            return False

    def test_featured_dresses_filter(self) -> bool:
        """Test GET /api/dresses?featured=true endpoint"""
        try:
            response = requests.get(f"{self.dresses_url}?featured=true", timeout=10)
            
            if response.status_code != 200:
                self.log_test("Featured Dresses Filter", False, 
                            f"Status: {response.status_code}")
                return False
            
            dresses = response.json()
            
            # All returned dresses should be featured
            non_featured = [d for d in dresses if not d.get('is_featured', False)]
            if non_featured:
                self.log_test("Featured Dresses Filter", False, 
                            f"Found {len(non_featured)} non-featured dresses in featured filter")
                return False
            
            self.log_test("Featured Dresses Filter", True, 
                        f"All {len(dresses)} dresses are featured")
            return True
            
        except Exception as e:
            self.log_test("Featured Dresses Filter", False, f"Error: {str(e)}")
            return False

    def test_database_seeding(self) -> bool:
        """Test that database was properly seeded with expected dresses"""
        try:
            response = requests.get(self.dresses_url, timeout=10)
            
            if response.status_code != 200:
                self.log_test("Database Seeding", False, 
                            f"Status: {response.status_code}")
                return False
            
            dresses = response.json()
            
            # Check for expected seeded dress names
            expected_names = [
                "Celestial Elegance",
                "Royal Sophistication", 
                "Ethereal Dreams",
                "Blush Magnificence",
                "Golden Opulence"
            ]
            
            dress_names = [d['name'] for d in dresses]
            missing_names = [name for name in expected_names if name not in dress_names]
            
            if missing_names:
                self.log_test("Database Seeding", False, 
                            f"Missing expected dresses: {missing_names}")
                return False
            
            # Check price ranges are reasonable (should be > 100)
            low_prices = [d for d in dresses if d.get('price_per_day', 0) < 100]
            if low_prices:
                self.log_test("Database Seeding", False, 
                            f"Found dresses with unreasonably low prices: {[d['name'] for d in low_prices]}")
                return False
            
            self.log_test("Database Seeding", True, 
                        f"All {len(expected_names)} expected dresses found with valid data")
            return True
            
        except Exception as e:
            self.log_test("Database Seeding", False, f"Error: {str(e)}")
            return False

    def run_all_tests(self):
        """Run all backend tests"""
        print("Starting Backend API Tests for Luxury Dress Rental System")
        print("=" * 60)
        
        # Test 1: API Health
        api_healthy = self.test_api_health()
        if not api_healthy:
            print("\n❌ API is not responding. Stopping tests.")
            return self.generate_summary()
        
        # Test 2: CORS Headers
        self.test_cors_headers()
        
        # Test 3: Get All Dresses
        dresses_success, dresses = self.test_get_all_dresses()
        
        if dresses_success and dresses:
            # Test 4: Dress Data Structure
            self.test_dress_data_structure(dresses)
            
            # Test 5: Get Dress by ID
            self.test_get_dress_by_id(dresses)
        
        # Test 6: Non-existent Dress
        self.test_get_nonexistent_dress()
        
        # Test 7: Featured Dresses Filter
        self.test_featured_dresses_filter()
        
        # Test 8: Database Seeding
        self.test_database_seeding()
        
        return self.generate_summary()

    def generate_summary(self):
        """Generate test summary"""
        print("\n" + "=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result['passed'])
        failed_tests = total_tests - passed_tests
        
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests}")
        print(f"Failed: {failed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print("\nFAILED TESTS:")
            for result in self.test_results:
                if not result['passed']:
                    print(f"❌ {result['test']}: {result['details']}")
        
        print("\nALL TESTS:")
        for result in self.test_results:
            status = "✅" if result['passed'] else "❌"
            print(f"{status} {result['test']}")
        
        return {
            'total': total_tests,
            'passed': passed_tests,
            'failed': failed_tests,
            'success_rate': (passed_tests/total_tests)*100 if total_tests > 0 else 0,
            'results': self.test_results
        }

if __name__ == "__main__":
    tester = DressAPITester()
    summary = tester.run_all_tests()
    
    # Exit with error code if tests failed
    if summary['failed'] > 0:
        sys.exit(1)
    else:
        print("\n🎉 All tests passed!")
        sys.exit(0)