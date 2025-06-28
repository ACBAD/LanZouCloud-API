class LanZouCloudError(Exception):
    """Generic exception for LanZouCloud errors."""

    def __init__(self, code, message=None):
        self.code = code
        msg = message or f"LanZouCloud returned error code {code}"
        super().__init__(msg)

def raise_on_error(func):
    """Decorator to raise :class:`LanZouCloudError` if return code is not SUCCESS."""

    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        code = None
        if isinstance(result, int):
            code = result
        elif hasattr(result, 'code'):
            code = getattr(result, 'code')
        if code is not None and code != self.SUCCESS:
            raise LanZouCloudError(code)
        return result

    return wrapper
