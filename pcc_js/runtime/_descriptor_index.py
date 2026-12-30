"""Direct Python string lookup for the pcc-js descriptor storage ABI.

jsReplaceProperties installs a new vector after deletion or reordering.
Appending preserves the preceding keys. Redefinition replaces the descriptor
at the same key. Neither the slots nor their allocation token owns any JS
value, so the cache is outside the managed object graph.
"""

from . import _values as _storage
from ._support import _Cell, PortableFault
from .units.runtime_source.core_ff9330b8ec.types import (
    Type_t2p_rt_core_ts_JsValue_977____173020b428 as _Value,
    Type_t2p_rt_core_ts_Property_4970____73041e626f as _Property,
)

# core.ts JsValue and Internal discriminants, and record field positions.
_STRING = 4
_SYMBOL = 6
_OBJECT = 7
_ORDINARY = 0
_ARRAY = 3
# The pinned Internal enum uses consecutive tags for function through class.
# Other kinds retain their own get/has hooks, including proxies and host objects.
_FUNCTION_KINDS = frozenset(range(4, 12))
_SIMPLE_DATA = _FUNCTION_KINDS | {_ORDINARY}
_PROTO = 0
_PROTO_BOUNDARY = 1
_PROPERTIES = 3
_INTERNAL = 6
_EXTENSIBLE = 9
_PROPERTY_BOUNDARY = 11
_KEY = 0
_VALUE = 1
_ACCESSOR = 4
_UNIMPLEMENTED = 8


class _StringSlots:
    __slots__ = ('owner', 'length', 'first')

    def __init__(self, owner):
        self.owner = owner
        self.length = 0
        self.first = {}


def _key_at(cell):
    reference = cell.get()
    if reference is None:
        return None
    key = reference.get()._read(_KEY)
    # Keep addressable keys and their fault checks on the generated path.
    if type(key._payload) is not tuple or key.tag not in (_STRING, _SYMBOL):
        return None
    return key


def string_slot(obj, properties, name):
    """Find the first occurrence. None requests the generated lookup."""
    cells = properties.cells
    count = len(cells)
    if count < 12:
        for position, cell in enumerate(cells):
            key = _key_at(cell)
            if key is None:
                return None
            if key.tag == _STRING and key._payload[0] == name:
                return position
        return -1

    index = getattr(obj, '_string_slots', None)
    if index is None or index.owner is not properties.owner or index.length > count:
        index = _StringSlots(properties.owner)
        obj._string_slots = index
    if index.length == count:
        return index.first.get(name, -1)
    for position in range(index.length, count):
        key = _key_at(cells[position])
        if key is None:
            obj._string_slots = None
            return None
        if key.tag == _STRING:
            index.first.setdefault(key._payload[0], position)
    index.length = count
    return index.first.get(name, -1)


def own_data(target, key_cell, *, string=False):
    """Follow ordinary prototypes, declining anything with observable hooks."""
    if target.tag != _OBJECT:
        return None
    reference = target._read(0)
    if reference is None:
        return None
    # Continue only through data-only ordinary objects. A long chain uses the
    # generated path, retaining the original receiver for any accessor.
    for depth in range(8):
        obj = reference.get()
        internal = obj._read(_INTERNAL)
        if internal.tag not in _SIMPLE_DATA and internal.tag != _ARRAY:
            return None
        if obj._read(_PROPERTY_BOUNDARY):
            return None
        payload = internal._snapshot()
        if depth == 0:
            key = key_cell.get()
            if not string:
                if key.tag != _STRING:
                    return None
                key = key._read(0)
        if internal.tag == _ARRAY:
            elements, present, shape = payload
            if key == 'length':
                if shape is None:
                    return None
                return _Value(3, (shape.get()._read(0),))
            index = _index_text(key)
            if index >= 0:
                if elements is None:
                    return None
                cells = elements.get().cells
                if index < len(cells):
                    if present is None:
                        return None
                    flags = present.get().cells
                    if index >= len(flags):
                        return None
                    if flags[int(index)].get():
                        return _storage._copy_722c8d56560652(cells[int(index)].get(), False)
                # A hole may still have a descriptor or an inherited value.
        storage = obj._read(_PROPERTIES)
        if storage is None:
            return None
        properties = storage.get()
        slot = string_slot(obj, properties, key)
        if slot is None:
            return None
        if slot >= 0:
            descriptor = properties.cells[slot].get().get()
            if descriptor._read(_UNIMPLEMENTED) or descriptor._read(_ACCESSOR):
                return None
            return _storage._copy_722c8d56560652(descriptor._read(_VALUE), False)
        if obj._read(_PROTO_BOUNDARY):
            return None
        proto = obj._read(_PROTO)
        if type(proto._payload) is not tuple:
            return None
        if proto.tag == 1:
            return _Value._empty_0
        if proto.tag != _OBJECT:
            return None
        reference = proto._read(0)
        if reference is None:
            return None
    return None


