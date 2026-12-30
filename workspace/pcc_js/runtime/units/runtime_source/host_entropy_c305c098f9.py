# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                value_4 = value_2 != value_3
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l0_f2d30b3280_0.get()
                    value_7 = value_6 < 0.0
                    value_5 = value_7
                value_8 = value_5
                if not value_5:
                    value_9 = local_t2p_l0_f2d30b3280_0.get()
                    value_10 = value_9 > 4096.0
                    value_8 = value_10
                value_11 = value_8
                if not value_8:
                    value_12 = local_t2p_l0_f2d30b3280_0.get()
                    if 1.0 == 0.0:
                        value_13 = float('nan')
                    else:
                        try:
                            value_13 = math.fmod(value_12, 1.0)
                        except ValueError:
                            value_13 = float('nan')
                    value_14 = value_13 != 0.0
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        raise PortableFault(1, "t2p: entropy length must be an integer in 0..4096")
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l0_f2d30b3280_0.get()
                        value_16 = value_15
                        if math.isnan(value_16):
                            value_16 = 0
                        elif math.isinf(value_16):
                            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                        else:
                            value_16 = int(value_16)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        if value_17 < 0 or value_17 > 4096:
                            raise PortableFault(1, "t2p: native entropy input is unavailable")
                        try:
                            value_18 = _roots.keep(os.urandom(value_17) if value_17 else b'')
                        except (OSError, MemoryError, OverflowError):
                            raise PortableFault(1, "t2p: native entropy input is unavailable")
                        if len(value_18) != value_17:
                            raise PortableFault(1, "t2p: native entropy input is unavailable")
                        value_19 = _roots.keep(_Vector([_Cell(item) for item in value_18], len(value_18)))
                        local_t2p_l1_135d58562b_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1_135d58562b_19
                        value_22 = len(value_21.cells)
                        value_23 = int(value_22) & ((1 << 64) - 1)
                        if 0 < 0 or value_23 < 0 or value_23 > sys.maxsize // struct.calcsize('P'):
                            raise PortableFault(1, "t2p: native entropy input is unavailable")
                        try:
                            value_24 = _roots.keep([_Cell(_storage._zero_cf47aa713f0633(), True) for _ in range(0)])
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, "t2p: native entropy input is unavailable")
                        value_25 = _roots.keep(_Vector(value_24, value_23))
                        local_t2p_l2_2f5406a576_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l3_4724bf89c3_26 = 0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_28 = local_t2p_l3_4724bf89c3_26
                                value_29 = local_t2p_l1_135d58562b_19
                                value_30 = len(value_29.cells)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                value_32 = value_28 < value_31
                                value_33 = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_33:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l2_2f5406a576_25.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l1_135d58562b_19
                                    value_36 = local_t2p_l3_4724bf89c3_26
                                    if value_36 < 0 or value_36 >= len(value_35.cells):
                                        raise PortableFault(1, "t2p: native entropy input is unavailable")
                                    value_37 = value_35.cells[value_36].get()
                                    value_38 = float(value_37)
                                    value_39 = value_34.capacity
                                    try:
                                        value_34.cells.append(_Cell(value_38))
                                        value_40 = len(value_34.cells)
                                        value_34.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                        if value_34.capacity != value_39:
                                            value_34.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, "t2p: native entropy input is unavailable")
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                try:
                                    value_41 = local_t2p_l3_4724bf89c3_26
                                    value_42 = value_41 + 1
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    local_t2p_l3_4724bf89c3_26 = value_43
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l2_2f5406a576_25)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34(state) -> float:
    "Generated function: fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell(7.0)
                _stmt_stack[-1].append(value_1)
                value_2 = fn_t2p_rt_host_entropy_ts_hostEntropyBytes__e25d50a2a6(state, value_1)
                _stmt_stack[-1].append(value_2)
                local_t2p_l4_683efe3e44_2 = value_2
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l5_b0cb50bf84_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6_67104717c4_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l6_67104717c4_4
                            value_7 = value_6 < 6.0
                            value_8 = value_7
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_8:
                            break
                        try:
                            try:
                                value_9 = local_t2p_l5_b0cb50bf84_3
                                value_10 = value_9 * 256.0
                                value_11 = local_t2p_l4_683efe3e44_2
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                value_13 = local_t2p_l6_67104717c4_4
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                value_17 = value_10 + value_16
                                local_t2p_l5_b0cb50bf84_3 = value_17
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_18 = local_t2p_l6_67104717c4_4
                                value_19 = value_18 + 1.0
                                local_t2p_l6_67104717c4_4 = value_19
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l5_b0cb50bf84_3
                value_21 = value_20 * 32.0
                value_22 = local_t2p_l4_683efe3e44_2
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = 6.0
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_26 = value_23.cells[value_25].get()
                if 32.0 == 0.0:
                    value_27 = float('nan')
                else:
                    try:
                        value_27 = math.fmod(value_26, 32.0)
                    except ValueError:
                        value_27 = float('nan')
                value_28 = value_21 + value_27
                if 9007199254740992.0 == 0.0:
                    value_29 = float('nan') if value_28 == 0.0 or math.isnan(value_28) else math.copysign(float('inf'), value_28 * math.copysign(1.0, 9007199254740992.0))
                else:
                    value_29 = value_28 / 9007199254740992.0
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_host_entropy_ts_t2p_inert_static__3b579631e2(state) -> None:
    "Generated function: fn_t2p_rt_host_entropy_ts_t2p_inert_static__3b579631e2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
