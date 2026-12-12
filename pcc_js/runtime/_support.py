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
    __slots__ = ('_value', '_state', '__weakref__')
    _direct_reference_kind = 'cell'

    # Zero means fully readable. A positive mask identifies unknown scalar
    # bytes. Negative states distinguish uninitialized (-1) and moved (-2).
    def __init__(self, value, initialized=True):
        self._value = value
        self._state = 0 if initialized else -1

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value):
        self._value = value
        self._state = 0

    def get(self):
        state = self._state
        if not state:
            return self._value
        if state == -2:
            raise RuntimeError('read of moved portable T2 value')
        raise PortableFault(1, 'uninitialized portable value')

    def mark_moved(self):
        self._value = None
        self._state = -2

    def clear(self):
        self._value = None
        self._state = -1

    def initialized(self):
        return self._state >= 0

    def _direct_children(self):
        return (self._value,) if self._state >= 0 else ()

    # Byte views in previously emitted modules use these two accessors.
    @property
    def _status(self):
        state = self._state
        return -state if state < 0 else 0

    @property
    def _undefined(self):
        state = self._state
        return state if state > 0 else 0

    @_undefined.setter
    def _undefined(self, mask):
        # A byte write first initializes the underlying scalar through value.
        if self._state >= 0:
            self._state = mask


class _RecordFields:
    """Keep field values inline until an operation needs a stable cell."""
    __slots__ = ('_fields', '_addressed')

    def _cell(self, index):
        bit = 1 << index
        if not self._addressed & bit:
            self._fields[index] = _Cell(self._fields[index])
            self._addressed |= bit
        return self._fields[index]

    def _read(self, index):
        field = self._fields[index]
        return field.get() if self._addressed & (1 << index) else field

    def _peek(self, index):
        field = self._fields[index]
        return field.value if self._addressed & (1 << index) else field

    def _write(self, index, value):
        if self._addressed & (1 << index):
            self._fields[index].value = value
        else:
            self._fields[index] = value

    def _direct_children(self):
        return self._fields


class _FlatEnum:
    """Materialize stable payload cells only when a place needs their identity."""
    __slots__ = ('tag', '_payload')

    def __init__(self, tag, payload):
        self.tag = tag
        self._payload = payload

    @property
    def cells(self):
        if type(self._payload) is tuple:
            self._payload = [_Cell(v) for v in self._payload]
        return self._payload

    def _read(self, index):
        payload = self._payload
        return payload[index] if type(payload) is tuple else payload[index].get()

    def _snapshot(self):
        payload = self._payload
        return payload if type(payload) is tuple else tuple(cell.get() for cell in payload)

    def _store_payload(self, source):
        # Observe the entire source before modifying any aliased destination.
        values = source._snapshot()
        if type(self._payload) is tuple:
            self._payload = values
        else:
            for cell, value in zip(self._payload, values):
                cell.value = value
        return self

    def _direct_children(self):
        return self._payload


def _reference_identity(value):
    if value is None:
        return (None, 0)
    if value._direct_reference_kind == 'view':
        return (value.storage, value.offset)
    if value._direct_reference_kind == 'accessor':
        return (value.domain, value.identity)
    return (value, 0)


class _Function:
    __slots__ = ('code', 'invoke', 'clone', 'key', 'roots')

    def __init__(self, code, invoke, clone, key, roots=()):
        self.code = code
        self.invoke = invoke
        self.clone = clone
        self.key = key
        self.roots = roots

    def _direct_children(self):
        return self.roots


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
"""Conditional storage over generated values; no executable program data."""
import threading

_SCALAR_ROOT_TYPES = (float, int, str, bytes)


