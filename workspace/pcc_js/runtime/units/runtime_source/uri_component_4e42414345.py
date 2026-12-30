# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, local_t2p_l0_f2d30b3280_0) -> float:
    "Generated function: fn_t2p_rt_uri_component_ts_digit_240____d21fc730da"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                value_3 = value_2 >= 48.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l0_f2d30b3280_0.get()
                    value_6 = value_5 <= 57.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l0_f2d30b3280_0.get()
                        value_8 = value_7 - 48.0
                        return value_8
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
                value_9 = local_t2p_l0_f2d30b3280_0.get()
                value_10 = value_9 >= 65.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l0_f2d30b3280_0.get()
                    value_13 = value_12 <= 70.0
                    value_11 = value_13
                if value_11:
                    try:
                        value_14 = local_t2p_l0_f2d30b3280_0.get()
                        value_15 = value_14 - 55.0
                        return value_15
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
                value_16 = local_t2p_l0_f2d30b3280_0.get()
                value_17 = value_16 >= 97.0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l0_f2d30b3280_0.get()
                    value_20 = value_19 <= 102.0
                    value_18 = value_20
                if value_18:
                    try:
                        value_21 = local_t2p_l0_f2d30b3280_0.get()
                        value_22 = value_21 - 87.0
                        return value_22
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
                value_23 = -(1.0)
                return value_23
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

_linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8 = False
def fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state):
    "Generated function: fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8"
    global _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("URI malformed")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

_linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de = False
def fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de(state, local_t2p_l1_135d58562b_0):
    "Generated function: fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de"
    global _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de, unit_8216e04c66d9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de:
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_3)
                local_t2p_l2_2f5406a576_4 = value_4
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
                value_6 = local_t2p_l2_2f5406a576_4
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3_4724bf89c3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_8)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l4_683efe3e44_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l4_683efe3e44_10)
                    value_13 = value_12
                local_t2p_l5_b0cb50bf84_13 = value_13
                _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_13)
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
                    local_t2p_l6_67104717c4_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l6_67104717c4_14
                            value_17 = local_t2p_l3_4724bf89c3_8
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_16 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l3_4724bf89c3_8
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l6_67104717c4_14
                                value_27 = value_26
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                value_30 = value_29 != 37.0
                                if value_30:
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l5_b0cb50bf84_13
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l3_4724bf89c3_8
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l6_67104717c4_14
                                        value_36 = value_35
                                        if math.isnan(value_36):
                                            value_36 = 0
                                        elif math.isinf(value_36):
                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                        else:
                                            value_36 = int(value_36)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        if value_37 < 0 or value_37 >= len(value_34.cells):
                                            raise PortableFault(1, None)
                                        value_38 = value_34.cells[value_37].get()
                                        value_39 = value_32.capacity
                                        try:
                                            value_32.cells.append(_Cell(value_38))
                                            value_40 = len(value_32.cells)
                                            value_32.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                                            if value_32.capacity != value_39:
                                                value_32.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_41 = local_t2p_l6_67104717c4_14
                                value_42 = value_41 + 2.0
                                value_43 = local_t2p_l3_4724bf89c3_8
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = len(value_44.cells)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                value_47 = float(value_46)
                                value_48 = value_42 >= value_47
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                        _stmt_stack[-1].append(value_49)
                                        _roots.operands[0].append(value_49)
                                        return value_49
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
                                value_50 = local_t2p_l3_4724bf89c3_8
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l6_67104717c4_14
                                value_53 = value_52 + 1.0
                                value_54 = value_53
                                if math.isnan(value_54):
                                    value_54 = 0
                                elif math.isinf(value_54):
                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                else:
                                    value_54 = int(value_54)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                if value_55 < 0 or value_55 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_56 = value_51.cells[value_55].get()
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, value_57)
                                local_t2p_l7_cf2c831fd4_58 = value_58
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
                                value_60 = local_t2p_l3_4724bf89c3_8
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l6_67104717c4_14
                                value_63 = value_62 + 2.0
                                value_64 = value_63
                                if math.isnan(value_64):
                                    value_64 = 0
                                elif math.isinf(value_64):
                                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                else:
                                    value_64 = int(value_64)
                                value_65 = int(value_64) & ((1 << 64) - 1)
                                if value_65 < 0 or value_65 >= len(value_61.cells):
                                    raise PortableFault(1, None)
                                value_66 = value_61.cells[value_65].get()
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, value_67)
                                local_t2p_l8_73d7c64049_68 = value_68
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
                                value_70 = local_t2p_l7_cf2c831fd4_58
                                value_71 = value_70 < 0.0
                                value_72 = value_71
                                if not value_71:
                                    value_73 = local_t2p_l8_73d7c64049_68
                                    value_74 = value_73 < 0.0
                                    value_72 = value_74
                                if value_72:
                                    with _roots.heap.statement_context:
                                        value_75 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                        _stmt_stack[-1].append(value_75)
                                        _roots.operands[0].append(value_75)
                                        return value_75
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
                                value_76 = local_t2p_l5_b0cb50bf84_13
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l7_cf2c831fd4_58
                                value_79 = value_78 * 16.0
                                value_80 = local_t2p_l8_73d7c64049_68
                                value_81 = value_79 + value_80
                                value_82 = value_77.capacity
                                try:
                                    value_77.cells.append(_Cell(value_81))
                                    value_83 = len(value_77.cells)
                                    value_77.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                    if value_77.capacity != value_82:
                                        value_77.owner = object()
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
                            try:
                                value_84 = local_t2p_l6_67104717c4_14
                                value_85 = value_84 + 2.0
                                local_t2p_l6_67104717c4_14 = value_85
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
                                value_86 = local_t2p_l6_67104717c4_14
                                value_87 = value_86 + 1.0
                                local_t2p_l6_67104717c4_14 = value_87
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
                value_88 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l5_b0cb50bf84_13
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, value_89, value_91, value_92)
                local_t2p_l9_48b1474cb7_93 = value_93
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
                value_95 = local_t2p_l9_48b1474cb7_93
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_96)
                _stmt_stack[-1].append(value_97)
                local_t2p_l10_bfb1783f2d_97 = value_97
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_97)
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
                value_99 = local_t2p_l10_bfb1783f2d_97
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                _stmt_stack[-1].append(value_100)
                value_101 = len(value_100.cells)
                value_102 = int(value_101) & ((1 << 64) - 1)
                value_103 = float(value_102)
                value_104 = local_t2p_l5_b0cb50bf84_13
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _stmt_stack[-1].append(value_105)
                value_106 = len(value_105.cells)
                value_107 = int(value_106) & ((1 << 64) - 1)
                value_108 = float(value_107)
                value_109 = value_103 != value_108
                if value_109:
                    _stmt_stack.append([])
                    try:
                        value_110 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                        _stmt_stack[-1].append(value_110)
                        _roots.operands[0].append(value_110)
                        return value_110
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
                try:
                    local_t2p_l11_3de17e38ad_110 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_112 = local_t2p_l11_3de17e38ad_110
                            value_113 = local_t2p_l5_b0cb50bf84_13
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            value_115 = len(value_114.cells)
                            value_116 = int(value_115) & ((1 << 64) - 1)
                            value_117 = float(value_116)
                            value_118 = value_112 < value_117
                            value_119 = value_118
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_119:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l10_bfb1783f2d_97
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l11_3de17e38ad_110
                                value_123 = value_122
                                if math.isnan(value_123):
                                    value_123 = 0
                                elif math.isinf(value_123):
                                    value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                else:
                                    value_123 = int(value_123)
                                value_124 = int(value_123) & ((1 << 64) - 1)
                                if value_124 < 0 or value_124 >= len(value_121.cells):
                                    raise PortableFault(1, None)
                                value_125 = value_121.cells[value_124].get()
                                value_126 = local_t2p_l5_b0cb50bf84_13
                                if value_126 is None:
                                    raise PortableFault(1, None)
                                value_127 = value_126.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = local_t2p_l11_3de17e38ad_110
                                value_129 = value_128
                                if math.isnan(value_129):
                                    value_129 = 0
                                elif math.isinf(value_129):
                                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                else:
                                    value_129 = int(value_129)
                                value_130 = int(value_129) & ((1 << 64) - 1)
                                if value_130 < 0 or value_130 >= len(value_127.cells):
                                    raise PortableFault(1, None)
                                value_131 = value_127.cells[value_130].get()
                                value_132 = value_125 != value_131
                                if value_132:
                                    with _roots.heap.statement_context:
                                        value_133 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                        _stmt_stack[-1].append(value_133)
                                        _roots.operands[0].append(value_133)
                                        return value_133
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
                            try:
                                value_134 = local_t2p_l11_3de17e38ad_110
                                value_135 = value_134 + 1.0
                                local_t2p_l11_3de17e38ad_110 = value_135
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
                value_136 = local_t2p_l9_48b1474cb7_93
                value_137 = value_136
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                _stmt_stack[-1].append(value_138)
                state._heap.poll()
                _roots.operands[0].append(value_138)
                return value_138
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

_linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab = False
def fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab(state):
    "Generated function: fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab"
    global _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("decodeURIComponent")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("function decodeURIComponent() { [native code] }")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd, invoke, clone, state._function_code(fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_4, value_5, value_6, value_7, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.value = value_12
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
                value_13 = state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.get()
                _roots.operands[0].append(value_13)
                return value_13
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

def fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, local_t2p_l12_ce5cecb714_0) -> float:
    "Generated function: fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0"
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l12_ce5cecb714_0.get()
                value_3 = value_2 < 10.0
                if value_3:
                    value_5 = local_t2p_l12_ce5cecb714_0.get()
                    value_6 = value_5 + 48.0
                    value_4 = value_6
                else:
                    value_7 = local_t2p_l12_ce5cecb714_0.get()
                    value_8 = value_7 + 55.0
                    value_4 = value_8
                return value_4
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

_linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d = False
def fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d(state, local_t2p_l13_7c5e0b83ce_0):
    "Generated function: fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d"
    global _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d, unit_8216e04c66d9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d:
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_3)
                local_t2p_l14_1e0578a88a_4 = value_4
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
                        value_6 = local_t2p_l14_1e0578a88a_4
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l15_c11a0aeb31_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l15_c11a0aeb31_9)
                    value_12 = value_11
                local_t2p_l16_0ee134e0ea_12 = value_12
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_12)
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
                    local_t2p_l17_abcbcd630c_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_15 = local_t2p_l17_abcbcd630c_13
                            value_16 = local_t2p_l16_0ee134e0ea_12
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            try:
                                value_23 = local_t2p_l16_0ee134e0ea_12
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = local_t2p_l17_abcbcd630c_13
                                value_26 = value_25
                                if math.isnan(value_26):
                                    value_26 = 0
                                elif math.isinf(value_26):
                                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                else:
                                    value_26 = int(value_26)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                if value_27 < 0 or value_27 >= len(value_24.cells):
                                    raise PortableFault(1, None)
                                value_28 = value_24.cells[value_27].get()
                                local_t2p_l18_8601e4b9fd_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l18_8601e4b9fd_28
                                value_31 = value_30 >= 55296.0
                                value_32 = value_31
                                if value_31:
                                    value_33 = local_t2p_l18_8601e4b9fd_28
                                    value_34 = value_33 <= 56319.0
                                    value_32 = value_34
                                if value_32:
                                    try:
                                        value_35 = local_t2p_l17_abcbcd630c_13
                                        value_36 = value_35 + 1.0
                                        local_t2p_l17_abcbcd630c_13 = value_36
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l17_abcbcd630c_13
                                        value_38 = local_t2p_l16_0ee134e0ea_12
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = len(value_39.cells)
                                        value_41 = int(value_40) & ((1 << 64) - 1)
                                        value_42 = float(value_41)
                                        value_43 = value_37 >= value_42
                                        value_44 = value_43
                                        if not value_43:
                                            value_45 = local_t2p_l16_0ee134e0ea_12
                                            if value_45 is None:
                                                raise PortableFault(1, None)
                                            value_46 = value_45.get()
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l17_abcbcd630c_13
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
                                            value_51 = value_50 < 56320.0
                                            value_44 = value_51
                                        value_52 = value_44
                                        if not value_44:
                                            value_53 = local_t2p_l16_0ee134e0ea_12
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l17_abcbcd630c_13
                                            value_56 = value_55
                                            if math.isnan(value_56):
                                                value_56 = 0
                                            elif math.isinf(value_56):
                                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                            else:
                                                value_56 = int(value_56)
                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                            if value_57 < 0 or value_57 >= len(value_54.cells):
                                                raise PortableFault(1, None)
                                            value_58 = value_54.cells[value_57].get()
                                            value_59 = value_58 > 57343.0
                                            value_52 = value_59
                                        if value_52:
                                            def value_60():
                                                nonlocal local_t2p_l14_1e0578a88a_4, local_t2p_l17_abcbcd630c_13, local_t2p_l18_8601e4b9fd_28
                                                with _roots.heap.statement_context:
                                                    value_61 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                                    _stmt_stack[-1].append(value_61)
                                                    _roots.operands[0].append(value_61)
                                                    return (value_61,)
                                            _forwarded = value_60()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                else:
                                    with _roots.heap.statement_context:
                                        value_62 = local_t2p_l18_8601e4b9fd_28
                                        value_63 = value_62 >= 56320.0
                                        value_64 = value_63
                                        if value_63:
                                            value_65 = local_t2p_l18_8601e4b9fd_28
                                            value_66 = value_65 <= 57343.0
                                            value_64 = value_66
                                        if value_64:
                                            def value_67():
                                                nonlocal local_t2p_l14_1e0578a88a_4, local_t2p_l17_abcbcd630c_13, local_t2p_l18_8601e4b9fd_28
                                                with _roots.heap.statement_context:
                                                    value_68 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                                    _stmt_stack[-1].append(value_68)
                                                    _roots.operands[0].append(value_68)
                                                    return (value_68,)
                                            _forwarded = value_67()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_69 = local_t2p_l17_abcbcd630c_13
                                value_70 = value_69 + 1.0
                                local_t2p_l17_abcbcd630c_13 = value_70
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
                value_71 = local_t2p_l14_1e0578a88a_4
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l19_4c1a73dcb3_73 = value_73
                _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_73)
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
                        value_75 = _Vector([], 0)
                        local_t2p_l20_414de710bd_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l20_414de710bd_75)
                    value_78 = value_77
                local_t2p_l21_5df930dc86_78 = value_78
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_78)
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
                    local_t2p_l22_ac72df1520_79 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_81 = local_t2p_l22_ac72df1520_79
                            value_82 = local_t2p_l19_4c1a73dcb3_73
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_81 < value_86
                            value_88 = value_87
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_88:
                            break
                        try:
                            try:
                                value_89 = local_t2p_l19_4c1a73dcb3_73
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                value_91 = local_t2p_l22_ac72df1520_79
                                value_92 = value_91
                                if math.isnan(value_92):
                                    value_92 = 0
                                elif math.isinf(value_92):
                                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                else:
                                    value_92 = int(value_92)
                                value_93 = int(value_92) & ((1 << 64) - 1)
                                if value_93 < 0 or value_93 >= len(value_90.cells):
                                    raise PortableFault(1, None)
                                value_94 = value_90.cells[value_93].get()
                                local_t2p_l23_70c7383ef8_94 = value_94
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l23_70c7383ef8_94
                                value_97 = value_96 >= 48.0
                                value_98 = value_97
                                if value_97:
                                    value_99 = local_t2p_l23_70c7383ef8_94
                                    value_100 = value_99 <= 57.0
                                    value_98 = value_100
                                value_101 = value_98
                                if not value_98:
                                    value_102 = local_t2p_l23_70c7383ef8_94
                                    value_103 = value_102 >= 65.0
                                    value_104 = value_103
                                    if value_103:
                                        value_105 = local_t2p_l23_70c7383ef8_94
                                        value_106 = value_105 <= 90.0
                                        value_104 = value_106
                                    value_101 = value_104
                                value_107 = value_101
                                if not value_101:
                                    value_108 = local_t2p_l23_70c7383ef8_94
                                    value_109 = value_108 >= 97.0
                                    value_110 = value_109
                                    if value_109:
                                        value_111 = local_t2p_l23_70c7383ef8_94
                                        value_112 = value_111 <= 122.0
                                        value_110 = value_112
                                    value_107 = value_110
                                value_113 = value_107
                                if not value_107:
                                    value_114 = local_t2p_l23_70c7383ef8_94
                                    value_115 = value_114 == 33.0
                                    value_113 = value_115
                                value_116 = value_113
                                if not value_113:
                                    value_117 = local_t2p_l23_70c7383ef8_94
                                    value_118 = value_117 >= 39.0
                                    value_119 = value_118
                                    if value_118:
                                        value_120 = local_t2p_l23_70c7383ef8_94
                                        value_121 = value_120 <= 42.0
                                        value_119 = value_121
                                    value_116 = value_119
                                value_122 = value_116
                                if not value_116:
                                    value_123 = local_t2p_l23_70c7383ef8_94
                                    value_124 = value_123 == 45.0
                                    value_122 = value_124
                                value_125 = value_122
                                if not value_122:
                                    value_126 = local_t2p_l23_70c7383ef8_94
                                    value_127 = value_126 == 46.0
                                    value_125 = value_127
                                value_128 = value_125
                                if not value_125:
                                    value_129 = local_t2p_l23_70c7383ef8_94
                                    value_130 = value_129 == 95.0
                                    value_128 = value_130
                                value_131 = value_128
                                if not value_128:
                                    value_132 = local_t2p_l23_70c7383ef8_94
                                    value_133 = value_132 == 126.0
                                    value_131 = value_133
                                if value_131:
                                    with _roots.heap.statement_context:
                                        value_134 = local_t2p_l21_5df930dc86_78
                                        if value_134 is None:
                                            raise PortableFault(1, None)
                                        value_135 = value_134.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = local_t2p_l23_70c7383ef8_94
                                        value_137 = value_135.capacity
                                        try:
                                            value_135.cells.append(_Cell(value_136))
                                            value_138 = len(value_135.cells)
                                            value_135.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                            if value_135.capacity != value_137:
                                                value_135.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_139 = local_t2p_l23_70c7383ef8_94
                                        if 16.0 == 0.0:
                                            value_140 = float('nan')
                                        else:
                                            try:
                                                value_140 = math.fmod(value_139, 16.0)
                                            except ValueError:
                                                value_140 = float('nan')
                                        local_t2p_l24_80c640f929_140 = value_140
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_142 = local_t2p_l21_5df930dc86_78
                                        if value_142 is None:
                                            raise PortableFault(1, None)
                                        value_143 = value_142.get()
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = value_143.capacity
                                        try:
                                            value_143.cells.append(_Cell(37.0))
                                            value_145 = len(value_143.cells)
                                            value_143.capacity = value_144 if value_145 <= value_144 else max(value_145, max(1, value_144 * 2))
                                            if value_143.capacity != value_144:
                                                value_143.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_146 = local_t2p_l21_5df930dc86_78
                                        if value_146 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_146.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l23_70c7383ef8_94
                                        value_149 = local_t2p_l24_80c640f929_140
                                        value_150 = value_148 - value_149
                                        if 16.0 == 0.0:
                                            value_151 = float('nan') if value_150 == 0.0 or math.isnan(value_150) else math.copysign(float('inf'), value_150 * math.copysign(1.0, 16.0))
                                        else:
                                            value_151 = value_150 / 16.0
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, value_152)
                                        value_154 = value_147.capacity
                                        try:
                                            value_147.cells.append(_Cell(value_153))
                                            value_155 = len(value_147.cells)
                                            value_147.capacity = value_154 if value_155 <= value_154 else max(value_155, max(1, value_154 * 2))
                                            if value_147.capacity != value_154:
                                                value_147.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_156 = local_t2p_l21_5df930dc86_78
                                        if value_156 is None:
                                            raise PortableFault(1, None)
                                        value_157 = value_156.get()
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = local_t2p_l24_80c640f929_140
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, value_159)
                                        value_161 = value_157.capacity
                                        try:
                                            value_157.cells.append(_Cell(value_160))
                                            value_162 = len(value_157.cells)
                                            value_157.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                                            if value_157.capacity != value_161:
                                                value_157.owner = object()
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
                                value_163 = local_t2p_l22_ac72df1520_79
                                value_164 = value_163 + 1.0
                                local_t2p_l22_ac72df1520_79 = value_164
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
                value_165 = local_t2p_l21_5df930dc86_78
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165.get()
                _stmt_stack[-1].append(value_166)
                value_167 = 0.0
                if math.isnan(value_167):
                    value_167 = 0
                elif math.isinf(value_167):
                    value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                else:
                    value_167 = int(value_167)
                value_168 = int(value_167) & ((1 << 64) - 1)
                value_169 = local_t2p_l21_5df930dc86_78
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169.get()
                _stmt_stack[-1].append(value_170)
                value_171 = len(value_170.cells)
                value_172 = int(value_171) & ((1 << 64) - 1)
                value_173 = float(value_172)
                value_174 = value_173
                if math.isnan(value_174):
                    value_174 = 0
                elif math.isinf(value_174):
                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                else:
                    value_174 = int(value_174)
                value_175 = int(value_174) & ((1 << 64) - 1)
                if value_168 < 0 or value_175 < value_168 or value_175 > len(value_166.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_176 = _roots.keep(bytearray())
                for value_177 in range(value_168, value_175):
                    value_178 = _roots.keep(value_166.cells[value_177].get())
                    if not (0 <= value_178 <= 65535) or int(value_178) != value_178:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_179 = int(value_178)
                    value_176.append(value_179 & 255)
                    value_176.append(value_179 >> 8)
                try:
                    value_180 = value_176.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_181 = value_180
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                _stmt_stack[-1].append(value_182)
                state._heap.poll()
                _roots.operands[0].append(value_182)
                return value_182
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

_linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be = False
def fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be(state):
    "Generated function: fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be"
    global _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("encodeURIComponent")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("function encodeURIComponent() { [native code] }")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266, invoke, clone, state._function_code(fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_4, value_5, value_6, value_7, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.value = value_12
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
                value_13 = state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.get()
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd = False
def fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd"
    global _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l28_fa5f01525c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de(state, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266 = False
def fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266"
    global _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266 = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32_adacdc6612_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d(state, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645 = False
def fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645(state):
    "Generated function: fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645"
    global _linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679 = False
def fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679(state):
    "Generated function: fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679"
    global _linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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
