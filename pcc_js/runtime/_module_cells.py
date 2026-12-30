"""Target bindings for the current JS module's live lexical cells."""
from . import _values as _storage
from ._support import _Cell
from .units.runtime_source.core_ff9330b8ec.types import (
    Type_t2p_rt_core_ts_JsValue_977____173020b428 as _Value,
)

_VALUE, _INITIALIZED, _MUTABLE = range(3)


def module_cell(name, mutable):
    # The generated async module imports its binding provider at load time.
    from .units.runtime_source.source_async_aa1ed7527a import (
        Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e as AsyncCell,
    )
    label = name.get()
    return _Cell(AsyncCell(_Value._empty_0, False, mutable.get(), label))


def read_named(cell, name):
    reference = cell.get()
    if reference is None:
        return None
    binding = reference.get()
    # Preserve the original reference error and its requested import spelling.
    if not binding._read(_INITIALIZED):
        return None
    return _storage._copy_722c8d56560652(binding._read(_VALUE), False)


def _store(binding, value):
    field = binding._cell(_VALUE)
    field.value = _storage._store_722c8d56560652(field.value, value)


def initialize(cell, value):
    reference = cell.get()
    # The forwarding call copies the RHS before testing for reinitialization.
    copied = _storage._copy_722c8d56560652(value.get(), False)
    if reference is None:
        return None
    binding = reference.get()
    if binding._read(_INITIALIZED):
        return None
    _store(binding, copied)
    binding._write(_INITIALIZED, True)
    return True


def write(cell, value):
    reference = cell.get()
    if reference is None:
        return None
    binding = reference.get()
    if not binding._read(_INITIALIZED) or not binding._read(_MUTABLE):
        return None
    _store(binding, _storage._copy_722c8d56560652(value.get(), False))
    return True