class _Heap:
    def __init__(self):
        self.lock = threading.RLock()
        self.programs = []
        self.frames = []
        self._spare_frames = []
        self.statement_context = _RootStatement(self.frames)
        self.scope_context = _RootScope(self.frames)
        self.tables = {}
        self.leases = {}
        self.next_lease = 0
        self.work = 0
        self._budget = 128
        self._poll_at = 128
        self.quiet_scans = 0
        self._weak_growth = 0
        self._growth_budget = 128
        self._force_collection = False
        self.collections = 0
        self.retired = 0

    def frame(self, state, arguments):
        arguments = tuple(arguments)
        try:
            frame = self._spare_frames.pop()
        except IndexError:
            return _Roots(self, state, arguments)
        frame.state = state
        frame.arguments = arguments
        return frame

    @property
    def force_collection(self):
        return self._force_collection

    @force_collection.setter
    def force_collection(self, enabled):
        self._force_collection = enabled
        self._arm_poll()

    @property
    def budget(self):
        return self._budget

    @budget.setter
    def budget(self, value):
        self._budget = value
        self._arm_poll()

    @property
    def weak_growth(self):
        return self._weak_growth

    @weak_growth.setter
    def weak_growth(self, value):
        self._weak_growth = value
        self._arm_poll()

    @property
    def growth_budget(self):
        return self._growth_budget

    @growth_budget.setter
    def growth_budget(self, value):
        self._growth_budget = value
        self._arm_poll()

    def _arm_poll(self):
        urgent = self._force_collection or self._weak_growth >= self._growth_budget
        self._poll_at = 0 if urgent else self._budget

    def collect(self, extra_roots=()):
        # Table registries and their physical strong keys are not roots.
        pending = list(self.programs) + list(self.frames) + list(self.leases.values())
        pending.extend(extra_roots)
        marked = set()
        waiting = {}
        while pending:
            value = pending.pop()
            cell = type(value) is _Cell
            if value is None or (not cell and isinstance(value, _SCALAR_ROOT_TYPES)):
                continue
            identity = id(value)
            if identity in marked:
                continue
            marked.add(identity)
            if waiting:
                pending.extend(waiting.pop(identity, ()))
            if cell:
                if value._state >= 0:
                    pending.append(value._value)
            elif isinstance(value, _WeakMap):
                for key, pair in value.entries.items():
                    if key in marked:
                        pending.append(pair[1])
                    else:
                        waiting.setdefault(key, []).append(pair[1])
            elif isinstance(value, dict):
                pending.extend(value.keys())
                pending.extend(value.values())
            elif isinstance(value, (tuple, list)):
                pending.extend(value)
            else:
                trace = getattr(value, '_direct_children', None)
                if trace is not None:
                    pending.extend(trace())
        retired_before = self.retired
        for identity, table in list(self.tables.items()):
            if identity not in marked:
                self.retired += len(table.entries)
                table.entries.clear()
                del self.tables[identity]
            else:
                for key in list(table.entries):
                    if key not in marked:
                        del table.entries[key]
                        self.retired += 1
        self.work = 0
        # A walk that frees few entries relative to the live graph has low
        # yield. Back off periodic walks after such a scan. New weak storage
        # still has its own growth budget, and a quiet heap has a deadline.
        reclaimed = self.retired - retired_before
        low_yield = reclaimed <= len(marked) // 256
        self.quiet_scans = min(6, self.quiet_scans + 1) if low_yield else 0
        self._weak_growth = 0
        self._growth_budget = max(128, len(self.tables) + sum(len(t.entries) for t in self.tables.values()))
        self.budget = max(128, 2 * len(marked)) << self.quiet_scans
        self.collections += 1

    def poll(self, extra_roots=()):
        if self.tables:
            self.work += 1
            if self.work >= self._poll_at:
                self.collect(extra_roots)

    def collect_idle(self):
        with self.lock:
            if self.frames:
                raise RuntimeError('explicit collection requires an idle direct program')
            self.collect()

    def export(self, value, type_key):
        return None if value is None else _HostValue(self, value, type_key)

    def import_value(self, value, type_key):
        if value is None:
            return None
        if not isinstance(value, _HostValue) or value.token is None:
            raise TypeError('managed arguments require a live direct host value')
        if value.heap is not self or value.type_key != type_key:
            raise TypeError('managed argument context or type mismatch')
        return value.value


class _Roots:
    __slots__ = ('heap', 'state', 'arguments', 'scopes', 'operands')

    def __init__(self, heap, state, arguments):
        self.heap = heap
        self.state = state
        self.arguments = arguments
        self.scopes = [[]]
        self.operands = [[]]

    def __enter__(self):
        self.heap.lock.acquire()
        self.heap.frames.append(self)
        return self

    def __exit__(self, kind, error, traceback):
        assert self.heap.frames[-1] is self
        heap = self.heap
        heap.frames.pop()
        try:
            # Only empty storage is reusable. Release all application values
            # while this thread still owns the context.
            self.arguments = ()
            self.state = None
            self.scopes[0].clear()
            self.operands[0].clear()
            if len(heap._spare_frames) < 32:
                heap._spare_frames.append(self)
        finally:
            heap.lock.release()

    def keep(self, value):
        if value is not None and not isinstance(value, _SCALAR_ROOT_TYPES):
            self.operands[-1].append(value)
        return value

    def bind(self, cell):
        self.scopes[-1].append(cell)
        return cell

    def scope(self):
        return self.heap.scope_context

    def statement(self):
        return self.heap.statement_context

    def _direct_children(self):
        return (self.state, self.arguments, self.scopes, self.operands)


# The execution lock serializes frames. A nested call removes its own frame
# before the caller's context exits. Managers never own per-entry state.
class _RootScope:
    def __init__(self, frames):
        self.frames = frames

    def __enter__(self):
        roots = self.frames[-1]
        roots.scopes.append([])
        roots.operands.append([])

    def __exit__(self, kind, error, traceback):
        roots = self.frames[-1]
        roots.scopes.pop()
        roots.operands.pop()
        if error is not None and isinstance(error, (_Thrown, _Return)):
            roots.keep(error.value)


class _RootStatement:
    __slots__ = ('frames',)

    def __init__(self, frames):
        self.frames = frames

    def __enter__(self):
        self.frames[-1].operands.append([])

    def __exit__(self, kind, error, traceback):
        roots = self.frames[-1]
        roots.operands.pop()
        if error is not None and isinstance(error, (_Thrown, _Return)):
            roots.keep(error.value)
        # Inline poll() here: statement exit is the most frequent checkpoint.
        heap = roots.heap
        if heap.tables:
            heap.work += 1
            if heap.work >= heap._poll_at:
                heap.collect()


class _WeakMap:
    def __init__(self, heap):
        self.heap = heap
        self.entries = {}
        heap.tables[id(self)] = self
        heap.weak_growth += 1

    def set_entry(self, key, value):
        identity = id(key)
        if identity not in self.entries:
            self.heap.weak_growth += 1
        self.entries[identity] = (key, value)

    def check(self, heap, key, code, message):
        if self.heap is not heap or getattr(key, '_direct_reference_kind', None) != 'cell':
            raise PortableFault(code, message)