class NativeKeys:
    """Match one native inventory to the existing immutable descriptor keys.

    Installation uses the last implementation of a name, while ordinary
    property lookup uses the first slot. Keep the match set local to this
    installation. Symbols use their identity cells, strings their spelling.
    """
    __slots__ = ('original', 'last', 'matched')

    def __init__(self, keys):
        self.original = keys
        self.last = {key: index for index, key in enumerate(keys)}
        self.matched = set()

    @classmethod
    def from_properties(cls, storage):
        if storage is None:
            return None
        keys = []
        for cell in storage.get().cells:
            key = _key_at(cell)
            if key is None:
                return None
            keys.append(key._read(0))
        return cls(keys)

    def match(self, key):
        identity = key._read(0)
        self.matched.add(identity)
        return float(self.last.get(identity, -1))

    def known(self, position):
        return self.original[int(position)] in self.matched


def ordinary_slot(receiver, key_cell, *, object_value=False, raw_lookup=False):
    """Resolve string slots on unrestricted ordinary objects only.

    The definition path still checks extensibility, copies the key and value, and
    installs the descriptor using the generated store and growth policy.
    """
    reference = receiver.get()
    if object_value:
        reference = reference._read(0)
    if reference is None:
        return None
    obj = reference.get()
    internal = obj._read(_INTERNAL)
    kind = internal.tag
    if kind != _ORDINARY and not (raw_lookup and (kind in _FUNCTION_KINDS or kind == _ARRAY)):
        return None
    if obj._read(_PROPERTY_BOUNDARY):
        return None
    if raw_lookup and kind != _ORDINARY:
        internal._snapshot()
    key = key_cell.get()
    if key.tag != _STRING:
        return None
    storage = obj._read(_PROPERTIES)
    if storage is None:
        return None
    return string_slot(obj, storage.get(), key._read(0))


def get_string(receiver, name):
    return own_data(receiver.get(), name, string=True)


def get_value(receiver, key):
    return own_data(receiver.get(), key)


def get_from(target, key, receiver):
    # Only data properties can take the direct path. Accessors must observe
    # the original receiver and are handled by the linked implementation.
    return own_data(target.get(), key)


def find_slot(receiver, key):
    slot = ordinary_slot(receiver, key, raw_lookup=True)
    return None if slot is None else float(slot)


def has_own(receiver, key):
    value = receiver.get()
    if value.tag != _OBJECT or type(value._payload) is not tuple:
        return None
    slot = ordinary_slot(receiver, key, object_value=True)
    return None if slot is None else slot >= 0


def define_data(receiver, name, value, enumerable, writable, configurable):
    return define_string(receiver, name, value, (enumerable, writable, configurable))


