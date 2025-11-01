"""
Automated Login Testing using Selenium WebDriver
Tests valid and invalid login credentials
Author: [Your Name]
Date: October 2025
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import json
from datetime import datetime


class LoginTestAutomation:
    """Automated testing class for login functionality"""
    
    def __init__(self, url):
        """
        Initialize the test automation
        
        Args:
            url (str): URL of the login page to test
        """
        self.url = url
        self.results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "test_cases": [],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Setup Chrome driver with options
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        
        # Initialize driver
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )
        self.wait = WebDriverWait(self.driver, 10)
    
    def test_valid_login(self, username, password):
        """
        Test case for valid login credentials
        
        Args:
            username (str): Valid username
            password (str): Valid password
        
        Returns:
            dict: Test result
        """
        test_name = "Valid Login Test"
        print(f"\n{'='*50}")
        print(f"Running: {test_name}")
        print(f"{'='*50}")
        
        try:
            # Navigate to login page
            self.driver.get(self.url)
            time.sleep(2)
            
            # Locate username field and enter credentials
            username_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            username_field.clear()
            username_field.send_keys(username)
            
            # Locate password field and enter credentials
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(password)
            
            # Click login button
            login_button = self.driver.find_element(By.ID, "login-button")
            login_button.click()
            
            # Wait for successful login indicator
            time.sleep(2)
            
            # Check if login was successful
            # Modify this based on your actual login page behavior
            # Example: Check for dashboard element or success message
            try:
                success_element = self.wait.until(
                    EC.presence_of_element_located((By.CLASS_NAME, "dashboard"))
                )
                result = {
                    "test_name": test_name,
                    "status": "PASSED",
                    "message": "Successfully logged in with valid credentials",
                    "username": username
                }
                self.results["passed"] += 1
                print(f"✓ {test_name} PASSED")
            except:
                # If no dashboard found, check URL change
                if "dashboard" in self.driver.current_url or "home" in self.driver.current_url:
                    result = {
                        "test_name": test_name,
                        "status": "PASSED",
                        "message": "Login successful - URL redirected",
                        "username": username
                    }
                    self.results["passed"] += 1
                    print(f"✓ {test_name} PASSED")
                else:
                    raise Exception("Login did not redirect to expected page")
            
        except Exception as e:
            result = {
                "test_name": test_name,
                "status": "FAILED",
                "message": f"Test failed: {str(e)}",
                "username": username
            }
            self.results["failed"] += 1
            print(f"✗ {test_name} FAILED: {str(e)}")
        
        self.results["total_tests"] += 1
        self.results["test_cases"].append(result)
        return result
    
    def test_invalid_login(self, username, password, test_type):
        """
        Test case for invalid login credentials
        
        Args:
            username (str): Username to test
            password (str): Password to test
            test_type (str): Type of invalid test (e.g., "wrong_password", "wrong_username")
        
        Returns:
            dict: Test result
        """
        test_name = f"Invalid Login Test - {test_type}"
        print(f"\n{'='*50}")
        print(f"Running: {test_name}")
        print(f"{'='*50}")
        
        try:
            # Navigate to login page
            self.driver.get(self.url)
            time.sleep(2)
            
            # Enter credentials
            username_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            username_field.clear()
            username_field.send_keys(username)
            
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(password)
            
            # Click login button
            login_button = self.driver.find_element(By.ID, "login-button")
            login_button.click()
            
            time.sleep(2)
            
            # Check for error message
            try:
                error_message = self.wait.until(
                    EC.presence_of_element_located((By.CLASS_NAME, "error-message"))
                )
                
                # Verify we're still on login page (not redirected)
                if "login" in self.driver.current_url:
                    result = {
                        "test_name": test_name,
                        "status": "PASSED",
                        "message": f"System correctly rejected invalid credentials. Error: {error_message.text}",
                        "username": username,
                        "test_type": test_type
                    }
                    self.results["passed"] += 1
                    print(f"✓ {test_name} PASSED")
                else:
                    raise Exception("Invalid credentials allowed login")
                
            except:
                # Check if still on login page
                if "login" in self.driver.current_url:
                    result = {
                        "test_name": test_name,
                        "status": "PASSED",
                        "message": "Login rejected (no error message displayed but stayed on login page)",
                        "username": username,
                        "test_type": test_type
                    }
                    self.results["passed"] += 1
                    print(f"✓ {test_name} PASSED")
                else:
                    raise Exception("Invalid credentials incorrectly allowed access")
        
        except Exception as e:
            result = {
                "test_name": test_name,
                "status": "FAILED",
                "message": f"Test failed: {str(e)}",
                "username": username,
                "test_type": test_type
            }
            self.results["failed"] += 1
            print(f"✗ {test_name} FAILED: {str(e)}")
        
        self.results["total_tests"] += 1
        self.results["test_cases"].append(result)
        return result
    
    def test_empty_credentials(self):
        """Test case for empty username and password"""
        test_name = "Empty Credentials Test"
        print(f"\n{'='*50}")
        print(f"Running: {test_name}")
        print(f"{'='*50}")
        
        try:
            self.driver.get(self.url)
            time.sleep(2)
            
            # Try to login with empty fields
            login_button = self.driver.find_element(By.ID, "login-button")
            login_button.click()
            
            time.sleep(2)
            
            # Check if validation message appears or login is prevented
            if "login" in self.driver.current_url:
                result = {
                    "test_name": test_name,
                    "status": "PASSED",
                    "message": "System correctly prevented login with empty credentials"
                }
                self.results["passed"] += 1
                print(f"✓ {test_name} PASSED")
            else:
                raise Exception("Empty credentials allowed login")
        
        except Exception as e:
            result = {
                "test_name": test_name,
                "status": "FAILED",
                "message": f"Test failed: {str(e)}"
            }
            self.results["failed"] += 1
            print(f"✗ {test_name} FAILED: {str(e)}")
        
        self.results["total_tests"] += 1
        self.results["test_cases"].append(result)
        return result
    
    def generate_report(self, filename="test_results.json"):
        """
        Generate test results report
        
        Args:
            filename (str): Output filename for the report
        """
        # Calculate success rate
        if self.results["total_tests"] > 0:
            success_rate = (self.results["passed"] / self.results["total_tests"]) * 100
        else:
            success_rate = 0
        
        self.results["success_rate"] = f"{success_rate:.2f}%"
        
        # Save to JSON file
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=4)
        
        # Print summary
        print(f"\n{'='*50}")
        print("TEST SUMMARY")
        print(f"{'='*50}")
        print(f"Total Tests: {self.results['total_tests']}")
        print(f"Passed: {self.results['passed']} ✓")
        print(f"Failed: {self.results['failed']} ✗")
        print(f"Success Rate: {self.results['success_rate']}")
        print(f"\nDetailed report saved to: {filename}")
    
    def close(self):
        """Close the browser"""
        self.driver.quit()


# Main execution
if __name__ == "__main__":
    # IMPORTANT: Replace this URL with your actual test login page
    # For demo purposes, you can use: "https://the-internet.herokuapp.com/login"
    LOGIN_URL = "https://the-internet.herokuapp.com/login"
    
    # Initialize test automation
    tester = LoginTestAutomation(LOGIN_URL)
    
    try:
        # Test Case 1: Valid login
        tester.test_valid_login("tomsmith", "SuperSecretPassword!")
        
        # Test Case 2: Invalid username
        tester.test_invalid_login("wronguser", "SuperSecretPassword!", "wrong_username")
        
        # Test Case 3: Invalid password
        tester.test_invalid_login("tomsmith", "wrongpassword", "wrong_password")
        
        # Test Case 4: Both invalid
        tester.test_invalid_login("wronguser", "wrongpassword", "both_invalid")
        
        # Test Case 5: Empty credentials
        tester.test_empty_credentials()
        
        # Generate report
        tester.generate_report("part2-practical/task2-automated-testing/test_results/test_results.json")
        
    finally:
        # Close browser
        time.sleep(2)
        tester.close()
        print("\n✓ Browser closed. Testing complete!")