class _HostValue:
    """Owned opaque result of a direct typed API; close releases its root."""
    def __init__(self, heap, value, type_key):
        self.heap, self.value, self.type_key = heap, value, type_key
        with heap.lock:
            heap.next_lease += 1
            self.token = heap.next_lease
            heap.leases[self.token] = value

    def close(self):
        with self.heap.lock:
            if self.token is not None:
                del self.heap.leases[self.token]
                self.token, self.value = None, None

    def __enter__(self):
        if self.token is None:
            raise ValueError('released direct host value')
        return self

    def __exit__(self, *ignored):
        self.close()

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass
"""Native text primitives over scalar values; shared by both Python emitters."""
import math as _t2p_math
import decimal as _t2p_decimal
import struct as _t2p_text_struct

def _t2p_text_round32(value):
    try:
        return _t2p_text_struct.unpack("<f", _t2p_text_struct.pack("<f", value))[0]
    except OverflowError:
        return -float("inf") if value < 0 else float("inf")

def _t2p_decimal_literal(text):
    # [+-]? (digits [. digits?] | . digits) ([eE] [+-]? digits)?, ASCII only
    i, n = 0, len(text)
    if i < n and text[i] in '+-': i += 1
    start = i
    while i < n and '0' <= text[i] <= '9': i += 1
    whole = i > start
    fraction = False
    if i < n and text[i] == '.':
        i += 1
        mark = i
        while i < n and '0' <= text[i] <= '9': i += 1
        fraction = i > mark
    if not (whole or fraction): return False
    if i < n and text[i] in 'eE':
        i += 1
        if i < n and text[i] in '+-': i += 1
        mark = i
        while i < n and '0' <= text[i] <= '9': i += 1
        if i == mark: return False
    return i == n

def _t2p_float_text(value, bits, style):
    significant = style.startswith('Significant(')
    if significant:
        digits = int(style[len('Significant('):-1])
        return format(value, '.' + str(digits) + 'g')
    if _t2p_math.isnan(value): return 'NaN'
    if _t2p_math.isinf(value):
        if style == 'Decimal': return '-Infinity' if value < 0 else 'Infinity'
        if style == 'Spaced': return '-Inf' if value < 0 else '+Inf'
        return '-inf' if value < 0 else 'inf'
    if bits == 32:
        text = format(value, '.9g')
        for digits in range(1, 10):
            candidate = format(value, '.' + str(digits) + 'g')
            if _t2p_text_round32(float(candidate)) == value:
                text = candidate; break
    else: text = repr(value)
    decimal = _t2p_decimal.Decimal(text)
    fixed = format(decimal, 'f')
    if '.' in fixed: fixed = fixed.rstrip('0').rstrip('.')
    magnitude = abs(value)
    scientific = ((style == 'Debug' and (magnitude >= 1e16 or 0 < magnitude < 1e-4)) or
                  (style == 'Decimal' and (magnitude >= 1e21 or 0 < magnitude < 1e-6)) or
                  (style == 'Spaced' and (magnitude >= 1e6 or 0 < magnitude < 1e-4)))
    if scientific:
        parts = decimal.as_tuple()
        digits = ''.join(str(d) for d in parts.digits)
        exponent = parts.exponent + len(digits) - 1
        digits = digits.rstrip('0') or '0'
        mantissa = digits[0] + ('.' + digits[1:] if len(digits) > 1 else '')
        sign = '-' if parts.sign else ''
        suffix = str(exponent)
        if style == 'Decimal' and exponent >= 0: suffix = '+' + suffix
        if style == 'Spaced': suffix = ('+' if exponent >= 0 else '-') + str(abs(exponent)).zfill(2)
        return sign + mantissa + 'e' + suffix
    if style == 'Debug' and '.' not in fixed: fixed += '.0'
    return fixed

"""Native process observations, with source protocols kept in source libraries."""
import os
import sys


def _host_process(which, operand, entry, code, message):
    try:
        if which == 'arguments' or which == 'environment_names':
            values = list(sys.argv[1:]) if which == 'arguments' else list(os.environ)
            for value in values:
                value.encode('utf-8', 'strict')
            return values
        if which == 'platform':
            platform = {'linux':'linux', 'darwin':'macos', 'win32':'windows'}.get(sys.platform)
            if platform is None:
                raise PortableFault(code, message)
            return platform
        if which == 'os_release':
            value = os.uname().release
            value.encode('utf-8', 'strict')
            return value
        if which == 'pid':
            return os.getpid()
        if which == 'entry':
            return entry
        if which == 'terminal':
            return os.isatty(operand)
        if which == 'cwd':
            value = os.getcwd()
            value.encode('utf-8', 'strict')
            return value
        if '\0' in operand:
            raise PortableFault(code, message)
        value = None if not operand or '=' in operand else os.environ.get(operand)
        if value is not None:
            value.encode('utf-8', 'strict')
        return (value is not None, value if value is not None else '')
    except (OSError, ValueError, UnicodeError, MemoryError, AttributeError):
        raise PortableFault(code, message)

import os

import os as _t2p_os
import time as _t2p_clock_time
import threading as _t2p_host_threading
import errno as _t2p_errno
import threading as _t2p_io_threading
from collections import deque as _t2p_io_deque
import os as _t2p_child_os
import errno as _t2p_child_errno
from collections import deque as _t2p_child_deque

