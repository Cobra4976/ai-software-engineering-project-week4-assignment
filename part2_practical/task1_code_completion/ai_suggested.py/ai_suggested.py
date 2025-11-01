"""
Task 1: AI-Suggested Implementation
This code simulates what GitHub Copilot might suggest
Author: [Your Name]
Note: In real scenario, you would write comments/function signature and let Copilot complete it
"""

def sort_dict_list(data, sort_key, reverse=False):
    """
    Sort a list of dictionaries by a specific key.
    
    Example prompt to Copilot: "Create a function to sort list of dictionaries by key"
    """
    # AI-suggested implementation (typically suggests the most concise approach)
    return sorted(data, key=lambda item: item[sort_key], reverse=reverse)


def sort_with_error_handling(data, sort_key, reverse=False):
    """
    AI-suggested version with error handling
    Copilot often adds try-except when context suggests robustness is needed
    """
    try:
        return sorted(data, key=lambda item: item[sort_key], reverse=reverse)
    except KeyError:
        print(f"Error: Key '{sort_key}' not found in dictionary")
        return data
    except TypeError:
        print("Error: Invalid data type for sorting")
        return data


def sort_with_multiple_keys(data, primary_key, secondary_key=None, reverse=False):
    """
    AI-suggested advanced version with multiple sort keys
    Copilot might suggest this if function name implies complexity
    """
    if secondary_key:
        return sorted(
            data, 
            key=lambda item: (item[primary_key], item.get(secondary_key, 0)),
            reverse=reverse
        )
    return sorted(data, key=lambda item: item[primary_key], reverse=reverse)


def sort_with_custom_comparison(data, sort_key, reverse=False, case_sensitive=True):
    """
    AI-suggested version with custom string comparison
    Copilot often suggests this for string sorting scenarios
    """
    if case_sensitive:
        return sorted(data, key=lambda item: item[sort_key], reverse=reverse)
    else:
        return sorted(
            data, 
            key=lambda item: str(item[sort_key]).lower() if isinstance(item[sort_key], str) else item[sort_key],
            reverse=reverse
        )


# Test cases - AI often generates comprehensive test scenarios
if __name__ == "__main__":
    # Sample data
    products = [
        {"name": "Laptop", "price": 1200, "rating": 4.5},
        {"name": "Mouse", "price": 25, "rating": 4.2},
        {"name": "Keyboard", "price": 80, "rating": 4.7},
        {"name": "Monitor", "price": 300, "rating": 4.4},
        {"name": "Webcam", "price": 75, "rating": 4.1}
    ]
    
    print("="*60)
    print("AI-SUGGESTED IMPLEMENTATION TESTS")
    print("="*60)
    
    # Test 1: Basic sorting
    print("\n1. Sort by price (ascending):")
    sorted_products = sort_dict_list(products, "price")
    for p in sorted_products:
        print(f"  {p['name']}: ${p['price']}")
    
    # Test 2: Reverse sorting
    print("\n2. Sort by rating (descending):")
    sorted_products = sort_dict_list(products, "rating", reverse=True)
    for p in sorted_products:
        print(f"  {p['name']}: {p['rating']}⭐")
    
    # Test 3: Error handling
    print("\n3. Error handling test (invalid key):")
    result = sort_with_error_handling(products, "invalid_key")
    print(f"  Returned original list: {len(result) == len(products)}")
    
    # Test 4: Multiple keys
    employees = [
        {"name": "Alice", "department": "Engineering", "salary": 90000},
        {"name": "Bob", "department": "Engineering", "salary": 85000},
        {"name": "Charlie", "department": "Sales", "salary": 85000},
        {"name": "Diana", "department": "Sales", "salary": 90000}
    ]
    
    print("\n4. Sort by department, then by salary:")
    sorted_employees = sort_with_multiple_keys(employees, "department", "salary")
    for e in sorted_employees:
        print(f"  {e['name']} - {e['department']} - ${e['salary']}")
    
    # Test 5: Case-insensitive sorting
    items = [
        {"name": "apple", "quantity": 10},
        {"name": "Banana", "quantity": 15},
        {"name": "Cherry", "quantity": 8},
        {"name": "avocado", "quantity": 12}
    ]
    
    print("\n5. Case-insensitive name sorting:")
    sorted_items = sort_with_custom_comparison(items, "name", case_sensitive=False)
    for item in sorted_items:
        print(f"  {item['name']}")
    
    # Performance test
    import time
    
    print("\n" + "="*60)
    print("PERFORMANCE METRICS")
    print("="*60)
    
    # Generate large dataset
    large_data = [
        {"id": i, "value": i % 500, "name": f"item_{i}"} 
        for i in range(10000, 0, -1)
    ]
    
    # Measure sorting time
    start = time.time()
    sorted_data = sort_dict_list(large_data, "value")
    execution_time = time.time() - start
    
    print(f"\nSorted 10,000 items in {execution_time:.4f} seconds")
    print(f"Average time per item: {(execution_time/10000)*1000:.4f} ms")
    
    # Memory efficiency
    import sys
    print(f"Memory size of sorted list: {sys.getsizeof(sorted_data) / 1024:.2f} KB")
    
    print("\n" + "="*60)
    print("AI ADVANTAGES DEMONSTRATED:")
    print("="*60)
    print("✓ Concise implementation (1 line for basic sorting)")
    print("✓ Uses optimal built-in algorithm (Timsort - O(n log n))")
    print("✓ Flexible with lambda functions")
    print("✓ Includes error handling variations")
    print("✓ Supports advanced features (multiple keys, case-insensitive)")