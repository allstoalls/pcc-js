# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de(state, local_t2p_l15530_b9b084dce0_0, local_t2p_l15531_478984efca_1) -> str:
    "Generated function: fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de"
    with state._heap.frame(state, (local_t2p_l15530_b9b084dce0_0, local_t2p_l15531_478984efca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l15532_e35c490109_2 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l15533_24dfd0a6b7_3 = 0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l15533_24dfd0a6b7_3
                        value_6 = value_5 < 16
                        value_7 = value_6
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_7:
                        break
                    try:
                        try:
                            value_8 = local_t2p_l15530_b9b084dce0_0.get()
                            value_9 = local_t2p_l15531_478984efca_1.get()
                            value_10 = local_t2p_l15533_24dfd0a6b7_3
                            value_11 = value_9 + value_10
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            if value_12 < 0 or value_12 >= len(value_8.cells):
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            value_13 = value_8.cells[value_12].get()
                            value_14 = value_13
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            local_t2p_l15534_0d3c7474b2_15 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l15533_24dfd0a6b7_3
                            value_18 = value_17 == 6
                            if value_18:
                                try:
                                    value_19 = local_t2p_l15534_0d3c7474b2_15
                                    value_20 = value_19 & 15
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    value_22 = value_21 | 64
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    local_t2p_l15534_0d3c7474b2_15 = value_23
                                finally:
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
                            value_24 = local_t2p_l15533_24dfd0a6b7_3
                            value_25 = value_24 == 8
                            if value_25:
                                try:
                                    value_26 = local_t2p_l15534_0d3c7474b2_15
                                    value_27 = value_26 & 63
                                    value_28 = int(value_27) & ((1 << 64) - 1)
                                    value_29 = value_28 | 128
                                    value_30 = int(value_29) & ((1 << 64) - 1)
                                    local_t2p_l15534_0d3c7474b2_15 = value_30
                                finally:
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
                        try:
                            value_31 = local_t2p_l15532_e35c490109_2
                            value_32 = local_t2p_l15534_0d3c7474b2_15
                            if 16 == 0:
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            value_33 = abs(value_32) // abs(16)
                            if (value_32 < 0) != (16 < 0):
                                value_33 = -value_33
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            if value_34 < 0 or value_34 >= len("0123456789abcdef"):
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            value_35 = "0123456789abcdef"[value_34]
                            value_36 = value_31 + value_35
                            value_37 = local_t2p_l15534_0d3c7474b2_15
                            if 16 == 0:
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            value_38 = abs(value_37) // abs(16)
                            if (value_37 < 0) != (16 < 0):
                                value_38 = -value_38
                            value_39 = value_37 - value_38 * 16
                            value_40 = int(value_39) & ((1 << 64) - 1)
                            if value_40 < 0 or value_40 >= len("0123456789abcdef"):
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            value_41 = "0123456789abcdef"[value_40]
                            value_42 = value_36 + value_41
                            local_t2p_l15532_e35c490109_2 = value_42
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l15533_24dfd0a6b7_3
                            value_44 = value_43 == 3
                            if value_44:
                                try:
                                    value_45 = local_t2p_l15532_e35c490109_2
                                    value_46 = value_45 + "-"
                                    local_t2p_l15532_e35c490109_2 = value_46
                                finally:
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
                            value_47 = local_t2p_l15533_24dfd0a6b7_3
                            value_48 = value_47 == 5
                            if value_48:
                                try:
                                    value_49 = local_t2p_l15532_e35c490109_2
                                    value_50 = value_49 + "-"
                                    local_t2p_l15532_e35c490109_2 = value_50
                                finally:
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
                            value_51 = local_t2p_l15533_24dfd0a6b7_3
                            value_52 = value_51 == 7
                            if value_52:
                                try:
                                    value_53 = local_t2p_l15532_e35c490109_2
                                    value_54 = value_53 + "-"
                                    local_t2p_l15532_e35c490109_2 = value_54
                                finally:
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
                            value_55 = local_t2p_l15533_24dfd0a6b7_3
                            value_56 = value_55 == 9
                            if value_56:
                                try:
                                    value_57 = local_t2p_l15532_e35c490109_2
                                    value_58 = value_57 + "-"
                                    local_t2p_l15532_e35c490109_2 = value_58
                                finally:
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
                        try:
                            value_59 = local_t2p_l15533_24dfd0a6b7_3
                            value_60 = value_59 + 1
                            value_61 = int(value_60) & ((1 << 64) - 1)
                            local_t2p_l15533_24dfd0a6b7_3 = value_61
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
                        pass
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
            try:
                value_62 = local_t2p_l15532_e35c490109_2
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_portable_uuid_v4___t2_uuid_v4____a9f50362cb(state, local_t2p_l15535_922e295f39_0) -> str:
    "Generated function: fn_t2p_rt_portable_uuid_v4___t2_uuid_v4____a9f50362cb"
    with state._heap.frame(state, (local_t2p_l15535_922e295f39_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l15535_922e295f39_0.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        if 16 < 0 or 16 > 16:
                            raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                        try:
                            value_3 = _roots.keep(os.urandom(16) if 16 else b'')
                        except (OSError, MemoryError, OverflowError):
                            raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                        if len(value_3) != 16:
                            raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                        value_4 = _roots.keep(_Vector([_Cell(item) for item in value_3], len(value_3)))
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(0)
                        _stmt_stack[-1].append(value_6)
                        value_7 = fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de(state, value_5, value_6)
                        return value_7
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
                value_8 = state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.get()
                value_9 = value_8 == 0
                if value_9:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            if 2048 < 0 or 2048 > 2048:
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            try:
                                value_10 = _roots.keep(os.urandom(2048) if 2048 else b'')
                            except (OSError, MemoryError, OverflowError):
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            if len(value_10) != 2048:
                                raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                            value_11 = _roots.keep(_Vector([_Cell(item) for item in value_10], len(value_10)))
                            local_t2p_l15536_6fc5aa0cf4_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l15536_6fc5aa0cf4_11)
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
                            value_13 = local_t2p_l15536_6fc5aa0cf4_11
                            state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6.value = value_13
                        finally:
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
            try:
                value_14 = state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.get()
                value_15 = value_14 + 1
                value_16 = int(value_15) & ((1 << 64) - 1)
                if 128 == 0:
                    raise PortableFault(1, "t2p: secure UUID entropy is unavailable")
                value_17 = abs(value_16) // abs(128)
                if (value_16 < 0) != (128 < 0):
                    value_17 = -value_17
                value_18 = value_16 - value_17 * 128
                value_19 = int(value_18) & ((1 << 64) - 1)
                state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = state.global_t2p_rt_portable_uuid_v4___uuid_pool____49f68b91e6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = state.global_t2p_rt_portable_uuid_v4___uuid_batch____2820915b68.get()
                value_23 = value_22 * 16
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_rt_portable_uuid_v4___t2_uuid_v4_for_c6382c26de(state, value_21, value_25)
                return value_26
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

def fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4(state):
    "Generated function: fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(bytes.fromhex(""))
                value_2 = _roots.keep(_Vector([_Cell(item) for item in value_1], len(value_1)))
                _roots.operands[0].append(value_2)
                return value_2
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

def fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca(state) -> int:
    "Generated function: fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_portable_uuid_v4_t2p_u7432705f727_5b11bcd113(state):
    "Generated function: fn_t2p_rt_portable_uuid_v4_t2p_u7432705f727_5b11bcd113"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_portable_uuid_v4___uuid_pool___in_c26b8c47b4(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_t2p_rt_portable_uuid_v4_t2p_u7432705f727_fba21b0bb3(state) -> int:
    "Generated function: fn_t2p_rt_portable_uuid_v4_t2p_u7432705f727_fba21b0bb3"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_portable_uuid_v4___uuid_batch___i_9c06317cca(state)
                return value_1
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
