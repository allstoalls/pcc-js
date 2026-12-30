# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, local_t2p_l14020_a47ee304ff_0) -> float:
    "Generated function: fn_t2p_rt_uri_component_ts_digit_240____d21fc730da"
    with state._heap.frame(state, (local_t2p_l14020_a47ee304ff_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14020_a47ee304ff_0.get()
                value_3 = value_2 >= 48.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l14020_a47ee304ff_0.get()
                    value_6 = value_5 <= 57.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l14020_a47ee304ff_0.get()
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
                value_9 = local_t2p_l14020_a47ee304ff_0.get()
                value_10 = value_9 >= 65.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l14020_a47ee304ff_0.get()
                    value_13 = value_12 <= 70.0
                    value_11 = value_13
                if value_11:
                    try:
                        value_14 = local_t2p_l14020_a47ee304ff_0.get()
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
                value_16 = local_t2p_l14020_a47ee304ff_0.get()
                value_17 = value_16 >= 97.0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l14020_a47ee304ff_0.get()
                    value_20 = value_19 <= 102.0
                    value_18 = value_20
                if value_18:
                    try:
                        value_21 = local_t2p_l14020_a47ee304ff_0.get()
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
    global _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("URI malformed")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_5)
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
def fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de(state, local_t2p_l14021_02f3746b7f_0):
    "Generated function: fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de"
    global _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de, unit_51fda80c043a, unit_8216e04c66d9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_decode_467____b78c79d0de = True
    with state._heap.frame(state, (local_t2p_l14021_02f3746b7f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14021_02f3746b7f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4)
                local_t2p_l14022_5640af7287_5 = value_5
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
                value_7 = local_t2p_l14022_5640af7287_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l14023_2732669317_9 = value_9
                _roots.scopes[-1].append(local_t2p_l14023_2732669317_9)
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
                        value_11 = _Vector([], 0)
                        local_t2p_l14024_33faf90e33_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l14024_33faf90e33_11)
                    value_14 = value_13
                local_t2p_l14025_7a83b49c6b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l14025_7a83b49c6b_14)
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
                    local_t2p_l14026_d30bc750dc_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l14026_d30bc750dc_15
                            value_18 = local_t2p_l14023_2732669317_9
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l14023_2732669317_9
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l14026_d30bc750dc_15
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                value_31 = value_30 != 37.0
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l14025_7a83b49c6b_14
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l14023_2732669317_9
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l14026_d30bc750dc_15
                                        value_37 = value_36
                                        if math.isnan(value_37):
                                            value_37 = 0
                                        elif math.isinf(value_37):
                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                        else:
                                            value_37 = int(value_37)
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        if value_38 < 0 or value_38 >= len(value_35.cells):
                                            raise PortableFault(1, None)
                                        value_39 = value_35.cells[value_38].get()
                                        value_40 = value_33.capacity
                                        try:
                                            value_33.cells.append(_Cell(value_39))
                                            value_41 = len(value_33.cells)
                                            value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_33.capacity != value_40:
                                                value_33.owner = object()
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
                                value_42 = local_t2p_l14026_d30bc750dc_15
                                value_43 = value_42 + 2.0
                                value_44 = local_t2p_l14023_2732669317_9
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = len(value_45.cells)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                value_48 = float(value_47)
                                value_49 = value_43 >= value_48
                                if value_49:
                                    with _roots.heap.statement_context:
                                        value_50 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                        _stmt_stack[-1].append(value_50)
                                        _roots.operands[0].append(value_50)
                                        return value_50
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
                                value_51 = local_t2p_l14023_2732669317_9
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l14026_d30bc750dc_15
                                value_54 = value_53 + 1.0
                                value_55 = value_54
                                if math.isnan(value_55):
                                    value_55 = 0
                                elif math.isinf(value_55):
                                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                else:
                                    value_55 = int(value_55)
                                value_56 = int(value_55) & ((1 << 64) - 1)
                                if value_56 < 0 or value_56 >= len(value_52.cells):
                                    raise PortableFault(1, None)
                                value_57 = value_52.cells[value_56].get()
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, value_58)
                                local_t2p_l14027_38bba5a2a6_59 = value_59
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
                                value_61 = local_t2p_l14023_2732669317_9
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l14026_d30bc750dc_15
                                value_64 = value_63 + 2.0
                                value_65 = value_64
                                if math.isnan(value_65):
                                    value_65 = 0
                                elif math.isinf(value_65):
                                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                else:
                                    value_65 = int(value_65)
                                value_66 = int(value_65) & ((1 << 64) - 1)
                                if value_66 < 0 or value_66 >= len(value_62.cells):
                                    raise PortableFault(1, None)
                                value_67 = value_62.cells[value_66].get()
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = fn_t2p_rt_uri_component_ts_digit_240____d21fc730da(state, value_68)
                                local_t2p_l14028_25807f33b3_69 = value_69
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
                                value_71 = local_t2p_l14027_38bba5a2a6_59
                                value_72 = value_71 < 0.0
                                value_73 = value_72
                                if not value_72:
                                    value_74 = local_t2p_l14028_25807f33b3_69
                                    value_75 = value_74 < 0.0
                                    value_73 = value_75
                                if value_73:
                                    with _roots.heap.statement_context:
                                        value_76 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                        _stmt_stack[-1].append(value_76)
                                        _roots.operands[0].append(value_76)
                                        return value_76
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
                                value_77 = local_t2p_l14025_7a83b49c6b_14
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l14027_38bba5a2a6_59
                                value_80 = value_79 * 16.0
                                value_81 = local_t2p_l14028_25807f33b3_69
                                value_82 = value_80 + value_81
                                value_83 = value_78.capacity
                                try:
                                    value_78.cells.append(_Cell(value_82))
                                    value_84 = len(value_78.cells)
                                    value_78.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                                    if value_78.capacity != value_83:
                                        value_78.owner = object()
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
                                value_85 = local_t2p_l14026_d30bc750dc_15
                                value_86 = value_85 + 2.0
                                local_t2p_l14026_d30bc750dc_15 = value_86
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
                                value_87 = local_t2p_l14026_d30bc750dc_15
                                value_88 = value_87 + 1.0
                                local_t2p_l14026_d30bc750dc_15 = value_88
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
                value_89 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l14025_7a83b49c6b_14
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, value_90, value_92, value_93)
                local_t2p_l14029_b3c228cf91_94 = value_94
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
                value_96 = local_t2p_l14029_b3c228cf91_94
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_97)
                _stmt_stack[-1].append(value_98)
                local_t2p_l14030_ee73fdfe2c_98 = value_98
                _roots.scopes[-1].append(local_t2p_l14030_ee73fdfe2c_98)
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
                value_100 = local_t2p_l14030_ee73fdfe2c_98
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = len(value_101.cells)
                value_103 = int(value_102) & ((1 << 64) - 1)
                value_104 = float(value_103)
                value_105 = local_t2p_l14025_7a83b49c6b_14
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = len(value_106.cells)
                value_108 = int(value_107) & ((1 << 64) - 1)
                value_109 = float(value_108)
                value_110 = value_104 != value_109
                if value_110:
                    _stmt_stack.append([])
                    try:
                        value_111 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                        _stmt_stack[-1].append(value_111)
                        _roots.operands[0].append(value_111)
                        return value_111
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
                    local_t2p_l14031_23e621b1bd_111 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_113 = local_t2p_l14031_23e621b1bd_111
                            value_114 = local_t2p_l14025_7a83b49c6b_14
                            if value_114 is None:
                                raise PortableFault(1, None)
                            value_115 = value_114.get()
                            value_116 = len(value_115.cells)
                            value_117 = int(value_116) & ((1 << 64) - 1)
                            value_118 = float(value_117)
                            value_119 = value_113 < value_118
                            value_120 = value_119
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_120:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l14030_ee73fdfe2c_98
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l14031_23e621b1bd_111
                                value_124 = value_123
                                if math.isnan(value_124):
                                    value_124 = 0
                                elif math.isinf(value_124):
                                    value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                else:
                                    value_124 = int(value_124)
                                value_125 = int(value_124) & ((1 << 64) - 1)
                                if value_125 < 0 or value_125 >= len(value_122.cells):
                                    raise PortableFault(1, None)
                                value_126 = value_122.cells[value_125].get()
                                value_127 = local_t2p_l14025_7a83b49c6b_14
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                _stmt_stack[-1].append(value_128)
                                value_129 = local_t2p_l14031_23e621b1bd_111
                                value_130 = value_129
                                if math.isnan(value_130):
                                    value_130 = 0
                                elif math.isinf(value_130):
                                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                else:
                                    value_130 = int(value_130)
                                value_131 = int(value_130) & ((1 << 64) - 1)
                                if value_131 < 0 or value_131 >= len(value_128.cells):
                                    raise PortableFault(1, None)
                                value_132 = value_128.cells[value_131].get()
                                value_133 = value_126 != value_132
                                if value_133:
                                    with _roots.heap.statement_context:
                                        value_134 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                        _stmt_stack[-1].append(value_134)
                                        _roots.operands[0].append(value_134)
                                        return value_134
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
                                value_135 = local_t2p_l14031_23e621b1bd_111
                                value_136 = value_135 + 1.0
                                local_t2p_l14031_23e621b1bd_111 = value_136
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
                value_137 = local_t2p_l14029_b3c228cf91_94
                value_138 = value_137
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                _stmt_stack[-1].append(value_139)
                state._heap.poll()
                _roots.operands[0].append(value_139)
                return value_139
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
    global _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_uri_component_ts_jsDecodeURICompo_2843dd77ab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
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
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_4, value_5, value_6, value_7, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.value = _storage._store_722c8d56560652(state.global_t2p_rt_uri_component_ts_binding_209____d633017feb.value, value_12)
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
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _roots.operands[0].append(value_14)
                return value_14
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

def fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, local_t2p_l14032_1f2bc4be92_0) -> float:
    "Generated function: fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0"
    with state._heap.frame(state, (local_t2p_l14032_1f2bc4be92_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14032_1f2bc4be92_0.get()
                value_3 = value_2 < 10.0
                if value_3:
                    value_5 = local_t2p_l14032_1f2bc4be92_0.get()
                    value_6 = value_5 + 48.0
                    value_4 = value_6
                else:
                    value_7 = local_t2p_l14032_1f2bc4be92_0.get()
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
def fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d(state, local_t2p_l14033_62232919c9_0):
    "Generated function: fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d"
    global _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d, unit_51fda80c043a, unit_8216e04c66d9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_uri_component_ts_component_1581___a165a3f30d = True
    with state._heap.frame(state, (local_t2p_l14033_62232919c9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14033_62232919c9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4)
                local_t2p_l14034_5b2dce92b2_5 = value_5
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
                        value_7 = local_t2p_l14034_5b2dce92b2_5
                        value_8 = value_7.encode('utf-16-le')
                        def value_9(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_10 = value_9(value_8)
                        local_t2p_l14035_570a090462_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l14035_570a090462_10)
                    value_13 = value_12
                local_t2p_l14036_990d3f0b1f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l14036_990d3f0b1f_13)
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
                    local_t2p_l14037_f451428ccc_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l14037_f451428ccc_14
                            value_17 = local_t2p_l14036_990d3f0b1f_13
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
                            try:
                                value_24 = local_t2p_l14036_990d3f0b1f_13
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = local_t2p_l14037_f451428ccc_14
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
                                local_t2p_l14038_1427da80e3_29 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l14038_1427da80e3_29
                                value_32 = value_31 >= 55296.0
                                value_33 = value_32
                                if value_32:
                                    value_34 = local_t2p_l14038_1427da80e3_29
                                    value_35 = value_34 <= 56319.0
                                    value_33 = value_35
                                if value_33:
                                    try:
                                        value_36 = local_t2p_l14037_f451428ccc_14
                                        value_37 = value_36 + 1.0
                                        local_t2p_l14037_f451428ccc_14 = value_37
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l14037_f451428ccc_14
                                        value_39 = local_t2p_l14036_990d3f0b1f_13
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = len(value_40.cells)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = float(value_42)
                                        value_44 = value_38 >= value_43
                                        value_45 = value_44
                                        if not value_44:
                                            value_46 = local_t2p_l14036_990d3f0b1f_13
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = local_t2p_l14037_f451428ccc_14
                                            value_49 = value_48
                                            if math.isnan(value_49):
                                                value_49 = 0
                                            elif math.isinf(value_49):
                                                value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                            else:
                                                value_49 = int(value_49)
                                            value_50 = int(value_49) & ((1 << 64) - 1)
                                            if value_50 < 0 or value_50 >= len(value_47.cells):
                                                raise PortableFault(1, None)
                                            value_51 = value_47.cells[value_50].get()
                                            value_52 = value_51 < 56320.0
                                            value_45 = value_52
                                        value_53 = value_45
                                        if not value_45:
                                            value_54 = local_t2p_l14036_990d3f0b1f_13
                                            if value_54 is None:
                                                raise PortableFault(1, None)
                                            value_55 = value_54.get()
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = local_t2p_l14037_f451428ccc_14
                                            value_57 = value_56
                                            if math.isnan(value_57):
                                                value_57 = 0
                                            elif math.isinf(value_57):
                                                value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                            else:
                                                value_57 = int(value_57)
                                            value_58 = int(value_57) & ((1 << 64) - 1)
                                            if value_58 < 0 or value_58 >= len(value_55.cells):
                                                raise PortableFault(1, None)
                                            value_59 = value_55.cells[value_58].get()
                                            value_60 = value_59 > 57343.0
                                            value_53 = value_60
                                        if value_53:
                                            def value_61():
                                                nonlocal local_t2p_l14034_5b2dce92b2_5, local_t2p_l14037_f451428ccc_14, local_t2p_l14038_1427da80e3_29
                                                with _roots.heap.statement_context:
                                                    value_62 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                                    _stmt_stack[-1].append(value_62)
                                                    _roots.operands[0].append(value_62)
                                                    return (value_62,)
                                            _forwarded = value_61()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                else:
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l14038_1427da80e3_29
                                        value_64 = value_63 >= 56320.0
                                        value_65 = value_64
                                        if value_64:
                                            value_66 = local_t2p_l14038_1427da80e3_29
                                            value_67 = value_66 <= 57343.0
                                            value_65 = value_67
                                        if value_65:
                                            def value_68():
                                                nonlocal local_t2p_l14034_5b2dce92b2_5, local_t2p_l14037_f451428ccc_14, local_t2p_l14038_1427da80e3_29
                                                with _roots.heap.statement_context:
                                                    value_69 = fn_t2p_rt_uri_component_ts_malformed_375____66eed83ca8(state)
                                                    _stmt_stack[-1].append(value_69)
                                                    _roots.operands[0].append(value_69)
                                                    return (value_69,)
                                            _forwarded = value_68()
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
                                value_70 = local_t2p_l14037_f451428ccc_14
                                value_71 = value_70 + 1.0
                                local_t2p_l14037_f451428ccc_14 = value_71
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
                value_72 = local_t2p_l14034_5b2dce92b2_5
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l14039_22b5471aff_74 = value_74
                _roots.scopes[-1].append(local_t2p_l14039_22b5471aff_74)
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
                        value_76 = _Vector([], 0)
                        local_t2p_l14040_17d30d3129_76 = _roots.bind(_Cell(value_76))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = _roots.keep(local_t2p_l14040_17d30d3129_76)
                    value_79 = value_78
                local_t2p_l14041_48fc686236_79 = value_79
                _roots.scopes[-1].append(local_t2p_l14041_48fc686236_79)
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
                    local_t2p_l14042_44f3613247_80 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_82 = local_t2p_l14042_44f3613247_80
                            value_83 = local_t2p_l14039_22b5471aff_74
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            value_85 = len(value_84.cells)
                            value_86 = int(value_85) & ((1 << 64) - 1)
                            value_87 = float(value_86)
                            value_88 = value_82 < value_87
                            value_89 = value_88
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_89:
                            break
                        try:
                            try:
                                value_90 = local_t2p_l14039_22b5471aff_74
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                value_92 = local_t2p_l14042_44f3613247_80
                                value_93 = value_92
                                if math.isnan(value_93):
                                    value_93 = 0
                                elif math.isinf(value_93):
                                    value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                else:
                                    value_93 = int(value_93)
                                value_94 = int(value_93) & ((1 << 64) - 1)
                                if value_94 < 0 or value_94 >= len(value_91.cells):
                                    raise PortableFault(1, None)
                                value_95 = value_91.cells[value_94].get()
                                local_t2p_l14043_5d146a4721_95 = value_95
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l14043_5d146a4721_95
                                value_98 = value_97 >= 48.0
                                value_99 = value_98
                                if value_98:
                                    value_100 = local_t2p_l14043_5d146a4721_95
                                    value_101 = value_100 <= 57.0
                                    value_99 = value_101
                                value_102 = value_99
                                if not value_99:
                                    value_103 = local_t2p_l14043_5d146a4721_95
                                    value_104 = value_103 >= 65.0
                                    value_105 = value_104
                                    if value_104:
                                        value_106 = local_t2p_l14043_5d146a4721_95
                                        value_107 = value_106 <= 90.0
                                        value_105 = value_107
                                    value_102 = value_105
                                value_108 = value_102
                                if not value_102:
                                    value_109 = local_t2p_l14043_5d146a4721_95
                                    value_110 = value_109 >= 97.0
                                    value_111 = value_110
                                    if value_110:
                                        value_112 = local_t2p_l14043_5d146a4721_95
                                        value_113 = value_112 <= 122.0
                                        value_111 = value_113
                                    value_108 = value_111
                                value_114 = value_108
                                if not value_108:
                                    value_115 = local_t2p_l14043_5d146a4721_95
                                    value_116 = value_115 == 33.0
                                    value_114 = value_116
                                value_117 = value_114
                                if not value_114:
                                    value_118 = local_t2p_l14043_5d146a4721_95
                                    value_119 = value_118 >= 39.0
                                    value_120 = value_119
                                    if value_119:
                                        value_121 = local_t2p_l14043_5d146a4721_95
                                        value_122 = value_121 <= 42.0
                                        value_120 = value_122
                                    value_117 = value_120
                                value_123 = value_117
                                if not value_117:
                                    value_124 = local_t2p_l14043_5d146a4721_95
                                    value_125 = value_124 == 45.0
                                    value_123 = value_125
                                value_126 = value_123
                                if not value_123:
                                    value_127 = local_t2p_l14043_5d146a4721_95
                                    value_128 = value_127 == 46.0
                                    value_126 = value_128
                                value_129 = value_126
                                if not value_126:
                                    value_130 = local_t2p_l14043_5d146a4721_95
                                    value_131 = value_130 == 95.0
                                    value_129 = value_131
                                value_132 = value_129
                                if not value_129:
                                    value_133 = local_t2p_l14043_5d146a4721_95
                                    value_134 = value_133 == 126.0
                                    value_132 = value_134
                                if value_132:
                                    with _roots.heap.statement_context:
                                        value_135 = local_t2p_l14041_48fc686236_79
                                        if value_135 is None:
                                            raise PortableFault(1, None)
                                        value_136 = value_135.get()
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = local_t2p_l14043_5d146a4721_95
                                        value_138 = value_136.capacity
                                        try:
                                            value_136.cells.append(_Cell(value_137))
                                            value_139 = len(value_136.cells)
                                            value_136.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                                            if value_136.capacity != value_138:
                                                value_136.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_140 = local_t2p_l14043_5d146a4721_95
                                        if 16.0 == 0.0:
                                            value_141 = float('nan')
                                        else:
                                            try:
                                                value_141 = math.fmod(value_140, 16.0)
                                            except ValueError:
                                                value_141 = float('nan')
                                        local_t2p_l14044_ca822ef100_141 = value_141
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_143 = local_t2p_l14041_48fc686236_79
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = value_144.capacity
                                        try:
                                            value_144.cells.append(_Cell(37.0))
                                            value_146 = len(value_144.cells)
                                            value_144.capacity = value_145 if value_146 <= value_145 else max(value_146, max(1, value_145 * 2))
                                            if value_144.capacity != value_145:
                                                value_144.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_147 = local_t2p_l14041_48fc686236_79
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l14043_5d146a4721_95
                                        value_150 = local_t2p_l14044_ca822ef100_141
                                        value_151 = value_149 - value_150
                                        if 16.0 == 0.0:
                                            value_152 = float('nan') if value_151 == 0.0 or math.isnan(value_151) else math.copysign(float('inf'), value_151 * math.copysign(1.0, 16.0))
                                        else:
                                            value_152 = value_151 / 16.0
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, value_153)
                                        value_155 = value_148.capacity
                                        try:
                                            value_148.cells.append(_Cell(value_154))
                                            value_156 = len(value_148.cells)
                                            value_148.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                            if value_148.capacity != value_155:
                                                value_148.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_157 = local_t2p_l14041_48fc686236_79
                                        if value_157 is None:
                                            raise PortableFault(1, None)
                                        value_158 = value_157.get()
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l14044_ca822ef100_141
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = fn_t2p_rt_uri_component_ts_hexUpper_1523____f4db5aa3b0(state, value_160)
                                        value_162 = value_158.capacity
                                        try:
                                            value_158.cells.append(_Cell(value_161))
                                            value_163 = len(value_158.cells)
                                            value_158.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                                            if value_158.capacity != value_162:
                                                value_158.owner = object()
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
                                value_164 = local_t2p_l14042_44f3613247_80
                                value_165 = value_164 + 1.0
                                local_t2p_l14042_44f3613247_80 = value_165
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
                value_166 = local_t2p_l14041_48fc686236_79
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _stmt_stack[-1].append(value_167)
                value_168 = 0.0
                if math.isnan(value_168):
                    value_168 = 0
                elif math.isinf(value_168):
                    value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                else:
                    value_168 = int(value_168)
                value_169 = int(value_168) & ((1 << 64) - 1)
                value_170 = local_t2p_l14041_48fc686236_79
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = len(value_171.cells)
                value_173 = int(value_172) & ((1 << 64) - 1)
                value_174 = float(value_173)
                value_175 = value_174
                if math.isnan(value_175):
                    value_175 = 0
                elif math.isinf(value_175):
                    value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                else:
                    value_175 = int(value_175)
                value_176 = int(value_175) & ((1 << 64) - 1)
                if value_169 < 0 or value_176 < value_169 or value_176 > len(value_167.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_177 = _roots.keep(bytearray())
                for value_178 in range(value_169, value_176):
                    value_179 = _roots.keep(value_167.cells[value_178].get())
                    if not (0 <= value_179 <= 65535) or int(value_179) != value_179:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_180 = int(value_179)
                    value_177.append(value_180 & 255)
                    value_177.append(value_180 >> 8)
                try:
                    value_181 = value_177.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_182 = value_181
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                _stmt_stack[-1].append(value_183)
                state._heap.poll()
                _roots.operands[0].append(value_183)
                return value_183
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
    global _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_uri_component_ts_jsEncodeURICompo_2ffd1077be = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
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
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_4, value_5, value_6, value_7, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.value = _storage._store_722c8d56560652(state.global_t2p_rt_uri_component_ts_encoder_1492____1a30df21ad.value, value_12)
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
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _roots.operands[0].append(value_14)
                return value_14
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
def fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd(state, local_t2p_l14045_475792a0ed_0, local_t2p_l14046_857067e898_1, local_t2p_l14047_2bbd1544f8_2, local_t2p_l14048_687fef287f_3):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd"
    global _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_12_acb4a1bbcd = True
    with state._heap.frame(state, (local_t2p_l14045_475792a0ed_0, local_t2p_l14046_857067e898_1, local_t2p_l14047_2bbd1544f8_2, local_t2p_l14048_687fef287f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14048_687fef287f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
def fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266(state, local_t2p_l14049_8cfc6ba82d_0, local_t2p_l14050_ea48b85061_1, local_t2p_l14051_bbc1ab53ff_2, local_t2p_l14052_775b1d56e6_3):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266"
    global _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266, unit_51fda80c043a
    if not _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_uri_component_ts_t2p_static_fn_26_b23aa90266 = True
    with state._heap.frame(state, (local_t2p_l14049_8cfc6ba82d_0, local_t2p_l14050_ea48b85061_1, local_t2p_l14051_bbc1ab53ff_2, local_t2p_l14052_775b1d56e6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l14052_775b1d56e6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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

def fn_t2p_rt_uri_component_ts_t2p_u7432705f727_71e7e0b0b5(state):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_u7432705f727_71e7e0b0b5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_uri_component_ts_binding_209___in_b14dcbe645(state)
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

def fn_t2p_rt_uri_component_ts_t2p_u7432705f727_54e6aceec6(state):
    "Generated function: fn_t2p_rt_uri_component_ts_t2p_u7432705f727_54e6aceec6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_uri_component_ts_encoder_1492___i_220a57a679(state)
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
