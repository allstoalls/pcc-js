"""Compare direct JS values without boxing Map and Set keys for each probe."""
import math

from ._support import _reference_identity

_NUMBER = 3
_SYMBOL = 6
_OBJECT = 7


def strict(first, second):
    return equal(first.get(), second, 'strict')


def same(first, second):
    return equal(first.get(), second, 'same')


def zero(first, second):
    return equal(first.get(), second, 'zero')


def equal(left, right_cell, mode):
    """Return None for addressable values requiring the generated copy checks."""
    # Checking or copying the first operand can fault before the second
    # argument is read. Defer it without observing the other cell.
    tag = left.tag
    a = left._payload
    if type(a) is not tuple or not 0 <= tag <= _OBJECT:
        return None
    right = right_cell.get()
    b = right._payload
    if type(b) is not tuple or not 0 <= right.tag <= _OBJECT:
        return None
    if tag != right.tag:
        return False
    if tag < 2:
        return True
    x = a[0]
    y = b[0]
    if tag == _SYMBOL or tag == _OBJECT:
        return _reference_identity(x) == _reference_identity(y)
    if tag == _NUMBER and mode != 'strict':
        if x != x:
            return y != y
        if mode == 'same' and x == 0 and y == 0:
            return math.copysign(1, x) == math.copysign(1, y)
    return x == y


def entry_index(data_cell, key_cell):
    """Look at live keys in insertion order. Empty or dead slots never read the key."""
    reference = data_cell.get()
    if reference is None:
        return None
    entries = reference.get()
    storage = entries._read(0)
    if storage is None:
        return None
    keys = storage.get().cells
    # At eight slots the source switches to a maintained hash index.
    # Preserve bucket construction, identity allocation and deletion order.
    if len(keys) >= 8:
        return None
    if not keys:
        return -1.0
    live = entries._read(2)
    if live is None:
        return None
    flags = live.get().cells
    if len(flags) != len(keys):
        return None
    for index, flag in enumerate(flags):
        if not flag.get():
            continue
        matched = equal(keys[index].get(), key_cell, 'zero')
        if matched is None:
            return None
        if matched:
            return float(index)
    return -1.0
