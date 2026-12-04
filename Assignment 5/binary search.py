def binary_search(arr, target):

    def search(first, last):
        if first > last:
            return -1

        mid = (first + last) // 2

        if arr[mid] == target:
            return mid

        elif target < arr[mid]:
            return search(first, mid - 1)

        else:
            return search(mid + 1, last)

    return search(0, len(arr) - 1)

arr = [2, 5, 8, 12, 16, 23, 38]

print(binary_search(arr, 16))  
print(binary_search(arr, 2))   
print(binary_search(arr, 38))  
print(binary_search(arr, 10))  
print(binary_search([], 5))    
print(binary_search([7], 7))   