def define_string(receiver, name_cell, value_cell, flags=None):
    """Build an ordinary data descriptor directly from a string argument.

    jsDefine takes a JsValue and implicit true flags. defineData takes an
    object reference and explicit flags. Leave exotic writes, failed
    extensions and boundary diagnostics to the generated operation.
    """
    reference = receiver.get()
    if flags is None:
        if reference.tag != _OBJECT:
            return False
        reference = reference._read(0)
    if reference is None:
        return False
    obj = reference.get()
    if obj._read(_INTERNAL).tag != _ORDINARY or obj._read(_PROPERTY_BOUNDARY):
        return False
    storage = obj._read(_PROPERTIES)
    if storage is None:
        return False
    properties = storage.get()
    name = name_cell.get()
    slot = string_slot(obj, properties, name)
    if slot is None or (slot < 0 and not obj._read(_EXTENSIBLE)):
        return False
    value = _storage._copy_722c8d56560652(value_cell.get(), False)
    if flags is None:
        enumerable = writable = configurable = True
    else:
        enumerable, writable, configurable = (flag.get() for flag in flags)
    descriptor = _Cell(_Property(_Value(_STRING, (name,)), value,
                                 _Value._empty_0, _Value._empty_0, False,
                                 enumerable, writable, configurable, ''))
    if slot >= 0:
        properties.cells[slot].value = descriptor
    else:
        # Mirror the generated vector push, including allocation identity.
        try:
            properties.cells.append(_Cell(descriptor))
            length = len(properties.cells)
            if length > properties.capacity:
                properties.capacity = max(length, properties.capacity * 2)
                properties.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
    return True


def has_property(target, key):
    """Read live string keys. A proxy, exotic object or boundary resumes JS."""
    value = target.get()
    if value.tag != _OBJECT or type(value._payload) is not tuple:
        return None
    name = key.get()
    for _ in range(8):
        reference = value._payload[0]
        if reference is None:
            return None
        obj = reference.get()
        if obj._read(_INTERNAL).tag != _ORDINARY or obj._read(_PROPERTY_BOUNDARY):
            return None
        storage = obj._read(_PROPERTIES)
        if storage is None:
            return None
        slot = string_slot(obj, storage.get(), name)
        if slot is None:
            return None
        if slot >= 0:
            return True
        if obj._read(_PROTO_BOUNDARY):
            return None
        value = obj._read(_PROTO)
        if type(value._payload) is not tuple:
            return None
        if value.tag == 1:
            return False
        if value.tag != _OBJECT:
            return None
    return None


def array_index(key):
    """Only canonical ASCII decimal strings through 2**32 - 2 are indices."""
    return _index_text(key.get())


def _index_text(text):
    if not 1 <= len(text) <= 10 or (len(text) > 1 and text[0] == '0'):
        return -1.0
    if not text.isascii() or not text.isdecimal():
        return -1.0
    number = int(text)
    return float(number) if number < 4294967295 else -1.0


def truthy(cell):
    value = cell.get()
    if type(value._payload) is not tuple:
        return None
    tag = value.tag
    if tag in (0, 1):
        return False
    if tag == 2:
        return value._payload[0]
    if tag == 3:
        number = value._payload[0]
        return number != 0 and number == number
    if tag == _STRING:
        return value._payload[0] != ''
    if tag in (_OBJECT, _SYMBOL):
        return True
    return None


def argument(arguments, index):
    position = index.get()
    reference = arguments.get()
    if reference is None:
        return None
    cells = reference.get().cells
    if position >= len(cells):
        return _Value._empty_0
    if not 0 <= position or int(position) != position:
        return None
    return _storage._copy_722c8d56560652(cells[int(position)].get(), False)


def own_key(cell):
    value = cell.get()
    if value.tag not in (_STRING, _SYMBOL):
        return None
    return _storage._copy_722c8d56560652(value, False)


def ordinary_prototype(cell):
    reference = cell.get()
    if reference is None:
        return None
    obj = reference.get()
    if obj._read(_INTERNAL).tag not in _SIMPLE_DATA or obj._read(_PROTO_BOUNDARY):
        return None
    return _storage._copy_722c8d56560652(obj._read(_PROTO), False)


def is_callable(cell):
    value = cell.get()
    if value.tag != _OBJECT:
        return False
    reference = value._read(0)
    if reference is None:
        return None
    kind = reference.get()._read(_INTERNAL).tag
    if kind == 1:  # Proxy callability belongs to its live proxy state.
        return None
    return kind in _FUNCTION_KINDS
