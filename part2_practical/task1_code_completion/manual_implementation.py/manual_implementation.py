"""
Task 1: Manual Implementation
Sort a list of dictionaries by a specific key
Author: [Your Name]
"""

def sort_dict_list_manual(dict_list, key, reverse=False):
    """
    Manually implemented function to sort a list of dictionaries by a specific key.
    
    Args:
        dict_list (list): List of dictionaries to sort
        key (str): The key to sort by
        reverse (bool): If True, sort in descending order. Default is False (ascending)
    
    Returns:
        list: Sorted list of dictionaries
    
    Raises:
        KeyError: If the specified key doesn't exist in any dictionary
        TypeError: If dict_list is not a list or contains non-dict items
    """
    # Input validation
    if not isinstance(dict_list, list):
        raise TypeError("First argument must be a list")
    
    if not dict_list:
        return []
    
    # Check if all items are dictionaries
    for item in dict_list:
        if not isinstance(item, dict):
            raise TypeError("All items in the list must be dictionaries")
    
    # Check if key exists in all dictionaries
    for item in dict_list:
        if key not in item:
            raise KeyError(f"Key '{key}' not found in all dictionaries")
    
    # Manual sorting using bubble sort (for educational purposes)
    # Note: This is O(n^2) complexity
    result = dict_list.copy()  # Create a copy to avoid modifying original
    n = len(result)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            # Compare adjacent elements
            if reverse:
                condition = result[j][key] < result[j + 1][key]
            else:
                condition = result[j][key] > result[j + 1][key]
            
            if condition:
                # Swap elements
                result[j], result[j + 1] = result[j + 1], result[j]
    
    return result


def sort_dict_list_pythonic(dict_list, key, reverse=False):
    """
    Pythonic implementation using built-in sorted() function.
    This is more efficient and idiomatic.
    
    Args:
        dict_list (list): List of dictionaries to sort
        key (str): The key to sort by
        reverse (bool): If True, sort in descending order
    
    Returns:
        list: Sorted list of dictionaries
    """
    return sorted(dict_list, key=lambda x: x[key], reverse=reverse)


# Test cases
if __name__ == "__main__":
    # Sample data
    students = [
        {"name": "Alice", "age": 25, "grade": 88},
        {"name": "Bob", "age": 22, "grade": 92},
        {"name": "Charlie", "age": 23, "grade": 85},
        {"name": "Diana", "age": 24, "grade": 95},
        {"name": "Eve", "age": 22, "grade": 90}
    ]
    
    print("Original list:")
    for student in students:
        print(student)
    
    print("\n" + "="*50)
    print("MANUAL IMPLEMENTATION (Bubble Sort)")
    print("="*50)
    
    # Sort by age (ascending)
    sorted_by_age = sort_dict_list_manual(students, "age")
    print("\nSorted by age (ascending):")
    for student in sorted_by_age:
        print(f"{student['name']}: {student['age']} years")
    
    # Sort by grade (descending)
    sorted_by_grade = sort_dict_list_manual(students, "grade", reverse=True)
    print("\nSorted by grade (descending):")
    for student in sorted_by_grade:
        print(f"{student['name']}: {student['grade']}")
    
    print("\n" + "="*50)
    print("PYTHONIC IMPLEMENTATION (Built-in sorted)")
    print("="*50)
    
    # Sort by name (ascending)
    sorted_by_name = sort_dict_list_pythonic(students, "name")
    print("\nSorted by name (ascending):")
    for student in sorted_by_name:
        print(student['name'])
    
    # Performance comparison
    import time
    
    # Create larger dataset
    large_dataset = [{"id": i, "value": i % 100} for i in range(1000, 0, -1)]
    
    # Test manual implementation
    start = time.time()
    sort_dict_list_manual(large_dataset, "value")
    manual_time = time.time() - start
    
    # Test pythonic implementation
    start = time.time()
    sort_dict_list_pythonic(large_dataset, "value")
    pythonic_time = time.time() - start
    
    print("\n" + "="*50)
    print("PERFORMANCE COMPARISON (1000 items)")
    print("="*50)
    print(f"Manual (Bubble Sort): {manual_time:.4f} seconds")
    print(f"Pythonic (Timsort): {pythonic_time:.4f} seconds")
    print(f"Speed improvement: {manual_time/pythonic_time:.2f}x faster")