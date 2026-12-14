# // stdlib
import sys

# // modules
if sys.platform == "win32":
    from .win32 import is_enabled, set_enabled
elif sys.platform == "darwin":
    from .mac import is_enabled, set_enabled
else:
    from .linux import is_enabled, set_enabled

# // constants
__all__ = ["FROZEN", "is_enabled", "set_enabled"]
FROZEN = getattr(sys, "frozen", False)
