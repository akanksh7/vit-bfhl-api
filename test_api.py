import requests
import json

def test_api(base_url="http://localhost:5000"):
    """
    Test the BFHL API with example cases
    """
    test_cases = [
        {
            "name": "Example A",
            "data": ["a", "1", "334", "4", "R", "$"],
            "expected": {
                "odd_numbers": ["1"],
                "even_numbers": ["334", "4"],
                "alphabets": ["A", "R"],
                "special_characters": ["$"],
                "sum": "339",
                "concat_string": "Ra"
            }
        },
        {
            "name": "Example B",
            "data": ["2", "a", "y", "4", "&", "-", "*", "5", "92", "b"],
            "expected": {
                "odd_numbers": ["5"],
                "even_numbers": ["2", "4", "92"],
                "alphabets": ["A", "Y", "B"],
                "special_characters": ["&", "-", "*"],
                "sum": "103",
                "concat_string": "ByA"
            }
        },
        {
            "name": "Example C",
            "data": ["A", "ABcD", "DOE"],
            "expected": {
                "odd_numbers": [],
                "even_numbers": [],
                "alphabets": ["A", "A", "B", "C", "D", "D", "O", "E"],
                "special_characters": [],
                "sum": "0",
                "concat_string": "EoDdCbAa"
            }
        }
    ]
    
    print(f"Testing API at {base_url}/bfhl\n")
    print("=" * 50)
    
    for test_case in test_cases:
        print(f"\n📝 Running {test_case['name']}...")
        print(f"Input: {json.dumps(test_case['data'])}")
        
        try:
            response = requests.post(
                f"{base_url}/bfhl",
                json={"data": test_case["data"]},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Status Code: {response.status_code}")
                print(f"Response: {json.dumps(result, indent=2)}")
                
                # Check key fields
                print("\n🔍 Validation:")
                for key in ["odd_numbers", "even_numbers", "alphabets", "special_characters", "sum", "concat_string"]:
                    if key in result:
                        expected = test_case["expected"].get(key)
                        actual = result.get(key)
                        match = "✓" if str(expected) == str(actual) else "✗"
                        print(f"  {match} {key}: {actual}")
                        if str(expected) != str(actual) and expected is not None:
                            print(f"    Expected: {expected}")
            else:
                print(f"❌ Error: Status Code {response.status_code}")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"❌ Error in {test_case['name']}: {str(e)}")
        
        print("-" * 50)

if __name__ == "__main__":
    # Test local server
    test_api()
    
    # To test deployed API, uncomment and replace with your URL:
    # test_api("https://your-app-name.vercel.app")