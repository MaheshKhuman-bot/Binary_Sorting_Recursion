def binary_search_recursion(data, key, low, high):
    if low > high:
        return None
    mid = (low + high) // 2
    mid_num = int(data[mid][0][1:]) 
    key_num = int(key[1:])
    if mid_num == key_num:
        return data[mid]
    elif key_num < mid_num:
        return binary_search_recursion(data, key, low, mid - 1)
    else:
        return binary_search_recursion(data, key, mid + 1, high)
def search_with_handling(data, key):
    try:
        if not data:
            raise ValueError("Data list is empty!")
        if not (isinstance(key, str) and key.startswith('k') and key[1:].isdigit()):
            raise TypeError("Key must be a string like 'k<number>'")
        clean_data = [x for x in data if isinstance(x, tuple) and len(x) == 2
                      and isinstance(x[0], str) and x[0].startswith('k')
                      and x[0][1:].isdigit()]
        if not clean_data:
            raise ValueError("No valid entries in dataset!")
        clean_data.sort(key=lambda x: int(x[0][1:]))
        result = binary_search_recursion(clean_data, key, 0, len(clean_data) - 1)
        if result:
            print(f"Found: {result}")
        else:
            print("Key not found")
    except Exception as e:
        print("Error:", e)
data = [('k1', 'value1'), ('k2', 'value2'), (3,), (4, 'apple'), 3, ('k3', 'value3')]
print("Test 1: Valid search")
search_with_handling(data, 'k1')       

print("\nTest 2: Invalid key type")
search_with_handling(data, 10)        

print("\nTest 3: Search not found")
search_with_handling(data, 'k999')      