class _NativeServices:
    pass

def _new_native_services():
    result = _NativeServices()

    # One native clock origin per emitted artifact, before source initialization.
    try:
        _t2p_clock_start = _t2p_clock_time.monotonic_ns()
        _t2p_clock_origin = _t2p_clock_time.time_ns() // 1000
        _t2p_clock_valid = 0 <= _t2p_clock_origin <= 9223372036854775807
    except (OSError, OverflowError):
        _t2p_clock_valid = False
    def _t2p_host_clock_read(which):
        if which == 'wall':
            try:
                value = _t2p_clock_time.time_ns() // 1000000
                return value if -9223372036854775808 <= value <= 9223372036854775807 else None
            except (OSError, OverflowError):
                return None
        if not _t2p_clock_valid: return None
        try:
            value = _t2p_clock_origin if which == 'origin' else _t2p_clock_time.monotonic_ns() - _t2p_clock_start
            return value if 0 <= value <= 9223372036854775807 else None
        except (OSError, OverflowError):
            return None


    def _t2p_host_local_utc_offset(milliseconds):
        try:
            offset = _t2p_clock_time.localtime(milliseconds // 1000).tm_gmtoff
            return offset if -9223372036854775808 <= offset <= 9223372036854775807 else None
        except (OSError, OverflowError, ValueError, AttributeError):
            return None
    # Only native state crosses producer threads; the interpreter graph stays local.
    _t2p_host_wake_condition = _t2p_host_threading.Condition()
    _t2p_host_wake_generation = 0
    _t2p_host_wake_exhausted = False

    def _t2p_host_wake_epoch():
        with _t2p_host_wake_condition:
            return None if _t2p_host_wake_exhausted else _t2p_host_wake_generation

    def _t2p_host_wake_signal():
        nonlocal _t2p_host_wake_generation, _t2p_host_wake_exhausted
        with _t2p_host_wake_condition:
            ok = not _t2p_host_wake_exhausted and _t2p_host_wake_generation < (1 << 63) - 1
            if ok: _t2p_host_wake_generation += 1
            else: _t2p_host_wake_exhausted = True
            _t2p_host_wake_condition.notify_all()
            return ok

    def _t2p_host_wake_wait(observed):
        with _t2p_host_wake_condition:
            if _t2p_host_wake_exhausted or observed < 0 or observed > _t2p_host_wake_generation: return None
            while observed == _t2p_host_wake_generation:
                _t2p_host_wake_condition.wait()
                if _t2p_host_wake_exhausted: return None
            return _t2p_host_wake_generation

    def _t2p_host_wake_wait_until(observed, deadline):
        if not 0 <= deadline <= 9223372036854775807: return None
        try:
            with _t2p_host_wake_condition:
                while True:
                    if _t2p_host_wake_exhausted or observed < 0 or observed > _t2p_host_wake_generation: return None
                    if observed != _t2p_host_wake_generation: return _t2p_host_wake_generation
                    now = _t2p_host_clock_read('elapsed')
                    if now is None: return None
                    if now >= deadline: return _t2p_host_wake_generation
                    _t2p_host_wake_condition.wait(min(deadline - now, 86400000000000) / 1000000000)
        except (OSError, OverflowError, RuntimeError):
            return None
    # Synchronous POSIX host primitives; source scheduling/errors are separate.

    def _t2p_fs_code(error):
        return _t2p_errno.errorcode.get(error.errno, 'EUNKNOWN')

    def _t2p_fs_host(path, data, mode, how, directory):
        if _t2p_os.name != 'posix':
            return ('ENOTSUP', 'POSIX filesystem profile unavailable', 0, 'host', '', '', '', '')
        if '\x00' in path or mode > 0o777:
            return ('EINVAL', 'invalid path or permission mode', 0, 'validate', '', '', '', '')
        if how == 'Rename':
            destination = data.decode('utf-8')
            if '\x00' in destination: return ('EINVAL', 'invalid destination path', 0, 'validate', '', '', '', '')
            try:
                _t2p_os.rename(path, destination)
                return ('', '', 0, '', '', '', '', '')
            except OSError as error:
                return (_t2p_fs_code(error), str(error), 0, 'rename', '', '', 'posix:'+str(error.errno) if error.errno is not None else '', '')
        if how in ('Unlink', 'RemoveDirectory'):
            try:
                if how == 'Unlink': _t2p_os.unlink(path)
                else: _t2p_os.rmdir(path)
                return ('', '', 0, '', '', '', '', '')
            except OSError as error:
                return (_t2p_fs_code(error), str(error), 0, 'unlink' if how == 'Unlink' else 'rmdir', '', '', 'posix:'+str(error.errno) if error.errno is not None else '', '')
        if how == 'Access':
            if mode > 7: return ('EINVAL', 'invalid access mode', 0, 'validate', '', '', '', '')
            # os.access returns only a Bool and discards errno; retain the actual
            # native error identity instead of guessing from a second stat.
            import ctypes
            libc = ctypes.CDLL(None, use_errno=True)
            access = libc.access
            access.argtypes = (ctypes.c_char_p, ctypes.c_int)
            access.restype = ctypes.c_int
            if access(_t2p_os.fsencode(path), mode) == 0: return ('', '', 0, '', '', '', '', '')
            number = ctypes.get_errno()
            return (_t2p_errno.errorcode.get(number, 'EUNKNOWN'), _t2p_os.strerror(number), 0, 'access', '', '', 'posix:'+str(number), '')
        if how in ('InspectFollow','InspectLink'):
            try:
                import stat as _fs_stat
                info = _t2p_os.stat(path, follow_symlinks=(how == 'InspectFollow'))
                kind = 1 if _fs_stat.S_ISDIR(info.st_mode) else 2 if _fs_stat.S_ISREG(info.st_mode) else 3 if _fs_stat.S_ISLNK(info.st_mode) else 4
                return ('', '', kind, '', '', '', '', '')
            except OSError as error:
                return (_t2p_fs_code(error), str(error), 0, 'stat' if how == 'InspectFollow' else 'lstat', '', '', 'posix:'+str(error.errno) if error.errno is not None else '', '')
        if directory:
            try:
                _t2p_os.mkdir(path, mode)
                return ('', '', 0, '', '', '', '', '')
            except OSError as error:
                return (_t2p_fs_code(error), str(error), 0, 'mkdir', '', '', 'posix:'+str(error.errno) if error.errno is not None else '', '')
        flags = (_t2p_os.O_RDWR if how == 'ExistingReadWrite' else _t2p_os.O_WRONLY)
        if how == 'CreateNew': flags |= _t2p_os.O_CREAT | _t2p_os.O_EXCL
        elif how == 'CreateOrTruncate': flags |= _t2p_os.O_CREAT | _t2p_os.O_TRUNC
        elif how == 'CreateOrAppend': flags |= _t2p_os.O_CREAT | _t2p_os.O_APPEND
        elif how == 'ExistingTruncate': flags |= _t2p_os.O_TRUNC
        elif how == 'ExistingAppend': flags |= _t2p_os.O_APPEND
        flags |= getattr(_t2p_os, 'O_CLOEXEC', 0)
        try: descriptor = _t2p_os.open(path, flags, mode)
        except OSError as error:
            return (_t2p_fs_code(error), str(error), 0, 'open', '', '', 'posix:'+str(error.errno) if error.errno is not None else '', '')
        count = 0
        code = message = phase = close_code = close_message = native_identity = close_identity = ''
        try:
            while count < len(data):
                try: written = _t2p_os.write(descriptor, data[count:count+1048576])
                except InterruptedError: continue
                if written <= 0:
                    code, message, phase = 'EIO', 'incomplete file write', 'write'
                    break
                count += written
        except OSError as error:
            code, message, phase = _t2p_fs_code(error), str(error), 'write'
            native_identity = 'posix:'+str(error.errno) if error.errno is not None else ''
        finally:
            try: _t2p_os.close(descriptor)
            except OSError as error:
                close_code, close_message = _t2p_fs_code(error), str(error)
                close_identity = 'posix:'+str(error.errno) if error.errno is not None else ''
                if not code: code, message, phase, native_identity = close_code, close_message, 'close', close_identity
        return (code, message, count, phase, close_code, close_message, native_identity, close_identity)

    def _t2p_fs_identity(path, follow):
        if _t2p_os.name != 'posix': return (('ENOTSUP','POSIX metadata unavailable',0,'host','','','',''),0,0,0)
        if '\x00' in path: return (('EINVAL','invalid path',0,'validate','','','',''),0,0,0)
        try:
            import stat
            info=_t2p_os.stat(path,follow_symlinks=follow)
            kind=1 if stat.S_ISDIR(info.st_mode) else 2 if stat.S_ISREG(info.st_mode) else 3 if stat.S_ISLNK(info.st_mode) else 4
            return (('','',kind,'','','','',''),info.st_mode & 0xffffffff,info.st_dev & ((1<<64)-1),info.st_ino & ((1<<64)-1))
        except OSError as error:
            return ((_t2p_fs_code(error),str(error),0,'stat' if follow else 'lstat','','','posix:'+str(error.errno),''),0,0,0)

    def _t2p_fs_readlink(path):
        if _t2p_os.name != 'posix': return (('ENOTSUP','POSIX readlink unavailable',0,'host','','','',''),b'')
        if '\x00' in path: return (('EINVAL','invalid path',0,'validate','','','',''),b'')
        try:
            data=_t2p_os.readlink(path.encode('utf8'))
            return (('','',len(data),'','','','',''),data)
        except OSError as error:
            return ((_t2p_fs_code(error),str(error),0,'readlink','','','posix:'+str(error.errno),''),b'')

    # Native file ownership and leases; no T2 cell, callback or frame is stored here.
    _t2p_files_lock = _t2p_io_threading.RLock()
    _t2p_files_next = 1
    _t2p_files = {}

    class _t2p_NativeFile:
        def __init__(self, identity, descriptor):
            self.identity = identity
            self.descriptor = descriptor
            self.meta = _t2p_io_threading.Condition()
            self.operation = _t2p_io_threading.Lock()
            self.references = 0
            self.closing = False

    def _t2p_fs_result_error(error, stage):
        return (_t2p_fs_code(error), str(error), 0, stage, '', '', 'posix:'+str(error.errno) if error.errno is not None else '', '')

    def _t2p_file_open(path, mode, how):
        nonlocal _t2p_files_next
        if _t2p_os.name != 'posix': return (('ENOTSUP','POSIX filesystem profile unavailable',0,'host','','','',''),0)
        if chr(0) in path or mode > 0o777: return (('EINVAL','invalid path or permission mode',0,'validate','','','',''),0)
        flags = (_t2p_os.O_RDONLY if how == 'ExistingReadOnly' else _t2p_os.O_RDWR if how == 'ExistingReadWrite' else _t2p_os.O_WRONLY) | getattr(_t2p_os, 'O_CLOEXEC', 0)
        if how == 'CreateNew': flags |= _t2p_os.O_CREAT | _t2p_os.O_EXCL
        elif how == 'CreateOrTruncate': flags |= _t2p_os.O_CREAT | _t2p_os.O_TRUNC
        elif how == 'CreateOrAppend': flags |= _t2p_os.O_CREAT | _t2p_os.O_APPEND
        elif how == 'ExistingTruncate': flags |= _t2p_os.O_TRUNC
        elif how == 'ExistingAppend': flags |= _t2p_os.O_APPEND
        try: descriptor = _t2p_os.open(path, flags, mode)
        except OSError as error: return (_t2p_fs_result_error(error,'open'),0)
        try:
            with _t2p_files_lock:
                if _t2p_files_next >= 1 << 63: raise MemoryError('native file key space exhausted')
                identity = (1 << 63) | _t2p_files_next
                _t2p_files_next += 1
                _t2p_files[identity] = _t2p_NativeFile(identity, descriptor)
            return (('', '', 0, '', '', '', '', ''), identity)
        except BaseException:
            _t2p_os.close(descriptor)
            raise

    def _t2p_file_capture(identity, closing):
        with _t2p_files_lock:
            file = _t2p_files.get(identity)
            if file is None: return None
            with file.meta:
                if file.closing: return None
                if closing:
                    file.closing = True
                    del _t2p_files[identity]
                else: file.references += 1
            return file

    def _t2p_file_rollback(file, closing):
        if closing:
            with _t2p_files_lock:
                with file.meta:
                    file.closing = False
                    _t2p_files[file.identity] = file
        else:
            with file.meta:
                file.references -= 1
                file.meta.notify_all()

    def _t2p_file_write(file, data):
        try:
            with file.operation:
                while True:
                    try:
                        count = _t2p_os.write(file.descriptor, data)
                        return ('', '', count, '', '', '', '', '')
                    except InterruptedError: continue
                    except OSError as error: return _t2p_fs_result_error(error, 'write')
        finally: _t2p_file_rollback(file, False)

    def _t2p_file_sync(file):
        try:
            with file.operation:
                while True:
                    try:
                        _t2p_os.fsync(file.descriptor)
                        return ('', '', 0, '', '', '', '', '')
                    except InterruptedError: continue
                    except OSError as error: return _t2p_fs_result_error(error, 'fsync')
        finally: _t2p_file_rollback(file, False)

    def _t2p_file_inspect(file):
        try:
            import stat
            while True:
                try:
                    info = _t2p_os.fstat(file.descriptor)
                    if info.st_size < 0: return (('EIO','negative native file size',0,'fstat','','','',''),False)
                    return (('','',info.st_size,'','','','',''),stat.S_ISREG(info.st_mode))
                except InterruptedError: continue
                except OSError as error: return (_t2p_fs_result_error(error,'fstat'),False)
        finally: _t2p_file_rollback(file,False)

    def _t2p_file_read(file, maximum):
        try:
            if maximum > 1048576: return (('EINVAL','native read maximum exceeds 1 MiB',0,'validate','','','',''),b'')
            with file.operation:
                while True:
                    try:
                        data = _t2p_os.read(file.descriptor, maximum)
                        return (('', '', len(data), '', '', '', '', ''), data)
                    except InterruptedError: continue
                    except OSError as error: return (_t2p_fs_result_error(error, 'read'), b'')
        finally: _t2p_file_rollback(file, False)

    def _t2p_file_close(file):
        with file.meta:
            while file.references: file.meta.wait()
        try:
            _t2p_os.close(file.descriptor)
            return ('', '', 0, '', '', '', '', '')
        except OSError as error:
            code = _t2p_fs_code(error)
            native = 'posix:'+str(error.errno) if error.errno is not None else ''
            return (code, str(error), 0, 'close', code, str(error), native, native)

    def _t2p_files_finish():
        while True:
            with _t2p_files_lock:
                identity = next(iter(_t2p_files), None)
            if identity is None: return
            _t2p_file_close(_t2p_file_capture(identity, True))
    # Fixed native-provider workers. No T2 graph is queued or executed here.
    _t2p_io_next = 1
    _t2p_io_jobs = {}
    _t2p_io_wake = _t2p_io_threading.Condition()
    _t2p_io_queue = _t2p_io_deque()
    _t2p_io_workers = []
    _t2p_io_parallelism = 4
    _t2p_io_stopping = False
    _t2p_io_order = 0

    class _t2p_IoJob:
        def __init__(self):
            self.done = _t2p_io_threading.Event()
            self.result = None
            self.failed = False
            self.opened = False
            self.order = 0

    def _t2p_fs_io_configure(count):
        nonlocal _t2p_io_parallelism
        if count < 1 or count > 1024 or _t2p_io_workers or _t2p_io_jobs: return False
        _t2p_io_parallelism = count
        return True

    def _t2p_fs_io_worker():
        nonlocal _t2p_io_order
        while True:
            with _t2p_io_wake:
                while not _t2p_io_queue and not _t2p_io_stopping: _t2p_io_wake.wait()
                if not _t2p_io_queue and _t2p_io_stopping: return
                job, work = _t2p_io_queue.popleft()
            try: job.result = work()
            except BaseException: job.failed = True
            finally:
                with _t2p_io_wake:
                    _t2p_io_order += 1
                    job.order = _t2p_io_order
                    job.done.set()
                    _t2p_io_wake.notify_all()
                _t2p_host_wake_signal()

    def _t2p_fs_io_pool():
        nonlocal _t2p_io_stopping
        if _t2p_io_workers: return True
        _t2p_io_stopping = False
        created = []
        try:
            for index in range(_t2p_io_parallelism):
                worker = _t2p_io_threading.Thread(target=_t2p_fs_io_worker, daemon=True)
                worker.start()
                created.append(worker)
        except (RuntimeError, MemoryError):
            with _t2p_io_wake:
                _t2p_io_stopping = True
                _t2p_io_wake.notify_all()
            for worker in created: worker.join()
            _t2p_io_stopping = False
            return False
        _t2p_io_workers.extend(created)
        return True

    def _t2p_fs_io_submit(work, opened=False):
        nonlocal _t2p_io_next
        if _t2p_io_next >= 1 << 63 or not _t2p_fs_io_pool(): return 0
        identity = _t2p_io_next
        _t2p_io_next += 1
        job = _t2p_IoJob()
        job.opened = opened
        _t2p_io_jobs[identity] = job
        with _t2p_io_wake:
            _t2p_io_queue.append((job,work))
            _t2p_io_wake.notify_all()
        return identity

    def _t2p_fs_io_start(path, data, mode, how, directory):
        return _t2p_fs_io_submit(lambda: _t2p_fs_host(path,data,mode,how,directory))

    def _t2p_file_start(kind, path, data, mode, how, identity):
        if kind == 'file_open': return _t2p_fs_io_submit(lambda: _t2p_file_open(path,mode,how), True)
        closing = kind == 'file_close'
        file = _t2p_file_capture(identity, closing)
        if file is None: return 0
        if kind == 'file_sync':
            job = _t2p_fs_io_submit(lambda: _t2p_file_sync(file))
            if not job: _t2p_file_rollback(file,False)
            return job
        if kind == 'file_inspect':
            job = _t2p_fs_io_submit(lambda: _t2p_file_inspect(file), 3)
            if not job: _t2p_file_rollback(file,False)
            return job
        job = _t2p_fs_io_submit(lambda: _t2p_file_read(file,mode), 2) if kind == 'file_read_some' else _t2p_fs_io_submit((lambda: _t2p_file_close(file)) if closing else (lambda: _t2p_file_write(file,data)))
        if not job: _t2p_file_rollback(file,closing)
        return job

    def _t2p_fs_io_take(identity, wait, opened=False):
        job = _t2p_io_jobs.get(identity)
        if job is None or job.opened != opened: return None
        if not wait and not job.done.is_set():
            return (False, (('', '', 0, '', '', '', '', ''),b'' if opened == 2 else False if opened == 3 else 0) if opened else ('', '', 0, '', '', '', '', ''))
        job.done.wait()
        del _t2p_io_jobs[identity]
        if job.failed: return None
        return (True, job.result)

    def _t2p_fs_io_next_ready(identities, wait):
        if not identities: return None
        jobs = [(_t2p_io_jobs.get(identity),identity) for identity in identities]
        if any(job is None for job,identity in jobs): return None
        with _t2p_io_wake:
            while True:
                # Preserve completion order and the identity tie-break without a ready list.
                first_order = None
                first = 0
                for job, identity in jobs:
                    if not job.done.is_set(): continue
                    if first_order is None or job.order < first_order or (job.order == first_order and identity < first):
                        first_order = job.order
                        first = identity
                if first_order is not None: return first
                if not wait: return 0
                _t2p_io_wake.wait()

    def _t2p_fs_io_wait(identities): return _t2p_fs_io_next_ready(identities,True) is not None

    def _t2p_fs_io_finish():
        nonlocal _t2p_io_stopping
        for identity in list(_t2p_io_jobs): _t2p_fs_io_take(identity, True, _t2p_io_jobs[identity].opened)
        with _t2p_io_wake:
            _t2p_io_stopping = True
            _t2p_io_wake.notify_all()
        for worker in _t2p_io_workers: worker.join()
        _t2p_io_workers.clear()
        _t2p_io_stopping = False
        _t2p_files_finish()
    # Owned native children. Workers retain only native bytes and process state.
    _t2p_children = {}
    _t2p_child_next = 1
    class _t2p_Child:
        def __init__(self,process):
            import threading as _t2p_child_threading
            self.process=process; self.events=_t2p_child_deque(); self.condition=_t2p_child_threading.Condition()
            self.cancel=False; self.bytes=0; self.finished=0; self.threads=[]
        def publish(self,event):
            with self.condition:
                while not self.cancel and (self.bytes+len(event[1])>1048576 or len(self.events)>=1024): self.condition.wait()
                if self.cancel:return
                self.events.append(event);self.bytes+=len(event[1]);self.condition.notify_all()
            _t2p_host_wake_signal()
        def done(self):
            with self.condition:self.finished+=1;last=self.finished==3
            if last:self.publish((6,b'',0,0))
        def read(self,stream,kind,wait_readable):
            try:
                while not self.cancel:
                    if not wait_readable([stream],[],[],0.1)[0]:continue
                    data=_t2p_child_os.read(stream.fileno(),65536)
                    if not data:break
                    self.publish((kind,data,0,0))
            except OSError as error:
                self.publish((7,str(error).encode('utf8',errors='replace'),0,0))
            finally:
                stream.close();self.publish((kind+2,b'',0,0));self.done()
        def wait(self):
            code=self.process.wait();self.publish((5,b'',1 if code>=0 else 2,abs(code)));self.done()
    def _t2p_child_start(program,arguments,environment,cwd):
        nonlocal _t2p_child_next
        env={}
        if not program.startswith('/') or not cwd.startswith('/') or any('\0' in s for s in [program,cwd,*arguments,*environment]):return ('EINVAL','invalid child input',0,0)
        for item in environment:
            name,sep,value=item.partition('=')
            if not sep or not name or name in env:return ('EINVAL','invalid child environment',0,0)
            env[name]=value
        if len(_t2p_children)>=64 or _t2p_child_next>2147483647:return ('EAGAIN','child owner limit',0,0)
        # Resolve worker dependencies before spawning, never during context creation.
        from select import select as wait_readable
        import subprocess as _t2p_child_subprocess
        import threading as _t2p_child_threading
        try:process=_t2p_child_subprocess.Popen([program,*arguments],env=env,cwd=cwd,stdin=_t2p_child_subprocess.DEVNULL,stdout=_t2p_child_subprocess.PIPE,stderr=_t2p_child_subprocess.PIPE,bufsize=0,close_fds=True)
        except OSError as error:return (_t2p_child_errno.errorcode.get(error.errno,'EIO'),str(error),0,0)
        owner=_t2p_Child(process);key=_t2p_child_next;_t2p_child_next+=1;_t2p_children[key]=owner
        try:
            for target,args in [(owner.read,(process.stdout,1,wait_readable)),(owner.read,(process.stderr,2,wait_readable)),(owner.wait,())]:
                thread=_t2p_child_threading.Thread(target=target,args=args,daemon=True);thread.start();owner.threads.append(thread)
        except RuntimeError:
            _t2p_child_release(key);return ('EAGAIN','child worker unavailable',0,0)
        return ('','',key,process.pid)
    def _t2p_child_poll(key):
        owner=_t2p_children.get(key)
        if owner is None:return None
        with owner.condition:
            if not owner.events:return (0,b'',0,0)
            event=owner.events.popleft();owner.bytes-=len(event[1]);owner.condition.notify_all();return event
    def _t2p_child_signal(key,kill):
        owner=_t2p_children.get(key)
        if owner is None:return None
        try:
            if owner.process.poll() is not None:return False
            if kill:owner.process.kill()
            else:owner.process.terminate()
            return True
        except ProcessLookupError:return False
    def _t2p_child_release(key):
        owner=_t2p_children.pop(key,None)
        if owner is None:return False
        with owner.condition:owner.cancel=True;owner.condition.notify_all()
        try:owner.process.kill()
        except ProcessLookupError:pass
        owner.process.wait()
        for thread in owner.threads:thread.join()
        for stream in [owner.process.stdout,owner.process.stderr]:stream.close()
        return True
    def _t2p_child_finish():
        for key in list(_t2p_children):_t2p_child_release(key)
    result.clock = _t2p_host_clock_read
    result.utc_offset = _t2p_host_local_utc_offset
    result.wake_epoch = _t2p_host_wake_epoch
    result.wake_signal = _t2p_host_wake_signal
    result.wake_wait = _t2p_host_wake_wait
    result.wake_until = _t2p_host_wake_wait_until
    result.filesystem = _t2p_fs_host
    result.identity = _t2p_fs_identity
    result.readlink = _t2p_fs_readlink
    result.file_open = _t2p_file_open
    result.file_capture = _t2p_file_capture
    result.file_write = _t2p_file_write
    result.file_read = _t2p_file_read
    result.file_inspect = _t2p_file_inspect
    result.file_sync = _t2p_file_sync
    result.file_close = _t2p_file_close
    result.finish = _t2p_files_finish
    result.fs_start = _t2p_fs_io_start
    result.file_start = _t2p_file_start
    result.fs_take = _t2p_fs_io_take
    result.fs_next = _t2p_fs_io_next_ready
    result.fs_configure = _t2p_fs_io_configure
    result.finish = _t2p_fs_io_finish
    result.child_start = _t2p_child_start
    result.child_poll = _t2p_child_poll
    result.child_signal = _t2p_child_signal
    result.child_release = _t2p_child_release
    result.child_finish = _t2p_child_finish
    def shutdown():
        _t2p_child_finish()
        _t2p_fs_io_finish()
    result.shutdown = shutdown
    return result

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
    def __init__(self, entry_mode=False):
        if not isinstance(entry_mode, bool):
            raise TypeError('entry_mode must be bool')
        self._heap = _Heap()
        self._lock = self._heap.lock if self._heap is not None else threading.RLock()
        self._native = _new_native_services()
        self._entry_mode = entry_mode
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
                self._native.shutdown()
                self._closed = True


_default_context = _Context()

_DIRECT_ABI = "9c020065206988435fde9cd293f726a489f4458dfce3650305fbd5fb3930c473"
