I'll help create a prime number calculator function.

1. Description:
Implementing a prime number calculator using the Sieve of Eratosthenes algorithm, which is efficient for finding all primes up to n. Including input validation and proper error handling.

2. Code Changes:
```python
def get_primes_up_to(n: int) -> list[int]:
    """
    Calculate all prime numbers up to n using Sieve of Eratosthenes.
    
    Args:
        n: Upper limit for prime calculation
    Returns:
        List of prime numbers
    Raises:
        ValueError: If n is less than 2
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 2:
        raise ValueError("Input must be greater than or equal to 2")

    # Initialize the sieve
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    
    # Mark non-primes in sieve
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    
    # Collect prime numbers
    return [i for i, is_prime in enumerate(sieve) if is_prime]
```

3. Files to Modify:
- Create new file: `prime_calculator.py` in utils/math directory
- Update `__init__.py` to expose the function
- Add unit tests in `test_prime_calculator.py`

4. Review Recommendation:
Needs review due to:
- Performance impact for large numbers
- Critical mathematical functionality
- Need for test coverage verification