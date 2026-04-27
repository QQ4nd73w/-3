def array_diff(a: list, b: list) -> list:
    """1"""
    if not a:
        return []
    if not b:
        return list(a)
    bset = set(b)
    return [x for x in a if x not in bset]

def sum_pairs(nums: list, sum: int) -> list:
    """2"""
    seen = set()
    target = sum
    for x in nums:
        complement = target - x
        if complement in seen:
            return [complement, x]
        seen.add(x)
    return None

def remove_duplicate_ids(obj: dict) -> dict:
    """3"""
    owner = {}
    for k_str, vals in obj.items():
        try:
            k_num = int(k_str)
        except Exception:
            k_num = float('-inf')
        for ch in set(vals):
            if ch not in owner or k_num > owner[ch][0]:
                owner[ch] = (k_num, k_str)

    result = {}
    for k_str, vals in obj.items():
        seen = set()
        out = []
        for ch in vals:
            if ch in seen:
                continue
            seen.add(ch)
            if owner.get(ch) and owner[ch][1] == k_str:
                out.append(ch)
        result[k_str] = out
    return result

def lazy(n):
    """Декоратор: @lazy(n)

    Positive n: first call and then every n-th call afterwards runs (i.e. calls 1, 1+n, 1+2n...).
    Negative n: inverted — every |n|-th call is lazy (does nothing).
    n == 1 -> always run; n == -1 -> always lazy.
    """
    import functools

    def decorator(fn):
        counter = {'c': 0}

        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            counter['c'] += 1
            c = counter['c']
            if n is None:
                return fn(*args, **kwargs)
            if n > 0:
                if (c - 1) % n == 0:
                    return fn(*args, **kwargs)
                return None
            else:
                m = abs(n)
                if m == 0:
                    return fn(*args, **kwargs)
                if c % m == 0:
                    return None
                return fn(*args, **kwargs)

        return wrapper

    return decorator
