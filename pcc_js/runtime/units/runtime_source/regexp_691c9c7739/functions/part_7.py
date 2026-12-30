# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, local_t2p_l14189_c0a4e641ba_0, local_t2p_l14190_62a22cedac_1):
    "Generated function: fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f"
    with state._heap.frame(state, (local_t2p_l14189_c0a4e641ba_0, local_t2p_l14190_62a22cedac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14189_c0a4e641ba_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = 3.0 + 14.0
                                value_7 = _Cell(value_6)
                                value_8 = _Cell(1.0)
                                value_9 = _Cell(0.0)
                                value_10 = local_t2p_l14190_62a22cedac_1.get()
                                value_11 = _Cell(value_10)
                                value_12 = local_t2p_l14190_62a22cedac_1.get()
                                value_13 = _Cell(value_12)
                                value_14 = _Vector([value_7, value_8, value_9, value_11, value_13], 5)
                                local_t2p_l14191_c81a748437_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l14191_c81a748437_14)
                            value_17 = value_16
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l14189_c0a4e641ba_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = not (value_20)
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l14190_62a22cedac_1.get()
                    value_24 = value_23 > 65535.0
                    value_22 = value_24
                if value_22:
                    try:
                        value_25 = local_t2p_l14190_62a22cedac_1.get()
                        value_26 = value_25 - 65536.0
                        local_t2p_l14192_39c02823f5_26 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Cell(1.0)
                                value_29 = local_t2p_l14192_39c02823f5_26
                                value_30 = local_t2p_l14192_39c02823f5_26
                                if 1024.0 == 0.0:
                                    value_31 = float('nan')
                                else:
                                    try:
                                        value_31 = math.fmod(value_30, 1024.0)
                                    except ValueError:
                                        value_31 = float('nan')
                                value_32 = value_29 - value_31
                                if 1024.0 == 0.0:
                                    value_33 = float('nan') if value_32 == 0.0 or math.isnan(value_32) else math.copysign(float('inf'), value_32 * math.copysign(1.0, 1024.0))
                                else:
                                    value_33 = value_32 / 1024.0
                                value_34 = 55296.0 + value_33
                                value_35 = _Cell(value_34)
                                value_36 = _Cell(1.0)
                                value_37 = local_t2p_l14192_39c02823f5_26
                                if 1024.0 == 0.0:
                                    value_38 = float('nan')
                                else:
                                    try:
                                        value_38 = math.fmod(value_37, 1024.0)
                                    except ValueError:
                                        value_38 = float('nan')
                                value_39 = 56320.0 + value_38
                                value_40 = _Cell(value_39)
                                value_41 = _Vector([value_28, value_35, value_36, value_40], 4)
                                local_t2p_l14193_47bfea09b1_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l14193_47bfea09b1_41)
                            value_44 = value_43
                        _roots.operands[0].append(value_44)
                        return value_44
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
                    try:
                        value_45 = _Cell(1.0)
                        value_46 = local_t2p_l14190_62a22cedac_1.get()
                        value_47 = _Cell(value_46)
                        value_48 = _Vector([value_45, value_47], 2)
                        local_t2p_l14194_1de6b6b4c5_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l14194_1de6b6b4c5_48)
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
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

_linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c = False
def fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c(state, local_t2p_l14207_fb5fed17e1_0):
    "Generated function: fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c"
    global _linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_classEscape_20413____da9f11228c = True
    with state._heap.frame(state, (local_t2p_l14207_fb5fed17e1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14207_fb5fed17e1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3)
                local_t2p_l14208_931b8812ba_4 = value_4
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
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l14209_867a066faa_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l14209_867a066faa_6)
                    value_9 = value_8
                local_t2p_l14210_456befd04a_9 = _roots.bind(_Cell(value_9))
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
                value_11 = local_t2p_l14208_931b8812ba_4
                value_12 = value_11 == 100.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l14208_931b8812ba_4
                    value_15 = value_14 == 68.0
                    value_13 = value_15
                if value_13:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Cell(48.0)
                                value_17 = _Cell(57.0)
                                value_18 = _Vector([value_16, value_17], 2)
                                local_t2p_l14211_2a4bb48970_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l14211_2a4bb48970_18)
                            value_21 = value_20
                        local_t2p_l14210_456befd04a_9.value = value_21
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
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l14208_931b8812ba_4
                        value_23 = value_22 == 119.0
                        value_24 = value_23
                        if not value_23:
                            value_25 = local_t2p_l14208_931b8812ba_4
                            value_26 = value_25 == 87.0
                            value_24 = value_26
                        if value_24:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = [_Cell(item) for item in (48.0, 57.0, 65.0, 90.0, 95.0, 95.0, 97.0, 122.0,)]
                                        value_28 = _Vector(value_27, 8)
                                        local_t2p_l14212_2c3171230e_28 = _roots.bind(_Cell(value_28))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_30 = _roots.keep(local_t2p_l14212_2c3171230e_28)
                                    value_31 = value_30
                                local_t2p_l14210_456befd04a_9.value = value_31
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
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l14208_931b8812ba_4
                                value_33 = value_32 == 115.0
                                value_34 = value_33
                                if not value_33:
                                    value_35 = local_t2p_l14208_931b8812ba_4
                                    value_36 = value_35 == 83.0
                                    value_34 = value_36
                                if value_34:
                                    with _roots.heap.statement_context:
                                        def value_37():
                                            nonlocal local_t2p_l14208_931b8812ba_4
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_38 = [_Cell(item) for item in (9.0, 13.0, 32.0, 32.0, 160.0, 160.0, 5760.0, 5760.0, 8192.0, 8202.0, 8232.0, 8233.0, 8239.0, 8239.0, 8287.0, 8287.0, 12288.0, 12288.0, 65279.0, 65279.0,)]
                                                    value_39 = _Vector(value_38, 20)
                                                    local_t2p_l14213_c6ac140cfd_39 = _roots.bind(_Cell(value_39))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_41 = _roots.keep(local_t2p_l14213_c6ac140cfd_39)
                                                value_42 = value_41
                                            return value_42
                                        value_43 = _roots.keep(value_37())
                                        local_t2p_l14210_456befd04a_9.value = value_43
                                else:
                                    with _roots.heap.statement_context:
                                        def value_44():
                                            nonlocal local_t2p_l14208_931b8812ba_4
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = _Vector([], 0)
                                                    local_t2p_l14214_389bb66a79_45 = _roots.bind(_Cell(value_45))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_47 = _roots.keep(local_t2p_l14214_389bb66a79_45)
                                                value_48 = value_47
                                            return value_48
                                        value_49 = _roots.keep(value_44())
                                        _roots.operands[0].append(value_49)
                                        return value_49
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
                value_50 = local_t2p_l14208_931b8812ba_4
                value_51 = value_50 == 119.0
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l14208_931b8812ba_4
                    value_54 = value_53 == 87.0
                    value_52 = value_54
                value_55 = value_52
                if value_52:
                    value_56 = local_t2p_l14207_fb5fed17e1_0.get()
                    _stmt_stack[-1].append(value_56)
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                    value_55 = value_58
                value_59 = value_55
                if value_55:
                    value_60 = local_t2p_l14207_fb5fed17e1_0.get()
                    _stmt_stack[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
                    value_59 = value_62
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l14210_456befd04a_9.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = value_64.capacity
                        try:
                            value_64.cells.append(_Cell(383.0))
                            value_66 = len(value_64.cells)
                            value_64.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_64.capacity != value_65:
                                value_64.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                        value_67 = local_t2p_l14210_456befd04a_9.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = value_68.capacity
                        try:
                            value_68.cells.append(_Cell(383.0))
                            value_70 = len(value_68.cells)
                            value_68.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                            if value_68.capacity != value_69:
                                value_68.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                        value_71 = local_t2p_l14210_456befd04a_9.get()
                        _stmt_stack[-1].append(value_71)
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = value_72.capacity
                        try:
                            value_72.cells.append(_Cell(8490.0))
                            value_74 = len(value_72.cells)
                            value_72.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                            if value_72.capacity != value_73:
                                value_72.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                        value_75 = local_t2p_l14210_456befd04a_9.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = value_76.capacity
                        try:
                            value_76.cells.append(_Cell(8490.0))
                            value_78 = len(value_76.cells)
                            value_76.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                            if value_76.capacity != value_77:
                                value_76.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
            try:
                value_79 = None
                try:
                    value_81 = local_t2p_l14207_fb5fed17e1_0.get()
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81.get()
                    value_80 = value_82
                except PortableFault as value_83:
                    value_79 = value_83
                    value_80 = None
                value_84 = local_t2p_l14207_fb5fed17e1_0.get()
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                value_86 = (value_85._fields[1].get() if value_85._addressed & (1 << 1) else value_85._fields[1])
                value_87 = value_86 + 1.0
                if value_79 is not None:
                    raise value_79
                value_80._cell(1).value = value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l14208_931b8812ba_4
                value_89 = value_88 == 68.0
                value_90 = value_89
                if not value_89:
                    value_91 = local_t2p_l14208_931b8812ba_4
                    value_92 = value_91 == 87.0
                    value_90 = value_92
                value_93 = value_90
                if not value_90:
                    value_94 = local_t2p_l14208_931b8812ba_4
                    value_95 = value_94 == 83.0
                    value_93 = value_95
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l14210_456befd04a_9.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l14207_fb5fed17e1_0.get()
                        _stmt_stack[-1].append(value_98)
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = (value_99._fields[2].get() if value_99._addressed & (1 << 2) else value_99._fields[2])
                        if value_100:
                            value_101 = 1114111.0
                        else:
                            value_101 = 65535.0
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e(state, value_97, value_102)
                        _stmt_stack[-1].append(value_103)
                        _roots.operands[0].append(value_103)
                        return value_103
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
            try:
                value_104 = local_t2p_l14210_456befd04a_9.get()
                _roots.operands[0].append(value_104)
                return value_104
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

def fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81(state, local_t2p_l14361_e4ae609645_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isLineTerminator_35239__83e0fc2c81"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14361_e4ae609645_0.get()
            value_3 = value_2 == 10.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14361_e4ae609645_0.get()
                value_6 = value_5 == 13.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14361_e4ae609645_0.get()
                value_9 = value_8 == 8232.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l14361_e4ae609645_0.get()
                value_12 = value_11 == 8233.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14361_e4ae609645_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1 = False
def fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1(state, local_t2p_l14438_b9df7f658a_0, local_t2p_l14439_2b7c5ed730_1, local_t2p_l14440_c8b350ef56_2):
    "Generated function: fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1"
    global _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1, unit_4fb770ef35bb, unit_ba81cffc06f1
    if not _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_44416____ef4515ebe1 = True
    with state._heap.frame(state, (local_t2p_l14438_b9df7f658a_0, local_t2p_l14439_2b7c5ed730_1, local_t2p_l14440_c8b350ef56_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l14441_cb751f4861_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l14441_cb751f4861_4)
                            value_7 = value_6
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l14442_4e193ff6e2_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l14442_4e193ff6e2_8)
                            value_11 = value_10
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l14443_1bea7bddd7_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l14443_1bea7bddd7_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l14444_fed0290c3f_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l14444_fed0290c3f_16)
                            value_19 = value_18
                        value_20 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_37691____4d5a9f96d7(value_7, value_11, value_15, value_19))
                        local_t2p_l14445_1ffdd62aec_20 = _roots.bind(_Cell(value_20))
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
                    value_22 = _roots.keep(local_t2p_l14445_1ffdd62aec_20)
                    value_23 = value_22
                local_t2p_l14446_42fe4eb1c0_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14446_42fe4eb1c0_23)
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
                try:
                    local_t2p_l14447_f195007c5f_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l14447_f195007c5f_24
                            value_27 = local_t2p_l14438_b9df7f658a_0.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                            value_30 = value_26 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l14446_42fe4eb1c0_23
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = -(1.0)
                                value_37 = value_35.capacity
                                try:
                                    value_35.cells.append(_Cell(value_36))
                                    value_38 = len(value_35.cells)
                                    value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                    if value_35.capacity != value_37:
                                        value_35.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                                value_39 = local_t2p_l14447_f195007c5f_24
                                value_40 = value_39 + 1.0
                                local_t2p_l14447_f195007c5f_24 = value_40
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
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14448_5de72f2317_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l14448_5de72f2317_40
                            value_43 = local_t2p_l14438_b9df7f658a_0.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
                            value_46 = value_42 < value_45
                            value_47 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_47:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l14446_42fe4eb1c0_23
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = -(1.0)
                                value_53 = value_51.capacity
                                try:
                                    value_51.cells.append(_Cell(value_52))
                                    value_54 = len(value_51.cells)
                                    value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                                    if value_51.capacity != value_53:
                                        value_51.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                                value_55 = local_t2p_l14448_5de72f2317_40
                                value_56 = value_55 + 1.0
                                local_t2p_l14448_5de72f2317_40 = value_56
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
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l14438_b9df7f658a_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l14439_2b7c5ed730_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(0.0)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l14440_c8b350ef56_2.get()
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l14446_42fe4eb1c0_23
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = -(1.0)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(1.0)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_execute_38248____b969c1a1a9(state, value_58, value_60, value_61, value_63, value_65, value_67, value_68)
                value_70 = value_69 < 0.0
                if value_70:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = _Vector([], 0)
                                local_t2p_l14449_1e567dc20d_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l14449_1e567dc20d_71)
                            value_74 = value_73
                        _roots.operands[0].append(value_74)
                        return value_74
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
            try:
                value_75 = local_t2p_l14446_42fe4eb1c0_23
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                _roots.operands[0].append(value_77)
                return value_77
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

_linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa = False
def fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, local_t2p_l14453_0730093336_0, local_t2p_l14454_7dc66c7717_1):
    "Generated function: fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa"
    global _linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa, unit_881de94e997a, unit_c5fed1039dd5, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa = True
    with state._heap.frame(state, (local_t2p_l14453_0730093336_0, local_t2p_l14454_7dc66c7717_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14453_0730093336_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l14453_0730093336_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                            value_10 = _storage._copy_bd2038ed2e069f(value_9, False)
                            local_t2p_l14455_308f3c29cd_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l14455_308f3c29cd_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l14455_308f3c29cd_10
                            value_13 = _storage._read_tag_bd2038ed2e069f(value_12, _roots.operands[-1])
                            value_14 = value_13 == 22
                            if value_14:
                                try:
                                    value_15 = local_t2p_l14455_308f3c29cd_10
                                    if value_15.tag != 22:
                                        raise PortableFault(1, None)
                                    value_16 = value_15._read(2)
                                    _roots.operands[0].append(value_16)
                                    return value_16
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
                value_17 = local_t2p_l14454_7dc66c7717_1.get()
                value_18 = "Method RegExp.prototype." + value_17
                value_19 = local_t2p_l14453_0730093336_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_881de94e997a.fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_21)
                value_23 = value_22 + ""
                value_24 = " called on incompatible receiver " + value_23
                value_25 = value_18 + value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26)
                _stmt_stack[-1].append(value_27)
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
                value_28 = _Cell("")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574 = False
def fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, local_t2p_l14482_9bf480427b_0):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574 = True
    with state._heap.frame(state, (local_t2p_l14482_9bf480427b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14482_9bf480427b_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14483_b79b4dd377_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l14483_b79b4dd377_5)
                    value_8 = value_7
                local_t2p_l14484_40ee9dc37e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l14484_40ee9dc37e_8)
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
                value_10 = local_t2p_l14484_40ee9dc37e_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 - 1.0
                local_t2p_l14485_7df988ccba_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_17 = local_t2p_l14485_7df988ccba_15
                        value_18 = value_17 > 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l14484_40ee9dc37e_8
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = local_t2p_l14485_7df988ccba_15
                            value_23 = value_22
                            if math.isnan(value_23):
                                value_23 = 0
                            elif math.isinf(value_23):
                                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                            else:
                                value_23 = int(value_23)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            if value_24 < 0 or value_24 >= len(value_21.cells):
                                raise PortableFault(1, None)
                            value_25 = value_21.cells[value_24].get()
                            value_26 = value_25 != 47.0
                            value_19 = value_26
                        value_27 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l14485_7df988ccba_15
                            value_29 = value_28 - 1.0
                            local_t2p_l14485_7df988ccba_15 = value_29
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
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l14484_40ee9dc37e_8
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = 1.0
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                value_34 = local_t2p_l14485_7df988ccba_15
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_33 < 0 or value_36 < value_33 or value_36 > len(value_31.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_37 = _roots.keep(bytearray())
                for value_38 in range(value_33, value_36):
                    value_39 = _roots.keep(value_31.cells[value_38].get())
                    if not (0 <= value_39 <= 65535) or int(value_39) != value_39:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_40 = int(value_39)
                    value_37.append(value_40 & 255)
                    value_37.append(value_40 >> 8)
                try:
                    value_41 = value_37.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14484_40ee9dc37e_8
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14485_7df988ccba_15
                value_46 = value_45 + 1.0
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = local_t2p_l14484_40ee9dc37e_8
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = len(value_50.cells)
                value_52 = int(value_51) & ((1 << 64) - 1)
                value_53 = float(value_52)
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_48 < 0 or value_55 < value_48 or value_55 > len(value_44.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_56 = _roots.keep(bytearray())
                for value_57 in range(value_48, value_55):
                    value_58 = _roots.keep(value_44.cells[value_57].get())
                    if not (0 <= value_58 <= 65535) or int(value_58) != value_58:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_59 = int(value_58)
                    value_56.append(value_59 & 255)
                    value_56.append(value_59 >> 8)
                try:
                    value_60 = value_56.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_jsRegExpNew_47314____f9c3556681(state, value_42, value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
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

def fn_t2p_rt_regexp_ts_canonicalFlags_48220____a718e2abb5(state, local_t2p_l14486_a29a7e0a8e_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_canonicalFlags_48220____a718e2abb5"
    with state._heap.frame(state, (local_t2p_l14486_a29a7e0a8e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l14487_541e353b40_1 = "dgimsuvy"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l14486_a29a7e0a8e_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l14488_4cc55c796c_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l14488_4cc55c796c_6)
                    value_9 = value_8
                local_t2p_l14489_6c24010855_9 = _roots.bind(_Cell(value_9))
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
                    try:
                        value_11 = local_t2p_l14487_541e353b40_1
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l14490_7a4ff3d3de_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l14490_7a4ff3d3de_14)
                    value_17 = value_16
                local_t2p_l14491_a138fbc599_17 = _roots.bind(_Cell(value_17))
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
                local_t2p_l14492_fca24ab8cb_18 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14493_f8d9738ab7_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l14493_f8d9738ab7_19
                            value_22 = local_t2p_l14491_a138fbc599_17.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l14494_d102d873a7_28 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l14494_d102d873a7_28
                                            value_31 = local_t2p_l14489_6c24010855_9.get()
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_33 = len(value_32.cells)
                                            value_34 = int(value_33) & ((1 << 64) - 1)
                                            value_35 = float(value_34)
                                            value_36 = value_30 < value_35
                                            value_37 = value_36
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_37:
                                            break
                                        try:
                                            def value_38():
                                                nonlocal local_t2p_l14487_541e353b40_1, local_t2p_l14492_fca24ab8cb_18, local_t2p_l14493_f8d9738ab7_19, local_t2p_l14494_d102d873a7_28
                                                with _roots.heap.statement_context:
                                                    value_39 = local_t2p_l14489_6c24010855_9.get()
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l14494_d102d873a7_28
                                                    value_42 = value_41
                                                    if math.isnan(value_42):
                                                        value_42 = 0
                                                    elif math.isinf(value_42):
                                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                                    else:
                                                        value_42 = int(value_42)
                                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                                    if value_43 < 0 or value_43 >= len(value_40.cells):
                                                        raise PortableFault(1, None)
                                                    value_44 = value_40.cells[value_43].get()
                                                    value_45 = local_t2p_l14491_a138fbc599_17.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    if value_45 is None:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = local_t2p_l14493_f8d9738ab7_19
                                                    value_48 = value_47
                                                    if math.isnan(value_48):
                                                        value_48 = 0
                                                    elif math.isinf(value_48):
                                                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                                    else:
                                                        value_48 = int(value_48)
                                                    value_49 = int(value_48) & ((1 << 64) - 1)
                                                    if value_49 < 0 or value_49 >= len(value_46.cells):
                                                        raise PortableFault(1, None)
                                                    value_50 = value_46.cells[value_49].get()
                                                    value_51 = value_44 == value_50
                                                    if value_51:
                                                        with _roots.heap.statement_context:
                                                            value_52 = local_t2p_l14492_fca24ab8cb_18
                                                            value_53 = local_t2p_l14491_a138fbc599_17.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            if value_53 is None:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53.get()
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = local_t2p_l14493_f8d9738ab7_19
                                                            value_56 = value_55
                                                            if math.isnan(value_56):
                                                                value_56 = 0
                                                            elif math.isinf(value_56):
                                                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                                            else:
                                                                value_56 = int(value_56)
                                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                                            value_58 = local_t2p_l14493_f8d9738ab7_19
                                                            value_59 = value_58 + 1.0
                                                            value_60 = value_59
                                                            if math.isnan(value_60):
                                                                value_60 = 0
                                                            elif math.isinf(value_60):
                                                                value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                                            else:
                                                                value_60 = int(value_60)
                                                            value_61 = int(value_60) & ((1 << 64) - 1)
                                                            if value_57 < 0 or value_61 < value_57 or value_61 > len(value_54.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_62 = _roots.keep(bytearray())
                                                            for value_63 in range(value_57, value_61):
                                                                value_64 = _roots.keep(value_54.cells[value_63].get())
                                                                if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_65 = int(value_64)
                                                                value_62.append(value_65 & 255)
                                                                value_62.append(value_65 >> 8)
                                                            try:
                                                                value_66 = value_62.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_67 = value_52 + value_66
                                                            local_t2p_l14492_fca24ab8cb_18 = value_67
                                                    else:
                                                        pass
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_68():
                                                nonlocal local_t2p_l14487_541e353b40_1, local_t2p_l14492_fca24ab8cb_18, local_t2p_l14493_f8d9738ab7_19, local_t2p_l14494_d102d873a7_28
                                                try:
                                                    value_69 = local_t2p_l14494_d102d873a7_28
                                                    value_70 = value_69 + 1.0
                                                    local_t2p_l14494_d102d873a7_28 = value_70
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_68()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_71 = local_t2p_l14493_f8d9738ab7_19
                                value_72 = value_71 + 1.0
                                local_t2p_l14493_f8d9738ab7_19 = value_72
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_73 = local_t2p_l14492_fca24ab8cb_18
                return value_73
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

_linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148 = False
def fn_t2p_rt_regexp_ts_execString_50040____f669c23148(state, local_t2p_l14510_2736b61960_0, local_t2p_l14511_8a4f3c66f8_1):
    "Generated function: fn_t2p_rt_regexp_ts_execString_50040____f669c23148"
    global _linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148, unit_73e301235121, unit_8464c6923070, unit_9770eb13ba5c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_execString_50040____f669c23148 = True
    with state._heap.frame(state, (local_t2p_l14510_2736b61960_0, local_t2p_l14511_8a4f3c66f8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14511_8a4f3c66f8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l14512_0a420274d9_6 = value_6
                _roots.scopes[-1].append(local_t2p_l14512_0a420274d9_6)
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
                value_8 = local_t2p_l14510_2736b61960_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14512_0a420274d9_6
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8464c6923070.fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l14513_4d3e969b18_13 = value_13
                _roots.scopes[-1].append(local_t2p_l14513_4d3e969b18_13)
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
                value_15 = local_t2p_l14513_4d3e969b18_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 == 0.0
                if value_20:
                    try:
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_21)
                        return value_21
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
                value_22 = local_t2p_l14510_2736b61960_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("exec")
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_rt_regexp_ts_programOf_45454____530517c1aa(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l14512_0a420274d9_6
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l14511_8a4f3c66f8_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14513_4d3e969b18_13
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755(state, value_27, value_29, value_32, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f = False
def fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, local_t2p_l14534_482936d232_0, local_t2p_l14535_8ab019e162_1):
    "Generated function: fn_t2p_rt_regexp_ts_exec_51989____5fd852643f"
    global _linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f5a25cf338b8, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_exec_51989____5fd852643f = True
    with state._heap.frame(state, (local_t2p_l14534_482936d232_0, local_t2p_l14535_8ab019e162_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14534_482936d232_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("exec")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l14536_7cb31b7bdf_7 = value_7
                _roots.scopes[-1].append(local_t2p_l14536_7cb31b7bdf_7)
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
                value_9 = local_t2p_l14536_7cb31b7bdf_7
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_11)
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l14536_7cb31b7bdf_7
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c(state, value_16)
                    value_18 = not (value_17)
                    value_13 = value_18
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l14536_7cb31b7bdf_7
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l14534_482936d232_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l14535_8ab019e162_1.get()
                                    value_26 = value_25
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                    value_28 = _Cell(value_27)
                                    value_29 = _Vector([value_28], 1)
                                    local_t2p_l14537_8abe04c520_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l14537_8abe04c520_29)
                                value_32 = value_31
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_21, value_24, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l14538_47f8db9e97_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l14538_47f8db9e97_34)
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
                            value_36 = local_t2p_l14538_47f8db9e97_34
                            value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                            value_38 = value_37 != 7
                            value_39 = value_38
                            if value_38:
                                value_40 = local_t2p_l14538_47f8db9e97_34
                                value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                                value_42 = value_41 != 1
                                value_39 = value_42
                            if value_39:
                                _stmt_stack.append([])
                                try:
                                    value_43 = _Cell("RegExp exec method returned something other than an Object or null")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    _roots.operands[0].append(value_44)
                                    return value_44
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
                        try:
                            value_45 = local_t2p_l14538_47f8db9e97_34
                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                            _roots.operands[0].append(value_46)
                            return value_46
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
                value_47 = local_t2p_l14534_482936d232_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l14535_8ab019e162_1.get()
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0(state, value_49, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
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

_linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade = False
def fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade(state, local_t2p_l14542_1f45ad730e_0, local_t2p_l14543_bf458d8369_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade"
    global _linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade, unit_51fda80c043a, unit_73e301235121, unit_8464c6923070, unit_881de94e997a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpTest_52663____63e90d1ade = True
    with state._heap.frame(state, (local_t2p_l14542_1f45ad730e_0, local_t2p_l14543_bf458d8369_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14542_1f45ad730e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l14542_1f45ad730e_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_881de94e997a.fn_t2p_rt_regexp_ts_receiverText_44805____1883fc8364(state, value_8)
                        value_10 = value_9 + ""
                        value_11 = "Method RegExp.prototype.test called on incompatible receiver " + value_10
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l14543_bf458d8369_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l14544_c91adaa905_19 = value_19
                _roots.scopes[-1].append(local_t2p_l14544_c91adaa905_19)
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
                value_21 = local_t2p_l14542_1f45ad730e_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("exec")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l14545_b9ec9c97e3_25 = value_25
                _roots.scopes[-1].append(local_t2p_l14545_b9ec9c97e3_25)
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
                value_27 = local_t2p_l14545_b9ec9c97e3_25
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_29)
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l14545_b9ec9c97e3_25
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c(state, value_34)
                    value_36 = not (value_35)
                    value_31 = value_36
                if value_31:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l14545_b9ec9c97e3_25
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l14542_1f45ad730e_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                try:
                                    value_43 = local_t2p_l14544_c91adaa905_19
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    value_45 = _Cell(value_44)
                                    value_46 = _Vector([value_45], 1)
                                    local_t2p_l14546_1687b53696_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_48 = _roots.keep(local_t2p_l14546_1687b53696_46)
                                value_49 = value_48
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_39, value_42, value_50)
                            _stmt_stack[-1].append(value_51)
                            local_t2p_l14547_447714b96c_51 = value_51
                            _roots.scopes[-1].append(local_t2p_l14547_447714b96c_51)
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
                            value_53 = local_t2p_l14547_447714b96c_51
                            value_54 = _storage._read_tag_722c8d56560652(value_53, _roots.operands[-1])
                            value_55 = value_54 != 7
                            value_56 = value_55
                            if value_55:
                                value_57 = local_t2p_l14547_447714b96c_51
                                value_58 = _storage._read_tag_722c8d56560652(value_57, _roots.operands[-1])
                                value_59 = value_58 != 1
                                value_56 = value_59
                            if value_56:
                                _stmt_stack.append([])
                                try:
                                    value_60 = _Cell("RegExp exec method returned something other than an Object or null")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    _roots.operands[0].append(value_61)
                                    return value_61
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
                        try:
                            value_62 = local_t2p_l14547_447714b96c_51
                            value_63 = _storage._read_tag_722c8d56560652(value_62, None)
                            value_64 = value_63 != 1
                            value_65 = value_64
                            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                            _roots.operands[0].append(value_66)
                            return value_66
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
                value_67 = local_t2p_l14542_1f45ad730e_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _storage._copy_722c8d56560652(value_67, False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14544_c91adaa905_19
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_8464c6923070.fn_t2p_rt_regexp_ts_builtinMatch_48769____e0b630fb67(state, value_69, value_74)
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = len(value_76.cells)
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = value_79 > 0.0
                value_81 = value_80
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                _stmt_stack[-1].append(value_82)
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684 = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684(state, local_t2p_l14555_12df48fe8e_0, local_t2p_l14556_7f457e15ab_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_ea7d341df42a, unit_fa6d08b650da, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_53811_29c3105684 = True
    with state._heap.frame(state, (local_t2p_l14555_12df48fe8e_0, local_t2p_l14556_7f457e15ab_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14556_7f457e15ab_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l14556_7f457e15ab_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = 0.0
                    if math.isnan(value_12):
                        value_12 = 0
                    elif math.isinf(value_12):
                        value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                    else:
                        value_12 = int(value_12)
                    value_13 = int(value_12) & ((1 << 64) - 1)
                    if value_13 < 0 or value_13 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                else:
                    value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_16)
                    value_9 = value_16
                value_17 = _Cell(value_9)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17)
                local_t2p_l14557_6a63e413bf_18 = value_18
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
                value_20 = local_t2p_l14555_12df48fe8e_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("global")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25)
                value_27 = not (value_26)
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l14555_12df48fe8e_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l14557_6a63e413bf_18
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l14555_12df48fe8e_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("unicode")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39)
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l14555_12df48fe8e_0.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell("unicodeSets")
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47)
                    value_41 = value_48
                local_t2p_l14558_6f22543d9a_48 = value_41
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
                value_50 = local_t2p_l14555_12df48fe8e_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_53)
                value_54 = 0.0
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_52, value_53, value_56)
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
                    try:
                        value_58 = local_t2p_l14557_6a63e413bf_18
                        value_59 = value_58.encode('utf-16-le')
                        def value_60(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_61 = value_60(value_59)
                        local_t2p_l14559_aaba1e51e1_61 = _roots.bind(_Cell(value_61))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = _roots.keep(local_t2p_l14559_aaba1e51e1_61)
                    value_64 = value_63
                local_t2p_l14560_f6a4a6c1da_64 = _roots.bind(_Cell(value_64))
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
                    try:
                        value_66 = _Vector([], 0)
                        local_t2p_l14561_3d8456c2d8_66 = _roots.bind(_Cell(value_66))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = _roots.keep(local_t2p_l14561_3d8456c2d8_66)
                    value_69 = value_68
                local_t2p_l14562_8d60232914_69 = _roots.bind(_Cell(value_69))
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_71 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_71:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l14555_12df48fe8e_0.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l14557_6a63e413bf_18
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = fn_t2p_rt_regexp_ts_exec_51989____5fd852643f(state, value_74, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    local_t2p_l14563_1f0d5841fc_77 = value_77
                                    _roots.scopes[-1].append(local_t2p_l14563_1f0d5841fc_77)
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
                                    value_79 = local_t2p_l14563_1f0d5841fc_77
                                    value_80 = _storage._read_tag_722c8d56560652(value_79, _roots.operands[-1])
                                    value_81 = value_80 == 1
                                    if value_81:
                                        def value_82():
                                            nonlocal local_t2p_l14557_6a63e413bf_18, local_t2p_l14558_6f22543d9a_48
                                            with _roots.heap.statement_context:
                                                value_83 = local_t2p_l14562_8d60232914_69.get()
                                                _stmt_stack[-1].append(value_83)
                                                if value_83 is None:
                                                    raise PortableFault(1, None)
                                                value_84 = value_83.get()
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = len(value_84.cells)
                                                value_86 = int(value_85) & ((1 << 64) - 1)
                                                value_87 = float(value_86)
                                                value_88 = value_87 == 0.0
                                                if value_88:
                                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_90)
                                                    value_89 = value_90
                                                else:
                                                    value_91 = local_t2p_l14562_8d60232914_69.get()
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_89 = value_93
                                                _roots.operands[0].append(value_89)
                                                return (value_89,)
                                        _forwarded = value_82()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_94 = local_t2p_l14563_1f0d5841fc_77
                                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_matchedString_53694____7918791fd8(state, value_96)
                                    local_t2p_l14564_9a82bdcba2_97 = value_97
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
                                    value_99 = local_t2p_l14562_8d60232914_69.get()
                                    _stmt_stack[-1].append(value_99)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l14564_9a82bdcba2_97
                                    value_102 = value_101
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = value_100.capacity
                                    try:
                                        value_100.cells.append(_Cell(value_103))
                                        value_105 = len(value_100.cells)
                                        value_100.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                        if value_100.capacity != value_104:
                                            value_100.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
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
                                    value_106 = local_t2p_l14564_9a82bdcba2_97
                                    value_107 = value_106 == ""
                                    if value_107:
                                        def value_108():
                                            nonlocal local_t2p_l14557_6a63e413bf_18, local_t2p_l14558_6f22543d9a_48, local_t2p_l14564_9a82bdcba2_97
                                            with _roots.heap.statement_context:
                                                value_109 = local_t2p_l14555_12df48fe8e_0.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _storage._copy_722c8d56560652(value_109, False)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = local_t2p_l14560_f6a4a6c1da_64.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = local_t2p_l14555_12df48fe8e_0.get()
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _storage._copy_722c8d56560652(value_115, False)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = _Cell(value_116)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, value_118)
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _Cell(value_119)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, value_120)
                                                value_122 = _Cell(value_121)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = local_t2p_l14558_6f22543d9a_48
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_advance_53543____e09be18354(state, value_114, value_122, value_124)
                                                value_126 = value_125
                                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_126,))
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_111, value_112, value_128)
                                        value_108()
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8 = False
def fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69401____a0fafe85f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("sticky")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get sticky")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("y")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c = False
def fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c"
    global _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpIteratorPrototype_12cf4a968c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d = False
def fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d, unit_851cbb19034b
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997 = False
def fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_t2p_top_68233____6180ceb493(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b = False
def fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68877_done___in_aeb339fb6b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_t2p_top_68877____a477e4f4e1(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e = False
def fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e, unit_5229676a188f
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70626_done___in_8864f0d49e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5229676a188f.fn_t2p_rt_regexp_ts_t2p_top_70626____07adc13972(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7dc89d2ded = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7dc89d2ded(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7dc89d2ded"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7dc89d2ded, unit_8464c6923070
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7dc89d2ded:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_7dc89d2ded = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8464c6923070.fn_t2p_rt_regexp_ts_t2p_top_69401_done___in_643d996ada(state)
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
