class PortableFault(Exception):
    def __init__(self, code, diagnostic):
        super().__init__(diagnostic)
        self.code = code
        self.diagnostic = diagnostic

class _Continue(Exception):
    pass

class _Break(Exception):
    pass

_UNINITIALIZED = object()
_MOVED = object()
"""Small storage/control mechanisms used by directly generated Python.

These objects contain values or Python callables, never executable IR nodes.
Per-type copy/store operations and function bodies are generated as Python code.
"""

class _Cell:
    __slots__ = ('_value', '_status', '_undefined', '__weakref__')
    _direct_reference_kind = 'cell'

    def __init__(self, value, initialized=True):
        self._value = value
        self._status = 0 if initialized else 1
        self._undefined = 0

    @property
    def value(self):
        # Non-observing storage access for statically generated stores. State
        # is independent of package-local sentinels, so foreign aliases agree.
        return self._value

    @value.setter
    def value(self, value):
        self._value = value
        self._status = 0
        self._undefined = 0

    def get(self):
        if self._status == 2:
            raise RuntimeError('read of moved portable T2 value')
        if self._status == 1 or self._undefined:
            raise PortableFault(1, 'uninitialized portable value')
        return self._value

    def mark_moved(self):
        self._value = None
        self._status = 2
        self._undefined = 0

    def clear(self):
        self._value = None
        self._status = 1
        self._undefined = 0

    def initialized(self):
        return self._status == 0

    def _direct_children(self):
        return (self._value,) if self._status == 0 else ()


def _reference_identity(value):
    if value is None:
        return (None, 0)
    if value._direct_reference_kind == 'view':
        return (value.storage, value.offset)
    if value._direct_reference_kind == 'accessor':
        return (value.domain, value.identity)
    return (value, 0)


class _Tuple:
    __slots__ = ('cells',)

    def __init__(self, cells):
        self.cells = cells

    def _direct_children(self):
        return (self.cells,)


class _Vector:
    __slots__ = ('cells', 'capacity', 'owner')

    def __init__(self, cells, capacity):
        self.cells = cells
        self.capacity = capacity
        self.owner = object()

    def _direct_children(self):
        return (self.cells,)
class _Return(BaseException):
    def __init__(self, value):
        self.value = value


class _Thrown(Exception):
    def __init__(self, type_key, value, managed=False):
        self.type_key = type_key
        self.value = value
        self.managed = managed

    def _direct_children(self):
        return (self.value,)


class _Exit(BaseException):
    def __init__(self, code):
        self.code = code


class _Abort(PortableFault):
    pass


class _Unwinding:
    def __init__(self, state, pending):
        self.state = state
        self.active = isinstance(pending, (_Thrown, PortableFault))

    def __enter__(self):
        if self.active:
            self.state._unwind_depth += 1

    def __exit__(self, kind, error, traceback):
        if self.active:
            self.state._unwind_depth -= 1


class _CleanupScope:
    def __init__(self, state):
        self.state = state
        self.actions = []
        self.active_roots = ()

    def __enter__(self):
        return self

    def defer(self, callback, policy, abort_code, abort_message, roots=()):
        self.actions.append((callback, policy, abort_code, abort_message, roots))

    def _direct_children(self):
        return (self.active_roots, [action[4] for action in self.actions])

    def __exit__(self, kind, original, traceback):
        pending = original
        if not isinstance(pending, (_Exit, _Abort)):
            while self.actions:
                callback, policy, code, message, self.active_roots = self.actions.pop()
                try:
                    with _Unwinding(self.state, pending):
                        callback()
                except BaseException as error:
                    if isinstance(error, (_Exit, _Abort)):
                        pending = error
                        break
                    local = isinstance(pending, (_Thrown, PortableFault))
                    abort = ((policy == 'AbortLocal' and local) or
                             (policy == 'Abort' and (local or self.state._unwind_depth > 0)))
                    if abort and isinstance(error, (_Thrown, PortableFault)):
                        pending = _Abort(code, message)
                        break
                    pending = error
        self.actions.clear()
        self.active_roots = ()
        if pending is not original:
            raise pending
        return False

"""Execution context shared by an explicitly linked package composition."""
import threading


class _LinkedValue:
    def __init__(self, context, value, type_key):
        self.context, self.value, self.type_key = context, value, type_key
        self.closed = False
        self.lease = context._heap.export(value, type_key) if context._heap is not None else None

    def close(self):
        with self.context._lock:
            if not self.closed:
                if self.lease is not None:
                    self.lease.close()
                self.value, self.lease, self.closed = None, None, True

    def __enter__(self):
        if self.closed:
            raise ValueError('released linked value')
        return self

    def __exit__(self, *ignored):
        self.close()

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass


class _Context:
    def __init__(self):
        self._heap = None
        self._lock = self._heap.lock if self._heap is not None else threading.RLock()
        self._native = None
        self._entry_mode = False
        self._unwind_depth = 0
        self._global_roots = []
        self._packages = set()
        self._package_errors = {}
        self._function_codes = {}
        self._closed = False
        if self._heap is not None:
            self._heap.programs.append(self)

    def _direct_children(self):
        return (self._global_roots, self._package_errors)

    def _require_open(self):
        if self._closed:
            raise ValueError('closed linked execution context')

    def _function_code(self, function):
        if function not in self._function_codes:
            self._function_codes[function] = len(self._function_codes) + 1
        return self._function_codes[function]

    def _export(self, value, type_key):
        return None if value is None else _LinkedValue(self, value, type_key)

    def _import(self, value, type_key):
        if value is None:
            return None
        if not isinstance(value, _LinkedValue) or value.closed or value.context is not self or value.type_key != type_key:
            raise TypeError('linked value requires its live context and declared type')
        return value.value

    def close(self):
        with self._lock:
            if not self._closed:
                pass
                self._closed = True


_default_context = _Context()

_DIRECT_ABI = "892fa862e13e5240e3cb56f2bdff144f869ca714ae82bfe4e879766f8fbb01af"
