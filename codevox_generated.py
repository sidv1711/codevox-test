I'll help create an efficient prime number calculator function.

1. **Implementation Description:**
- Creating a function using the Sieve of Eratosthenes algorithm (efficient for large numbers)
- Including input validation and error handling
- Returning a list of prime numbers up to n
- Time complexity: O(n log log n)

2. **Code Changes:**
```python
def get_primes_up_to(n: int) -> list[int]:
    """
    Calculate all prime numbers up to n using Sieve of Eratosthenes.
    
    Args:
        n: Upper limit for prime number calculation
    Returns:
        List of prime numbers up to n
    Raises:
        ValueError: If n is less than 2
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 2:
        raise ValueError("Input must be greater than or equal to 2")

    # Initialize sieve array
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    
    # Implement Sieve of Eratosthenes
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    
    # Generate result list
    return [i for i, is_prime in enumerate(sieve) if is_prime]
```

3. **Files to Modify:**
- Create new file: `prime_calculator.py` or
- Add to existing math utilities module if available

4. **Merge Recommendation:**
Needs review because:
- This is a core algorithmic implementation
- Should have unit tests added
- Performance should be verified for large inputs

Would recommend adding basic unit tests before merging.