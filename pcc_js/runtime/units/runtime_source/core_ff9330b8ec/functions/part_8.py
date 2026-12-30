# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _key_comparison
from pcc_js.runtime import _descriptor_index
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff = False
def fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1, local_t2p_l1094_94c0690383_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff"
    global _linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff = True
    with state._heap.frame(state, (local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1, local_t2p_l1094_94c0690383_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1092_b1d9b8ff39_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1093_c475a4fb51_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1094_94c0690383_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40(state, value_6, value_8, value_11, value_12)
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

def fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, local_t2p_l1115_dbd1b89ee8_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf"
    with state._heap.frame(state, (local_t2p_l1115_dbd1b89ee8_0,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.array_index(local_t2p_l1115_dbd1b89ee8_0)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l1115_dbd1b89ee8_0.get()
                value_3 = len(value_2)
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = float(value_4)
                local_t2p_l1116_2736728410_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1116_2736728410_5
                value_8 = value_7 == 0.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l1116_2736728410_5
                    value_11 = value_10 > 10.0
                    value_9 = value_11
                if value_9:
                    try:
                        value_12 = -(1.0)
                        return value_12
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
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l1115_dbd1b89ee8_0.get()
                        value_14 = value_13.encode('utf-16-le')
                        def value_15(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_16 = value_15(value_14)
                        local_t2p_l1117_af23be2dfd_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l1117_af23be2dfd_16)
                    value_19 = value_18
                local_t2p_l1118_aebb9bd0d5_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1118_aebb9bd0d5_19)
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
                value_21 = local_t2p_l1118_aebb9bd0d5_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = local_t2p_l1116_2736728410_5
                value_27 = value_25 != value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l1116_2736728410_5
                    value_30 = value_29 > 1.0
                    value_31 = value_30
                    if value_30:
                        value_32 = local_t2p_l1118_aebb9bd0d5_19
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = 0.0
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_36 = value_33.cells[value_35].get()
                        value_37 = value_36 == 48.0
                        value_31 = value_37
                    value_28 = value_31
                if value_28:
                    try:
                        value_38 = -(1.0)
                        return value_38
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
                local_t2p_l1119_a7f4635d43_38 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1120_c39107b961_39 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_41 = local_t2p_l1120_c39107b961_39
                            value_42 = local_t2p_l1116_2736728410_5
                            value_43 = value_41 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l1118_aebb9bd0d5_19
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = local_t2p_l1120_c39107b961_39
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
                                value_51 = value_50 - 48.0
                                local_t2p_l1121_bb05cbfa67_51 = value_51
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l1121_bb05cbfa67_51
                                value_54 = value_53 < 0.0
                                value_55 = value_54
                                if not value_54:
                                    value_56 = local_t2p_l1121_bb05cbfa67_51
                                    value_57 = value_56 > 9.0
                                    value_55 = value_57
                                if value_55:
                                    try:
                                        value_58 = -(1.0)
                                        return value_58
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
                                value_59 = local_t2p_l1119_a7f4635d43_38
                                value_60 = value_59 * 10.0
                                value_61 = local_t2p_l1121_bb05cbfa67_51
                                value_62 = value_60 + value_61
                                local_t2p_l1119_a7f4635d43_38 = value_62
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
                                value_63 = local_t2p_l1120_c39107b961_39
                                value_64 = value_63 + 1.0
                                local_t2p_l1120_c39107b961_39 = value_64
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
                value_65 = local_t2p_l1119_a7f4635d43_38
                value_66 = value_65 < 4294967295.0
                if value_66:
                    value_68 = local_t2p_l1119_a7f4635d43_38
                    value_67 = value_68
                else:
                    value_69 = -(1.0)
                    value_67 = value_69
                return value_67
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

_linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb = False
def fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb(state, local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb"
    global _linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb = True
    with state._heap.frame(state, (local_t2p_l1210_f2562269ef_0, local_t2p_l1211_2004cbb1f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1210_f2562269ef_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1211_2004cbb1f3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArraySetLengthMode_5966_33432a0f78(state, value_5, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c = False
def fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c(state, local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c"
    global _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c = True
    with state._heap.frame(state, (local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1232_a20fc405fc_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = _storage._copy_bd2038ed2e069f(value_6, False)
                local_t2p_l1235_32a929953e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1235_32a929953e_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1235_32a929953e_7
                value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                value_11 = value_10 != 3
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: missing array descriptor storage")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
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
                        return None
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
                value_14 = local_t2p_l1233_02930c609c_1.get()
                value_15 = local_t2p_l1235_32a929953e_7
                if value_15.tag != 3:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_14 < value_20
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l1235_32a929953e_7
                    if value_23.tag != 3:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(1)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = local_t2p_l1233_02930c609c_1.get()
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
                    value_22 = value_29
                local_t2p_l1236_b2972e2f1a_29 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = local_t2p_l1234_31d2410eb2_2.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                value_34 = not (value_33)
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l1234_31d2410eb2_2.get()
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                    value_35 = value_38
                value_39 = value_35
                if value_35:
                    value_40 = local_t2p_l1234_31d2410eb2_2.get()
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                    value_43 = local_t2p_l1235_32a929953e_7
                    if value_43.tag != 3:
                        raise PortableFault(1, None)
                    value_44 = value_43._read(2)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                    value_47 = not (value_46)
                    value_48 = value_42 == value_47
                    value_39 = value_48
                value_49 = value_39
                if value_39:
                    value_50 = local_t2p_l1234_31d2410eb2_2.get()
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    value_52 = (value_51._fields[7].get() if value_51._addressed & (1 << 7) else value_51._fields[7])
                    value_53 = local_t2p_l1235_32a929953e_7
                    if value_53.tag != 3:
                        raise PortableFault(1, None)
                    value_54 = value_53._read(2)
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                    value_57 = not (value_56)
                    value_58 = value_52 == value_57
                    value_49 = value_58
                local_t2p_l1237_51684aa8a9_58 = value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l1236_b2972e2f1a_29
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l1237_51684aa8a9_58
                    value_61 = value_62
                if value_61:
                    try:
                        value_63 = None
                        try:
                            value_65 = local_t2p_l1235_32a929953e_7
                            if value_65.tag != 3:
                                raise PortableFault(1, None)
                            value_66 = value_65._read(0)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_64 = value_67
                        except PortableFault as value_68:
                            value_63 = value_68
                            value_64 = None
                        value_69 = local_t2p_l1233_02930c609c_1.get()
                        value_70 = value_69
                        if math.isnan(value_70):
                            value_70 = 0
                        elif math.isinf(value_70):
                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                        else:
                            value_70 = int(value_70)
                        value_71 = int(value_70) & ((1 << 64) - 1)
                        value_72 = local_t2p_l1234_31d2410eb2_2.get()
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                        if value_63 is not None:
                            raise value_63
                        if value_71 < 0 or value_71 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_64.cells[value_71].value = _storage._store_722c8d56560652(value_64.cells[value_71].value, value_75)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1237_51684aa8a9_58
                        value_77 = value_76
                        if value_76:
                            value_78 = local_t2p_l1233_02930c609c_1.get()
                            value_79 = local_t2p_l1235_32a929953e_7
                            if value_79.tag != 3:
                                raise PortableFault(1, None)
                            value_80 = value_79._read(0)
                            _stmt_stack[-1].append(value_80)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = len(value_81.cells)
                            value_83 = int(value_82) & ((1 << 64) - 1)
                            value_84 = float(value_83)
                            value_85 = value_78 <= value_84
                            value_77 = value_85
                        value_86 = value_77
                        if value_77:
                            value_87 = local_t2p_l1232_a20fc405fc_0.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l1233_02930c609c_1.get()
                                    local_t2p_l1238_cfe46f1cdd_89 = value_89
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_91 = local_t2p_l1238_cfe46f1cdd_89
                                value_92 = value_91 == 0.0
                                if value_92:
                                    value_93 = "0"
                                else:
                                    value_94 = local_t2p_l1238_cfe46f1cdd_89
                                    value_95 = _roots.keep(_t2p_float_text(value_94, 64, "Decimal"))
                                    value_93 = value_95
                                value_96 = _roots.keep(value_93)
                            value_97 = "" + value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_88, value_98)
                            value_100 = value_99 < 0.0
                            value_86 = value_100
                        if value_86:
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l1233_02930c609c_1.get()
                                value_102 = local_t2p_l1235_32a929953e_7
                                if value_102.tag != 3:
                                    raise PortableFault(1, None)
                                value_103 = value_102._read(0)
                                _stmt_stack[-1].append(value_103)
                                if value_103 is None:
                                    raise PortableFault(1, None)
                                value_104 = value_103.get()
                                _stmt_stack[-1].append(value_104)
                                value_105 = len(value_104.cells)
                                value_106 = int(value_105) & ((1 << 64) - 1)
                                value_107 = float(value_106)
                                value_108 = value_101 == value_107
                                if value_108:
                                    with _roots.heap.statement_context:
                                        value_109 = local_t2p_l1235_32a929953e_7
                                        if value_109.tag != 3:
                                            raise PortableFault(1, None)
                                        value_110 = value_109._read(0)
                                        _stmt_stack[-1].append(value_110)
                                        if value_110 is None:
                                            raise PortableFault(1, None)
                                        value_111 = value_110.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = local_t2p_l1234_31d2410eb2_2.get()
                                        _stmt_stack[-1].append(value_112)
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = value_111.capacity
                                        try:
                                            value_111.cells.append(_Cell(value_115))
                                            value_117 = len(value_111.cells)
                                            value_111.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                                            if value_111.capacity != value_116:
                                                value_111.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_118 = local_t2p_l1235_32a929953e_7
                                        if value_118.tag != 3:
                                            raise PortableFault(1, None)
                                        value_119 = value_118._read(1)
                                        _stmt_stack[-1].append(value_119)
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = value_120.capacity
                                        try:
                                            value_120.cells.append(_Cell(True))
                                            value_122 = len(value_120.cells)
                                            value_120.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                            if value_120.capacity != value_121:
                                                value_120.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_123 = None
                                        try:
                                            value_125 = local_t2p_l1235_32a929953e_7
                                            if value_125.tag != 3:
                                                raise PortableFault(1, None)
                                            value_126 = value_125._read(0)
                                            if value_126 is None:
                                                raise PortableFault(1, None)
                                            value_127 = value_126.get()
                                            value_124 = value_127
                                        except PortableFault as value_128:
                                            value_123 = value_128
                                            value_124 = None
                                        value_129 = local_t2p_l1233_02930c609c_1.get()
                                        value_130 = value_129
                                        if math.isnan(value_130):
                                            value_130 = 0
                                        elif math.isinf(value_130):
                                            value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                        else:
                                            value_130 = int(value_130)
                                        value_131 = int(value_130) & ((1 << 64) - 1)
                                        value_132 = local_t2p_l1234_31d2410eb2_2.get()
                                        if value_132 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_132.get()
                                        value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                                        value_135 = _storage._copy_722c8d56560652(value_134, False)
                                        if value_123 is not None:
                                            raise value_123
                                        if value_131 < 0 or value_131 >= len(value_124.cells):
                                            raise PortableFault(1, None)
                                        value_124.cells[value_131].value = _storage._store_722c8d56560652(value_124.cells[value_131].value, value_135)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_136 = None
                                        try:
                                            value_138 = local_t2p_l1235_32a929953e_7
                                            if value_138.tag != 3:
                                                raise PortableFault(1, None)
                                            value_139 = value_138._read(1)
                                            if value_139 is None:
                                                raise PortableFault(1, None)
                                            value_140 = value_139.get()
                                            value_137 = value_140
                                        except PortableFault as value_141:
                                            value_136 = value_141
                                            value_137 = None
                                        value_142 = local_t2p_l1233_02930c609c_1.get()
                                        value_143 = value_142
                                        if math.isnan(value_143):
                                            value_143 = 0
                                        elif math.isinf(value_143):
                                            value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                        else:
                                            value_143 = int(value_143)
                                        value_144 = int(value_143) & ((1 << 64) - 1)
                                        if value_136 is not None:
                                            raise value_136
                                        if value_144 < 0 or value_144 >= len(value_137.cells):
                                            raise PortableFault(1, None)
                                        value_137.cells[value_144].value = True
                                    finally:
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
                        else:
                            _stmt_stack.append([])
                            try:
                                value_145 = local_t2p_l1236_b2972e2f1a_29
                                if value_145:
                                    try:
                                        value_146 = None
                                        try:
                                            value_148 = local_t2p_l1235_32a929953e_7
                                            if value_148.tag != 3:
                                                raise PortableFault(1, None)
                                            value_149 = value_148._read(1)
                                            if value_149 is None:
                                                raise PortableFault(1, None)
                                            value_150 = value_149.get()
                                            value_147 = value_150
                                        except PortableFault as value_151:
                                            value_146 = value_151
                                            value_147 = None
                                        value_152 = local_t2p_l1233_02930c609c_1.get()
                                        value_153 = value_152
                                        if math.isnan(value_153):
                                            value_153 = 0
                                        elif math.isinf(value_153):
                                            value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                        else:
                                            value_153 = int(value_153)
                                        value_154 = int(value_153) & ((1 << 64) - 1)
                                        if value_146 is not None:
                                            raise value_146
                                        if value_154 < 0 or value_154 >= len(value_147.cells):
                                            raise PortableFault(1, None)
                                        value_147.cells[value_154].value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_155 = None
                                        try:
                                            value_157 = local_t2p_l1235_32a929953e_7
                                            if value_157.tag != 3:
                                                raise PortableFault(1, None)
                                            value_158 = value_157._read(0)
                                            _stmt_stack[-1].append(value_158)
                                            if value_158 is None:
                                                raise PortableFault(1, None)
                                            value_159 = value_158.get()
                                            _stmt_stack[-1].append(value_159)
                                            value_156 = value_159
                                        except PortableFault as value_160:
                                            value_155 = value_160
                                            value_156 = None
                                        value_161 = local_t2p_l1233_02930c609c_1.get()
                                        value_162 = value_161
                                        if math.isnan(value_162):
                                            value_162 = 0
                                        elif math.isinf(value_162):
                                            value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                        else:
                                            value_162 = int(value_162)
                                        value_163 = int(value_162) & ((1 << 64) - 1)
                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_164)
                                        state._heap.poll()
                                        if value_155 is not None:
                                            raise value_155
                                        if value_163 < 0 or value_163 >= len(value_156.cells):
                                            raise PortableFault(1, None)
                                        value_156.cells[value_163].value = _storage._store_722c8d56560652(value_156.cells[value_163].value, value_164)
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
                                value_165 = local_t2p_l1232_a20fc405fc_0.get()
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                with _roots.heap.scope_context:
                                    try:
                                        value_167 = local_t2p_l1233_02930c609c_1.get()
                                        local_t2p_l1239_e2d518f83b_167 = value_167
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_169 = local_t2p_l1239_e2d518f83b_167
                                    value_170 = value_169 == 0.0
                                    if value_170:
                                        value_171 = "0"
                                    else:
                                        value_172 = local_t2p_l1239_e2d518f83b_167
                                        value_173 = _roots.keep(_t2p_float_text(value_172, 64, "Decimal"))
                                        value_171 = value_173
                                    value_174 = _roots.keep(value_171)
                                value_175 = "" + value_174
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_166, value_176)
                                local_t2p_l1240_56958605a0_177 = value_177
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
                                value_179 = local_t2p_l1240_56958605a0_177
                                value_180 = value_179 < 0.0
                                if value_180:
                                    with _roots.heap.statement_context:
                                        value_181 = local_t2p_l1232_a20fc405fc_0.get()
                                        _stmt_stack[-1].append(value_181)
                                        if value_181 is None:
                                            raise PortableFault(1, None)
                                        value_182 = value_181.get()
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = (value_182._fields[3].get() if value_182._addressed & (1 << 3) else value_182._fields[3])
                                        _stmt_stack[-1].append(value_183)
                                        if value_183 is None:
                                            raise PortableFault(1, None)
                                        value_184 = value_183.get()
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = local_t2p_l1234_31d2410eb2_2.get()
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = value_184.capacity
                                        try:
                                            value_184.cells.append(_Cell(value_185))
                                            value_187 = len(value_184.cells)
                                            value_184.capacity = value_186 if value_187 <= value_186 else max(value_187, max(1, value_186 * 2))
                                            if value_184.capacity != value_186:
                                                value_184.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_188 = None
                                        try:
                                            value_190 = local_t2p_l1232_a20fc405fc_0.get()
                                            if value_190 is None:
                                                raise PortableFault(1, None)
                                            value_191 = value_190.get()
                                            value_192 = (value_191._fields[3].get() if value_191._addressed & (1 << 3) else value_191._fields[3])
                                            if value_192 is None:
                                                raise PortableFault(1, None)
                                            value_193 = value_192.get()
                                            value_189 = value_193
                                        except PortableFault as value_194:
                                            value_188 = value_194
                                            value_189 = None
                                        value_195 = local_t2p_l1240_56958605a0_177
                                        value_196 = value_195
                                        if math.isnan(value_196):
                                            value_196 = 0
                                        elif math.isinf(value_196):
                                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                        else:
                                            value_196 = int(value_196)
                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                        value_198 = local_t2p_l1234_31d2410eb2_2.get()
                                        if value_188 is not None:
                                            raise value_188
                                        if value_197 < 0 or value_197 >= len(value_189.cells):
                                            raise PortableFault(1, None)
                                        value_189.cells[value_197].value = value_198
                                    finally:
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
                                value_199 = None
                                try:
                                    value_201 = local_t2p_l1235_32a929953e_7
                                    if value_201.tag != 3:
                                        raise PortableFault(1, None)
                                    value_202 = value_201._read(2)
                                    if value_202 is None:
                                        raise PortableFault(1, None)
                                    value_203 = value_202.get()
                                    value_200 = value_203
                                except PortableFault as value_204:
                                    value_199 = value_204
                                    value_200 = None
                                if value_199 is not None:
                                    raise value_199
                                value_200._cell(1).value = False
                            finally:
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
                value_205 = local_t2p_l1233_02930c609c_1.get()
                value_206 = local_t2p_l1235_32a929953e_7
                if value_206.tag != 3:
                    raise PortableFault(1, None)
                value_207 = value_206._read(2)
                _stmt_stack[-1].append(value_207)
                if value_207 is None:
                    raise PortableFault(1, None)
                value_208 = value_207.get()
                _stmt_stack[-1].append(value_208)
                value_209 = (value_208._fields[0].get() if value_208._addressed & (1 << 0) else value_208._fields[0])
                value_210 = value_205 >= value_209
                if value_210:
                    try:
                        value_211 = None
                        try:
                            value_213 = local_t2p_l1235_32a929953e_7
                            if value_213.tag != 3:
                                raise PortableFault(1, None)
                            value_214 = value_213._read(2)
                            if value_214 is None:
                                raise PortableFault(1, None)
                            value_215 = value_214.get()
                            value_212 = value_215
                        except PortableFault as value_216:
                            value_211 = value_216
                            value_212 = None
                        value_217 = local_t2p_l1233_02930c609c_1.get()
                        value_218 = value_217 + 1.0
                        if value_211 is not None:
                            raise value_211
                        value_212._cell(0).value = value_218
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb = False
def fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, local_t2p_l1283_c52587626a_0, local_t2p_l1284_8eb395771a_1, local_t2p_l1285_349f76df3f_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb"
    global _linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb = True
    with state._heap.frame(state, (local_t2p_l1283_c52587626a_0, local_t2p_l1284_8eb395771a_1, local_t2p_l1285_349f76df3f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1283_c52587626a_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1285_349f76df3f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1286_6858a65314_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1286_6858a65314_8)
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
                value_10 = local_t2p_l1286_6858a65314_8
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 == 7
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1286_6858a65314_8
                        if value_13.tag != 7:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("length")
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1284_8eb395771a_1.get()
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, value_16, value_20, value_21, value_22, value_23)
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
                value_25 = local_t2p_l1286_6858a65314_8
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289 = False
def fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289(state, local_t2p_l1287_6c91ae2312_0, local_t2p_l1288_bb17b16ab2_1, local_t2p_l1289_4acf7b4858_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289"
    global _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__87dbf44289 = True
    with state._heap.frame(state, (local_t2p_l1287_6c91ae2312_0, local_t2p_l1288_bb17b16ab2_1, local_t2p_l1289_4acf7b4858_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1287_6c91ae2312_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1288_bb17b16ab2_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_functionPrototypeCall_684_c402c576cc), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, value_5, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1290_1f4f246d68_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1290_1f4f246d68_11)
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
                value_13 = local_t2p_l1290_1f4f246d68_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 7
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l1290_1f4f246d68_11
                            if value_18.tag != 7:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_17 = value_20
                        except PortableFault as value_21:
                            value_16 = value_21
                            value_17 = None
                        value_22 = local_t2p_l1287_6c91ae2312_0.get()
                        value_23 = value_22
                        value_24 = local_t2p_l1289_4acf7b4858_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1290_1f4f246d68_11
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = value_30.clone() if value_30 is not None else None
                                value_32 = _Cell(value_31)
                                value_33 = capture1.get()
                                value_34 = _storage._copy_722c8d56560652(value_33, True)
                                value_35 = _Cell(value_34)
                                return value_29(value_32, value_35)
                            return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_static_fn_69688____d3eced280f), (state, capture0, capture1,))
                        value_36 = _roots.keep(value_29(value_25, value_28))
                        value_37 = value_36
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (value_23, value_37,))
                        _stmt_stack[-1].append(value_38)
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(6).value = _storage._store_bd2038ed2e069f(value_17._cell(6).value, value_38)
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
                value_39 = local_t2p_l1290_1f4f246d68_11
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _roots.operands[0].append(value_40)
                return value_40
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

_linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2 = False
def fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, local_t2p_l1327_535037eea0_2):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2 = True
    with state._heap.frame(state, (local_t2p_l1325_1b71715160_0, local_t2p_l1326_d8536add1b_1, local_t2p_l1327_535037eea0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1325_1b71715160_0.get()
                value_9 = value_8
                value_10 = local_t2p_l1327_535037eea0_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(7, (value_9, value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_15,))
                _stmt_stack[-1].append(value_16)
                local_t2p_l1328_df27689e03_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1328_df27689e03_16)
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
                value_18 = local_t2p_l1328_df27689e03_16
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1325_1b71715160_0.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1326_d8536add1b_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_20, value_22, value_24)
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
                value_26 = local_t2p_l1328_df27689e03_16
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _roots.operands[0].append(value_27)
                return value_27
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

_linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e = False
def fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e(state, local_t2p_l1386_3afbee3b07_0, local_t2p_l1387_105cce1737_1, local_t2p_l1388_4c3a0f93fa_2, local_t2p_l1389_9c7da1fcaa_3):
    "Generated function: fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e"
    global _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_generatorIteratorBoundary_93d99b6b8e = True
    with state._heap.frame(state, (local_t2p_l1386_3afbee3b07_0, local_t2p_l1387_105cce1737_1, local_t2p_l1388_4c3a0f93fa_2, local_t2p_l1389_9c7da1fcaa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: source generator iterator execution is not translated yet")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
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

_linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce = False
def fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, local_t2p_l1473_33b15d7068_0, local_t2p_l1474_7692a397d6_1, local_t2p_l1475_3ec11760ae_2):
    "Generated function: fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce"
    global _linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce = True
    with state._heap.frame(state, (local_t2p_l1473_33b15d7068_0, local_t2p_l1474_7692a397d6_1, local_t2p_l1475_3ec11760ae_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1473_33b15d7068_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1474_7692a397d6_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1473_33b15d7068_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1474_7692a397d6_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1475_3ec11760ae_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d(state, value_10, value_13, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d = False
def fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d(state, local_t2p_l1476_18da7eec56_0, local_t2p_l1477_e6f7eae089_1, local_t2p_l1478_9de4f182bf_2, local_t2p_l1479_a540d97b25_3):
    "Generated function: fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d"
    global _linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallMember_91577____d48b081a7d = True
    with state._heap.frame(state, (local_t2p_l1476_18da7eec56_0, local_t2p_l1477_e6f7eae089_1, local_t2p_l1478_9de4f182bf_2, local_t2p_l1479_a540d97b25_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1476_18da7eec56_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_7)
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1478_9de4f182bf_2.get()
                        value_11 = value_10 + " is not a function"
                        value_12 = "" + value_11
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l1476_18da7eec56_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1477_e6f7eae089_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1479_a540d97b25_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_17, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8 = False
def fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8(state, local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1, local_t2p_l1539_13f4ece946_2, local_t2p_l1540_6320537a83_3, local_t2p_l1541_ba1e5be0e1_4, local_t2p_l1542_f50184dca6_5):
    "Generated function: fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8"
    global _linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_superConstructValue_98612_99a231c1e8 = True
    with state._heap.frame(state, (local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1, local_t2p_l1539_13f4ece946_2, local_t2p_l1540_6320537a83_3, local_t2p_l1541_ba1e5be0e1_4, local_t2p_l1542_f50184dca6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1537_806582c30e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_9)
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
                value_11 = local_t2p_l1540_6320537a83_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_13)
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
                value_15 = local_t2p_l1537_806582c30e_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_17)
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
            with _roots.heap.statement_context:
                value_19 = local_t2p_l1537_806582c30e_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 == 7
                if value_21:
                    with _roots.heap.scope_context:
                        try:
                            value_22 = local_t2p_l1537_806582c30e_0.get()
                            if value_22.tag != 7:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                            value_26 = _storage._copy_bd2038ed2e069f(value_25, False)
                            local_t2p_l1543_5841177602_26 = _roots.bind(_Cell(value_26))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l1543_5841177602_26.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _storage._read_tag_bd2038ed2e069f(value_28, _roots.operands[-1])
                            value_30 = value_29 == 11
                            if value_30:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l1543_5841177602_26.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31.tag != 11:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(1)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l1539_13f4ece946_2.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l1541_ba1e5be0e1_4.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                                        _stmt_stack[-1].append(value_37)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_32.invoke(value_34, value_35, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l1544_fd520a9449_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l1544_fd520a9449_38)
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
                                        value_40 = local_t2p_l1544_fd520a9449_38
                                        value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                                        value_42 = value_41 == 7
                                        if value_42:
                                            value_44 = local_t2p_l1544_fd520a9449_38
                                            value_45 = _storage._copy_722c8d56560652(value_44, False)
                                            _stmt_stack[-1].append(value_45)
                                            value_43 = value_45
                                        else:
                                            value_46 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _storage._copy_722c8d56560652(value_46, False)
                                            _stmt_stack[-1].append(value_47)
                                            value_43 = value_47
                                        _roots.operands[0].append(value_43)
                                        return value_43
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
                            value_48 = local_t2p_l1543_5841177602_26.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _storage._read_tag_bd2038ed2e069f(value_48, _roots.operands[-1])
                            value_50 = value_49 == 10
                            if value_50:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_51 = local_t2p_l1543_5841177602_26.get()
                                        _stmt_stack[-1].append(value_51)
                                        if value_51.tag != 10:
                                            raise PortableFault(1, None)
                                        value_52 = value_51._read(2)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._copy_722c8d56560652(value_53, False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l1539_13f4ece946_2.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_52.invoke(value_54, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l1545_5900c977cb_56 = value_56
                                        _roots.scopes[-1].append(local_t2p_l1545_5900c977cb_56)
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
                                        value_58 = local_t2p_l1545_5900c977cb_56
                                        value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                                        value_60 = value_59 == 7
                                        if value_60:
                                            value_62 = local_t2p_l1545_5900c977cb_56
                                            value_63 = _storage._copy_722c8d56560652(value_62, False)
                                            _stmt_stack[-1].append(value_63)
                                            value_61 = value_63
                                        else:
                                            value_64 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _storage._copy_722c8d56560652(value_64, False)
                                            _stmt_stack[-1].append(value_65)
                                            value_61 = value_65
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
                        with _roots.heap.statement_context:
                            value_66 = local_t2p_l1543_5841177602_26.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _storage._read_tag_bd2038ed2e069f(value_66, _roots.operands[-1])
                            value_68 = value_67 == 5
                            if value_68:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l1543_5841177602_26.get()
                                        _stmt_stack[-1].append(value_69)
                                        if value_69.tag != 5:
                                            raise PortableFault(1, None)
                                        value_70 = value_69._read(2)
                                        value_71 = not (value_70)
                                        if value_71:
                                            def value_72():
                                                with _roots.heap.statement_context:
                                                    value_73 = local_t2p_l1543_5841177602_26.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    if value_73.tag != 5:
                                                        raise PortableFault(1, None)
                                                    value_74 = value_73._read(0)
                                                    value_75 = "Super constructor " + value_74
                                                    value_76 = value_75 + " of anonymous class is not a constructor"
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                _stmt_stack.append([])
                                                try:
                                                    value_79 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                                    _stmt_stack[-1].append(value_80)
                                                    _roots.operands[0].append(value_80)
                                                    return (value_80,)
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
                                            _forwarded = value_72()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_81 = local_t2p_l1542_f50184dca6_5.get()
                                        value_82 = not (value_81)
                                        value_83 = value_82
                                        if value_82:
                                            value_84 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _storage._read_tag_722c8d56560652(value_84, _roots.operands[-1])
                                            value_86 = value_85 != 7
                                            value_87 = value_86
                                            if not value_86:
                                                value_88 = local_t2p_l1540_6320537a83_3.get()
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = _storage._read_tag_722c8d56560652(value_88, _roots.operands[-1])
                                                value_90 = value_89 != 7
                                                value_87 = value_90
                                            value_91 = value_87
                                            if not value_87:
                                                value_92 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                                _stmt_stack[-1].append(value_92)
                                                if value_92.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_93 = value_92._read(0)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l1540_6320537a83_3.get()
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _storage._copy_722c8d56560652(value_97, False)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell("prototype")
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_96, value_102)
                                                value_104 = not (value_103)
                                                value_91 = value_104
                                            value_83 = value_91
                                        if value_83:
                                            def value_105():
                                                _stmt_stack.append([])
                                                try:
                                                    value_106 = _Cell("t2p: source function super construction under a further subclass needs its original newTarget")
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    _roots.operands[0].append(value_107)
                                                    return (value_107,)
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
                                            _forwarded = value_105()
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
                                        value_108 = local_t2p_l1543_5841177602_26.get()
                                        _stmt_stack[-1].append(value_108)
                                        if value_108.tag != 5:
                                            raise PortableFault(1, None)
                                        value_109 = value_108._read(1)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = local_t2p_l1537_806582c30e_0.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = local_t2p_l1541_ba1e5be0e1_4.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = local_t2p_l1539_13f4ece946_2.get()
                                        _stmt_stack[-1].append(value_116)
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_109.invoke(value_111, value_113, value_115, value_116)
                                        _stmt_stack[-1].append(value_117)
                                        local_t2p_l1546_4e29da307b_117 = value_117
                                        _roots.scopes[-1].append(local_t2p_l1546_4e29da307b_117)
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
                                        value_119 = local_t2p_l1546_4e29da307b_117
                                        value_120 = _storage._read_tag_722c8d56560652(value_119, _roots.operands[-1])
                                        value_121 = value_120 == 7
                                        if value_121:
                                            value_123 = local_t2p_l1546_4e29da307b_117
                                            value_124 = _storage._copy_722c8d56560652(value_123, False)
                                            _stmt_stack[-1].append(value_124)
                                            value_122 = value_124
                                        else:
                                            value_125 = local_t2p_l1538_ad9b9c5e2f_1.get()
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = _storage._copy_722c8d56560652(value_125, False)
                                            _stmt_stack[-1].append(value_126)
                                            value_122 = value_126
                                        _roots.operands[0].append(value_122)
                                        return value_122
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
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l1543_5841177602_26.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = _storage._read_tag_bd2038ed2e069f(value_127, _roots.operands[-1])
                            value_129 = value_128 == 6
                            if value_129:
                                _stmt_stack.append([])
                                try:
                                    value_130 = _Cell("t2p: function super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    _roots.operands[0].append(value_131)
                                    return value_131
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
                            value_132 = _Cell("t2p: this superclass needs its original construct/newTarget protocol")
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            _roots.operands[0].append(value_133)
                            return value_133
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
            _stmt_stack.append([])
            try:
                value_134 = _Cell("t2p: nonconstructible superclass invocation needs its original diagnostic")
                _stmt_stack[-1].append(value_134)
                value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_134)
                _stmt_stack[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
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

_linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf = False
def fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf"
    global _linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf = True
    with state._heap.frame(state, (local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1550_3ce6083f5f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Right-hand side of 'instanceof' is not an object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_6)
                        _stmt_stack[-1].append(value_7)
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
                        return False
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
                value_8 = local_t2p_l1550_3ce6083f5f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("hasInstance")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1551_ca47dee3aa_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1551_ca47dee3aa_14)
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
                value_16 = local_t2p_l1551_ca47dee3aa_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 != 0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l1551_ca47dee3aa_14
                    value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                    value_22 = value_21 != 1
                    value_19 = value_22
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1551_ca47dee3aa_14
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_25)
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
                        value_27 = local_t2p_l1551_ca47dee3aa_14
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l1550_3ce6083f5f_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        with _roots.heap.scope_context:
                            try:
                                value_33 = local_t2p_l1549_3e30524fd5_0.get()
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                value_35 = _Cell(value_34)
                                value_36 = _Vector([value_35], 1)
                                local_t2p_l1552_aea2c7e525_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l1552_aea2c7e525_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_29, value_32, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42)
                        return value_43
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
                value_44 = local_t2p_l1549_3e30524fd5_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1550_3ce6083f5f_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_232313f05355.fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91(state, value_46, value_49)
                return value_50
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

_linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c = False
def fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state):
    "Generated function: fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c"
    global _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("SuppressedError")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(3.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_112249____155000cc8d), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructSuppressedError__eee3163e07), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l1632_02766829db_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1632_02766829db_12)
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
                            value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("prototype")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_18, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l1633_6d1d37446e_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l1633_6d1d37446e_21)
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
                            value_23 = local_t2p_l1633_6d1d37446e_21
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("constructor")
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1632_02766829db_12
                            value_27 = _storage._copy_722c8d56560652(value_26, False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(True)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_24, value_25, value_28, value_29, value_30, value_31)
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
                            value_33 = local_t2p_l1633_6d1d37446e_21
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("name")
                            _stmt_stack[-1].append(value_35)
                            value_36 = "SuppressedError"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            _stmt_stack[-1].append(value_37)
                            state._heap.poll()
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_34, value_35, value_38, value_39, value_40, value_41)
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
                            value_43 = local_t2p_l1633_6d1d37446e_21
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("message")
                            _stmt_stack[-1].append(value_45)
                            value_46 = ""
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                            _stmt_stack[-1].append(value_47)
                            state._heap.poll()
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(True)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_44, value_45, value_48, value_49, value_50, value_51)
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
                            value_53 = local_t2p_l1632_02766829db_12
                            value_54 = _storage._read_tag_722c8d56560652(value_53, _roots.operands[-1])
                            value_55 = value_54 == 7
                            if value_55:
                                _stmt_stack.append([])
                                try:
                                    value_56 = None
                                    try:
                                        value_58 = local_t2p_l1632_02766829db_12
                                        if value_58.tag != 7:
                                            raise PortableFault(1, None)
                                        value_59 = value_58._read(0)
                                        _stmt_stack[-1].append(value_59)
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_57 = value_60
                                    except PortableFault as value_61:
                                        value_56 = value_61
                                        value_57 = None
                                    value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                    _stmt_stack[-1].append(value_62)
                                    if value_56 is not None:
                                        raise value_56
                                    value_57._cell(0).value = _storage._store_722c8d56560652(value_57._cell(0).value, value_62)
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
                                    value_63 = local_t2p_l1632_02766829db_12
                                    if value_63.tag != 7:
                                        raise PortableFault(1, None)
                                    value_64 = value_63._read(0)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l1633_6d1d37446e_21
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(False)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_65, value_66, value_70, value_71, value_72, value_73)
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
                            value_75 = local_t2p_l1632_02766829db_12
                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                            state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24.value, value_76)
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
                value_77 = state.global_t2p_rt_core_ts_suppressedErrorConstructo_843d9daa24.get()
                value_78 = _storage._copy_722c8d56560652(value_77, False)
                _roots.operands[0].append(value_78)
                return value_78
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

_linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521 = False
def fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, local_t2p_l1763_196a0fa073_0):
    "Generated function: fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521"
    global _linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521 = True
    with state._heap.frame(state, (local_t2p_l1763_196a0fa073_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1763_196a0fa073_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1763_196a0fa073_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                    value_11 = value_10 == 1
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1763_196a0fa073_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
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
                value_16 = local_t2p_l1763_196a0fa073_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1764_761977bbe0_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1764_761977bbe0_20)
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
                        value_22 = _Vector([], 0)
                        local_t2p_l1765_66a86edfd2_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l1765_66a86edfd2_22)
                    value_25 = value_24
                local_t2p_l1766_b803a03842_25 = _roots.bind(_Cell(value_25))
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
                    local_t2p_l1767_da81caf929_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l1767_da81caf929_26
                            value_29 = local_t2p_l1764_761977bbe0_20
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_28 < value_33
                            value_35 = value_34
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l1766_b803a03842_25.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l1764_761977bbe0_20
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l1767_da81caf929_26
                                value_41 = value_40
                                if math.isnan(value_41):
                                    value_41 = 0
                                elif math.isinf(value_41):
                                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                else:
                                    value_41 = int(value_41)
                                value_42 = int(value_41) & ((1 << 64) - 1)
                                if value_42 < 0 or value_42 >= len(value_39.cells):
                                    raise PortableFault(1, None)
                                value_43 = value_39.cells[value_42].get()
                                value_44 = value_43
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                state._heap.poll()
                                value_46 = value_37.capacity
                                try:
                                    value_37.cells.append(_Cell(value_45))
                                    value_47 = len(value_37.cells)
                                    value_37.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                                    if value_37.capacity != value_46:
                                        value_37.owner = object()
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
                                value_48 = local_t2p_l1767_da81caf929_26
                                value_49 = value_48 + 1.0
                                local_t2p_l1767_da81caf929_26 = value_49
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
            with _roots.heap.statement_context:
                value_50 = local_t2p_l1763_196a0fa073_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                value_52 = value_51 == 7
                if value_52:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l1768_42c9df9c34_52 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_54 = local_t2p_l1768_42c9df9c34_52
                                    value_55 = local_t2p_l1763_196a0fa073_0.get()
                                    if value_55.tag != 7:
                                        raise PortableFault(1, None)
                                    value_56 = value_55._read(0)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    value_60 = len(value_59.cells)
                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                    value_62 = float(value_61)
                                    value_63 = value_54 < value_62
                                    value_64 = value_63
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_64:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_65 = local_t2p_l1763_196a0fa073_0.get()
                                            if value_65.tag != 7:
                                                raise PortableFault(1, None)
                                            value_66 = value_65._read(0)
                                            if value_66 is None:
                                                raise PortableFault(1, None)
                                            value_67 = value_66.get()
                                            value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                                            if value_68 is None:
                                                raise PortableFault(1, None)
                                            value_69 = value_68.get()
                                            value_70 = local_t2p_l1768_42c9df9c34_52
                                            value_71 = value_70
                                            if math.isnan(value_71):
                                                value_71 = 0
                                            elif math.isinf(value_71):
                                                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                            else:
                                                value_71 = int(value_71)
                                            value_72 = int(value_71) & ((1 << 64) - 1)
                                            if value_72 < 0 or value_72 >= len(value_69.cells):
                                                raise PortableFault(1, None)
                                            value_73 = value_69.cells[value_72].get()
                                            if value_73 is None:
                                                raise PortableFault(1, None)
                                            value_74 = value_73.get()
                                            value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                                            local_t2p_l1769_49d1eccc2f_76 = _roots.bind(_Cell(value_76))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_78 = local_t2p_l1769_49d1eccc2f_76.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _storage._read_tag_722c8d56560652(value_78, _roots.operands[-1])
                                            value_80 = value_79 == 6
                                            if value_80:
                                                def value_81():
                                                    nonlocal local_t2p_l1768_42c9df9c34_52
                                                    with _roots.heap.statement_context:
                                                        value_82 = local_t2p_l1766_b803a03842_25.get()
                                                        _stmt_stack[-1].append(value_82)
                                                        if value_82 is None:
                                                            raise PortableFault(1, None)
                                                        value_83 = value_82.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = local_t2p_l1769_49d1eccc2f_76.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = value_83.capacity
                                                        try:
                                                            value_83.cells.append(_Cell(value_85))
                                                            value_87 = len(value_83.cells)
                                                            value_83.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                                            if value_83.capacity != value_86:
                                                                value_83.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_81()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_88 = local_t2p_l1768_42c9df9c34_52
                                        value_89 = value_88 + 1.0
                                        local_t2p_l1768_42c9df9c34_52 = value_89
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_90 = local_t2p_l1766_b803a03842_25.get()
                _roots.operands[0].append(value_90)
                return value_90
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

_linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7 = False
def fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7(state, local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1):
    "Generated function: fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7"
    global _linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_booleanToString_135994____776aaa24f7 = True
    with state._heap.frame(state, (local_t2p_l1806_b3808705ac_0, local_t2p_l1807_3763327257_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1806_b3808705ac_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toString")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1808_8d3b704df6_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1808_8d3b704df6_7)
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
                value_9 = local_t2p_l1808_8d3b704df6_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 2
                if value_11:
                    value_13 = local_t2p_l1808_8d3b704df6_7
                    if value_13.tag != 2:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    if value_14:
                        value_15 = "true"
                    else:
                        value_15 = "false"
                    value_16 = value_15
                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                    _stmt_stack[-1].append(value_17)
                    state._heap.poll()
                    value_12 = value_17
                else:
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_18)
                    state._heap.poll()
                    value_12 = value_18
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178 = False
def fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, local_t2p_l1815_54b1aa7ace_0, local_t2p_l1816_4de8ee08d1_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178"
    global _linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178 = True
    with state._heap.frame(state, (local_t2p_l1815_54b1aa7ace_0, local_t2p_l1816_4de8ee08d1_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _key_comparison.zero(local_t2p_l1815_54b1aa7ace_0, local_t2p_l1816_4de8ee08d1_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1815_54b1aa7ace_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l1816_4de8ee08d1_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 3
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l1815_54b1aa7ace_0.get()
                        if value_10.tag != 3:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = local_t2p_l1816_4de8ee08d1_1.get()
                        if value_12.tag != 3:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        value_14 = value_11 == value_13
                        value_15 = value_14
                        if not value_14:
                            value_16 = local_t2p_l1815_54b1aa7ace_0.get()
                            if value_16.tag != 3:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            value_18 = local_t2p_l1815_54b1aa7ace_0.get()
                            if value_18.tag != 3:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            value_20 = value_17 != value_19
                            value_21 = value_20
                            if value_20:
                                value_22 = local_t2p_l1816_4de8ee08d1_1.get()
                                if value_22.tag != 3:
                                    raise PortableFault(1, None)
                                value_23 = value_22._read(0)
                                value_24 = local_t2p_l1816_4de8ee08d1_1.get()
                                if value_24.tag != 3:
                                    raise PortableFault(1, None)
                                value_25 = value_24._read(0)
                                value_26 = value_23 != value_25
                                value_21 = value_26
                            value_15 = value_21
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
                value_27 = local_t2p_l1815_54b1aa7ace_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1816_4de8ee08d1_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_29, value_32)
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

_linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a = False
def fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a(state, local_t2p_l1848_9e43fe2c72_0):
    "Generated function: fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a"
    global _linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a, unit_4d89f1d7a209, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringToBigInt_141071____044498189a = True
    with state._heap.frame(state, (local_t2p_l1848_9e43fe2c72_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1848_9e43fe2c72_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1849_0bfb7e6490_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1849_0bfb7e6490_5)
                    value_8 = value_7
                local_t2p_l1850_2aec6ece6e_8 = _roots.bind(_Cell(value_8))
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
                local_t2p_l1851_a3abf82a2e_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l1850_2aec6ece6e_8.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l1852_16a853ecf2_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1851_a3abf82a2e_9
                        value_18 = local_t2p_l1852_16a853ecf2_15
                        value_19 = value_17 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l1850_2aec6ece6e_8.get()
                            _stmt_stack[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l1851_a3abf82a2e_9
                            value_24 = value_23
                            if math.isnan(value_24):
                                value_24 = 0
                            elif math.isinf(value_24):
                                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                            else:
                                value_24 = int(value_24)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            if value_25 < 0 or value_25 >= len(value_22.cells):
                                raise PortableFault(1, None)
                            value_26 = value_22.cells[value_25].get()
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_27)
                            value_20 = value_28
                        value_29 = value_20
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
                    if not value_29:
                        break
                    try:
                        try:
                            value_30 = local_t2p_l1851_a3abf82a2e_9
                            value_31 = value_30 + 1.0
                            local_t2p_l1851_a3abf82a2e_9 = value_31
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
                while True:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l1852_16a853ecf2_15
                        value_33 = local_t2p_l1851_a3abf82a2e_9
                        value_34 = value_32 > value_33
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l1850_2aec6ece6e_8.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l1852_16a853ecf2_15
                            value_39 = value_38 - 1.0
                            value_40 = value_39
                            if math.isnan(value_40):
                                value_40 = 0
                            elif math.isinf(value_40):
                                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                            else:
                                value_40 = int(value_40)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            if value_41 < 0 or value_41 >= len(value_37.cells):
                                raise PortableFault(1, None)
                            value_42 = value_37.cells[value_41].get()
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_43)
                            value_35 = value_44
                        value_45 = value_35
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
                    if not value_45:
                        break
                    try:
                        try:
                            value_46 = local_t2p_l1852_16a853ecf2_15
                            value_47 = value_46 - 1.0
                            local_t2p_l1852_16a853ecf2_15 = value_47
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
                value_48 = local_t2p_l1851_a3abf82a2e_9
                value_49 = local_t2p_l1852_16a853ecf2_15
                value_50 = value_48 == value_49
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = _Cell(False)
                        _stmt_stack[-1].append(value_51)
                        with _roots.heap.scope_context:
                            try:
                                value_52 = _Cell(0.0)
                                value_53 = _Vector([value_52], 1)
                                local_t2p_l1853_8f5ffdd6e7_53 = _roots.bind(_Cell(value_53))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l1853_8f5ffdd6e7_53)
                            value_56 = value_55
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_51, value_57)
                        _stmt_stack[-1].append(value_58)
                        _roots.operands[0].append(value_58)
                        return value_58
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
                local_t2p_l1854_9627dafb4c_58 = 10.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1855_109a78123b_59 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_61 = local_t2p_l1852_16a853ecf2_15
                value_62 = local_t2p_l1851_a3abf82a2e_9
                value_63 = value_61 - value_62
                value_64 = value_63 > 2.0
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l1850_2aec6ece6e_8.get()
                    _stmt_stack[-1].append(value_66)
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1851_a3abf82a2e_9
                    value_69 = value_68
                    if math.isnan(value_69):
                        value_69 = 0
                    elif math.isinf(value_69):
                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                    else:
                        value_69 = int(value_69)
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    if value_70 < 0 or value_70 >= len(value_67.cells):
                        raise PortableFault(1, None)
                    value_71 = value_67.cells[value_70].get()
                    value_72 = value_71 == 48.0
                    value_65 = value_72
                value_73 = value_65
                if value_65:
                    value_74 = local_t2p_l1850_2aec6ece6e_8.get()
                    _stmt_stack[-1].append(value_74)
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1851_a3abf82a2e_9
                    value_77 = value_76 + 1.0
                    value_78 = value_77
                    if math.isnan(value_78):
                        value_78 = 0
                    elif math.isinf(value_78):
                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                    else:
                        value_78 = int(value_78)
                    value_79 = int(value_78) & ((1 << 64) - 1)
                    if value_79 < 0 or value_79 >= len(value_75.cells):
                        raise PortableFault(1, None)
                    value_80 = value_75.cells[value_79].get()
                    value_81 = value_80 == 120.0
                    value_82 = value_81
                    if not value_81:
                        value_83 = local_t2p_l1850_2aec6ece6e_8.get()
                        _stmt_stack[-1].append(value_83)
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l1851_a3abf82a2e_9
                        value_86 = value_85 + 1.0
                        value_87 = value_86
                        if math.isnan(value_87):
                            value_87 = 0
                        elif math.isinf(value_87):
                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                        else:
                            value_87 = int(value_87)
                        value_88 = int(value_87) & ((1 << 64) - 1)
                        if value_88 < 0 or value_88 >= len(value_84.cells):
                            raise PortableFault(1, None)
                        value_89 = value_84.cells[value_88].get()
                        value_90 = value_89 == 88.0
                        value_82 = value_90
                    value_73 = value_82
                if value_73:
                    try:
                        local_t2p_l1854_9627dafb4c_58 = 16.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_91 = local_t2p_l1851_a3abf82a2e_9
                        value_92 = value_91 + 2.0
                        local_t2p_l1851_a3abf82a2e_9 = value_92
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_93 = local_t2p_l1852_16a853ecf2_15
                        value_94 = local_t2p_l1851_a3abf82a2e_9
                        value_95 = value_93 - value_94
                        value_96 = value_95 > 2.0
                        value_97 = value_96
                        if value_96:
                            value_98 = local_t2p_l1850_2aec6ece6e_8.get()
                            _stmt_stack[-1].append(value_98)
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l1851_a3abf82a2e_9
                            value_101 = value_100
                            if math.isnan(value_101):
                                value_101 = 0
                            elif math.isinf(value_101):
                                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                            else:
                                value_101 = int(value_101)
                            value_102 = int(value_101) & ((1 << 64) - 1)
                            if value_102 < 0 or value_102 >= len(value_99.cells):
                                raise PortableFault(1, None)
                            value_103 = value_99.cells[value_102].get()
                            value_104 = value_103 == 48.0
                            value_97 = value_104
                        value_105 = value_97
                        if value_97:
                            value_106 = local_t2p_l1850_2aec6ece6e_8.get()
                            _stmt_stack[-1].append(value_106)
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l1851_a3abf82a2e_9
                            value_109 = value_108 + 1.0
                            value_110 = value_109
                            if math.isnan(value_110):
                                value_110 = 0
                            elif math.isinf(value_110):
                                value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                            else:
                                value_110 = int(value_110)
                            value_111 = int(value_110) & ((1 << 64) - 1)
                            if value_111 < 0 or value_111 >= len(value_107.cells):
                                raise PortableFault(1, None)
                            value_112 = value_107.cells[value_111].get()
                            value_113 = value_112 == 111.0
                            value_114 = value_113
                            if not value_113:
                                value_115 = local_t2p_l1850_2aec6ece6e_8.get()
                                _stmt_stack[-1].append(value_115)
                                if value_115 is None:
                                    raise PortableFault(1, None)
                                value_116 = value_115.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l1851_a3abf82a2e_9
                                value_118 = value_117 + 1.0
                                value_119 = value_118
                                if math.isnan(value_119):
                                    value_119 = 0
                                elif math.isinf(value_119):
                                    value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                else:
                                    value_119 = int(value_119)
                                value_120 = int(value_119) & ((1 << 64) - 1)
                                if value_120 < 0 or value_120 >= len(value_116.cells):
                                    raise PortableFault(1, None)
                                value_121 = value_116.cells[value_120].get()
                                value_122 = value_121 == 79.0
                                value_114 = value_122
                            value_105 = value_114
                        if value_105:
                            try:
                                local_t2p_l1854_9627dafb4c_58 = 8.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_123 = local_t2p_l1851_a3abf82a2e_9
                                value_124 = value_123 + 2.0
                                local_t2p_l1851_a3abf82a2e_9 = value_124
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_125 = local_t2p_l1852_16a853ecf2_15
                                value_126 = local_t2p_l1851_a3abf82a2e_9
                                value_127 = value_125 - value_126
                                value_128 = value_127 > 2.0
                                value_129 = value_128
                                if value_128:
                                    value_130 = local_t2p_l1850_2aec6ece6e_8.get()
                                    _stmt_stack[-1].append(value_130)
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l1851_a3abf82a2e_9
                                    value_133 = value_132
                                    if math.isnan(value_133):
                                        value_133 = 0
                                    elif math.isinf(value_133):
                                        value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                    else:
                                        value_133 = int(value_133)
                                    value_134 = int(value_133) & ((1 << 64) - 1)
                                    if value_134 < 0 or value_134 >= len(value_131.cells):
                                        raise PortableFault(1, None)
                                    value_135 = value_131.cells[value_134].get()
                                    value_136 = value_135 == 48.0
                                    value_129 = value_136
                                value_137 = value_129
                                if value_129:
                                    value_138 = local_t2p_l1850_2aec6ece6e_8.get()
                                    _stmt_stack[-1].append(value_138)
                                    if value_138 is None:
                                        raise PortableFault(1, None)
                                    value_139 = value_138.get()
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = local_t2p_l1851_a3abf82a2e_9
                                    value_141 = value_140 + 1.0
                                    value_142 = value_141
                                    if math.isnan(value_142):
                                        value_142 = 0
                                    elif math.isinf(value_142):
                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                    else:
                                        value_142 = int(value_142)
                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                    if value_143 < 0 or value_143 >= len(value_139.cells):
                                        raise PortableFault(1, None)
                                    value_144 = value_139.cells[value_143].get()
                                    value_145 = value_144 == 98.0
                                    value_146 = value_145
                                    if not value_145:
                                        value_147 = local_t2p_l1850_2aec6ece6e_8.get()
                                        _stmt_stack[-1].append(value_147)
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l1851_a3abf82a2e_9
                                        value_150 = value_149 + 1.0
                                        value_151 = value_150
                                        if math.isnan(value_151):
                                            value_151 = 0
                                        elif math.isinf(value_151):
                                            value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                        else:
                                            value_151 = int(value_151)
                                        value_152 = int(value_151) & ((1 << 64) - 1)
                                        if value_152 < 0 or value_152 >= len(value_148.cells):
                                            raise PortableFault(1, None)
                                        value_153 = value_148.cells[value_152].get()
                                        value_154 = value_153 == 66.0
                                        value_146 = value_154
                                    value_137 = value_146
                                if value_137:
                                    try:
                                        local_t2p_l1854_9627dafb4c_58 = 2.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_155 = local_t2p_l1851_a3abf82a2e_9
                                        value_156 = value_155 + 2.0
                                        local_t2p_l1851_a3abf82a2e_9 = value_156
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_157 = local_t2p_l1850_2aec6ece6e_8.get()
                                        _stmt_stack[-1].append(value_157)
                                        if value_157 is None:
                                            raise PortableFault(1, None)
                                        value_158 = value_157.get()
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l1851_a3abf82a2e_9
                                        value_160 = value_159
                                        if math.isnan(value_160):
                                            value_160 = 0
                                        elif math.isinf(value_160):
                                            value_160 = ((1 << 64) - 1) if value_160 > 0 else 0
                                        else:
                                            value_160 = int(value_160)
                                        value_161 = int(value_160) & ((1 << 64) - 1)
                                        if value_161 < 0 or value_161 >= len(value_158.cells):
                                            raise PortableFault(1, None)
                                        value_162 = value_158.cells[value_161].get()
                                        value_163 = value_162 == 43.0
                                        value_164 = value_163
                                        if not value_163:
                                            value_165 = local_t2p_l1850_2aec6ece6e_8.get()
                                            _stmt_stack[-1].append(value_165)
                                            if value_165 is None:
                                                raise PortableFault(1, None)
                                            value_166 = value_165.get()
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = local_t2p_l1851_a3abf82a2e_9
                                            value_168 = value_167
                                            if math.isnan(value_168):
                                                value_168 = 0
                                            elif math.isinf(value_168):
                                                value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                                            else:
                                                value_168 = int(value_168)
                                            value_169 = int(value_168) & ((1 << 64) - 1)
                                            if value_169 < 0 or value_169 >= len(value_166.cells):
                                                raise PortableFault(1, None)
                                            value_170 = value_166.cells[value_169].get()
                                            value_171 = value_170 == 45.0
                                            value_164 = value_171
                                        if value_164:
                                            def value_172():
                                                nonlocal local_t2p_l1851_a3abf82a2e_9, local_t2p_l1852_16a853ecf2_15, local_t2p_l1854_9627dafb4c_58, local_t2p_l1855_109a78123b_59
                                                try:
                                                    value_173 = local_t2p_l1850_2aec6ece6e_8.get()
                                                    if value_173 is None:
                                                        raise PortableFault(1, None)
                                                    value_174 = value_173.get()
                                                    value_175 = local_t2p_l1851_a3abf82a2e_9
                                                    value_176 = value_175
                                                    if math.isnan(value_176):
                                                        value_176 = 0
                                                    elif math.isinf(value_176):
                                                        value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                                                    else:
                                                        value_176 = int(value_176)
                                                    value_177 = int(value_176) & ((1 << 64) - 1)
                                                    if value_177 < 0 or value_177 >= len(value_174.cells):
                                                        raise PortableFault(1, None)
                                                    value_178 = value_174.cells[value_177].get()
                                                    value_179 = value_178 == 45.0
                                                    local_t2p_l1855_109a78123b_59 = value_179
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_180 = local_t2p_l1851_a3abf82a2e_9
                                                    value_181 = value_180 + 1.0
                                                    local_t2p_l1851_a3abf82a2e_9 = value_181
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_182 = local_t2p_l1851_a3abf82a2e_9
                                                    value_183 = local_t2p_l1852_16a853ecf2_15
                                                    value_184 = value_182 == value_183
                                                    if value_184:
                                                        with _roots.heap.statement_context:
                                                            value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_185)
                                                            state._heap.poll()
                                                            _roots.operands[0].append(value_185)
                                                            return (value_185,)
                                                    else:
                                                        pass
                                            _forwarded = value_172()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_186 = _Cell(0.0)
                        value_187 = _Vector([value_186], 1)
                        local_t2p_l1856_7b4f91d086_187 = _roots.bind(_Cell(value_187))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = _roots.keep(local_t2p_l1856_7b4f91d086_187)
                    value_190 = value_189
                local_t2p_l1857_e754516cbe_190 = _roots.bind(_Cell(value_190))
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
                    value_192 = local_t2p_l1851_a3abf82a2e_9
                    local_t2p_l1858_9f52d502c9_192 = value_192
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_194 = local_t2p_l1858_9f52d502c9_192
                            value_195 = local_t2p_l1852_16a853ecf2_15
                            value_196 = value_194 < value_195
                            value_197 = value_196
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_197:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l1850_2aec6ece6e_8.get()
                                _stmt_stack[-1].append(value_198)
                                if value_198 is None:
                                    raise PortableFault(1, None)
                                value_199 = value_198.get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = local_t2p_l1858_9f52d502c9_192
                                value_201 = value_200
                                if math.isnan(value_201):
                                    value_201 = 0
                                elif math.isinf(value_201):
                                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                else:
                                    value_201 = int(value_201)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                if value_202 < 0 or value_202 >= len(value_199.cells):
                                    raise PortableFault(1, None)
                                value_203 = value_199.cells[value_202].get()
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l1854_9627dafb4c_58
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_204, value_206)
                                local_t2p_l1859_4515f94886_207 = value_207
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
                                value_209 = local_t2p_l1859_4515f94886_207
                                value_210 = value_209 < 0.0
                                if value_210:
                                    with _roots.heap.statement_context:
                                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_211)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_211)
                                        return value_211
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
                                value_212 = local_t2p_l1857_e754516cbe_190.get()
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = local_t2p_l1854_9627dafb4c_58
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = local_t2p_l1859_4515f94886_207
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_digitsMultiplyAdd_140353__87f54dd02f(state, value_213, value_215, value_217)
                                _stmt_stack[-1].append(value_218)
                                local_t2p_l1857_e754516cbe_190.value = value_218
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
                                value_219 = local_t2p_l1858_9f52d502c9_192
                                value_220 = value_219 + 1.0
                                local_t2p_l1858_9f52d502c9_192 = value_220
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
                value_221 = local_t2p_l1855_109a78123b_59
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = local_t2p_l1857_e754516cbe_190.get()
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_222, value_224)
                _stmt_stack[-1].append(value_225)
                _roots.operands[0].append(value_225)
                return value_225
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

_linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a = False
def fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a(state, local_t2p_l2194_af407fae4f_0, local_t2p_l2195_c3c4fc91dd_1):
    "Generated function: fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a"
    global _linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a = True
    with state._heap.frame(state, (local_t2p_l2194_af407fae4f_0, local_t2p_l2195_c3c4fc91dd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2194_af407fae4f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("concat")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2196_3c6419624f_7 = _roots.bind(_Cell(value_7))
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2197_874d0bf6f4_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l2197_874d0bf6f4_8
                            value_11 = local_t2p_l2195_c3c4fc91dd_1.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l2195_c3c4fc91dd_1.get()
                                    _stmt_stack[-1].append(value_18)
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l2197_874d0bf6f4_8
                                    value_21 = value_20
                                    if math.isnan(value_21):
                                        value_21 = 0
                                    elif math.isinf(value_21):
                                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                    else:
                                        value_21 = int(value_21)
                                    value_22 = int(value_21) & ((1 << 64) - 1)
                                    if value_22 < 0 or value_22 >= len(value_19.cells):
                                        raise PortableFault(1, None)
                                    value_23 = value_19.cells[value_22].get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    local_t2p_l2198_0cc618c779_26 = _roots.bind(_Cell(value_26))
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
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l2199_cf8cf7ed6a_27 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_29 = local_t2p_l2199_cf8cf7ed6a_27
                                                value_30 = local_t2p_l2198_0cc618c779_26.get()
                                                if value_30 is None:
                                                    raise PortableFault(1, None)
                                                value_31 = value_30.get()
                                                value_32 = len(value_31.cells)
                                                value_33 = int(value_32) & ((1 << 64) - 1)
                                                value_34 = float(value_33)
                                                value_35 = value_29 < value_34
                                                value_36 = value_35
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_36:
                                                break
                                            try:
                                                def value_37():
                                                    nonlocal local_t2p_l2197_874d0bf6f4_8, local_t2p_l2199_cf8cf7ed6a_27
                                                    with _roots.heap.statement_context:
                                                        value_38 = local_t2p_l2196_3c6419624f_7.get()
                                                        _stmt_stack[-1].append(value_38)
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_38.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = local_t2p_l2198_0cc618c779_26.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        if value_40 is None:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.get()
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = local_t2p_l2199_cf8cf7ed6a_27
                                                        value_43 = value_42
                                                        if math.isnan(value_43):
                                                            value_43 = 0
                                                        elif math.isinf(value_43):
                                                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                                        else:
                                                            value_43 = int(value_43)
                                                        value_44 = int(value_43) & ((1 << 64) - 1)
                                                        if value_44 < 0 or value_44 >= len(value_41.cells):
                                                            raise PortableFault(1, None)
                                                        value_45 = value_41.cells[value_44].get()
                                                        value_46 = value_39.capacity
                                                        try:
                                                            value_39.cells.append(_Cell(value_45))
                                                            value_47 = len(value_39.cells)
                                                            value_39.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                                                            if value_39.capacity != value_46:
                                                                value_39.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_37()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_48():
                                                    nonlocal local_t2p_l2197_874d0bf6f4_8, local_t2p_l2199_cf8cf7ed6a_27
                                                    try:
                                                        value_49 = local_t2p_l2199_cf8cf7ed6a_27
                                                        value_50 = value_49 + 1.0
                                                        local_t2p_l2199_cf8cf7ed6a_27 = value_50
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_48()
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
                                value_51 = local_t2p_l2197_874d0bf6f4_8
                                value_52 = value_51 + 1.0
                                local_t2p_l2197_874d0bf6f4_8 = value_52
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l2196_3c6419624f_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, value_54)
                _stmt_stack[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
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

_linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3 = False
def fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3(state, local_t2p_l2264_adfcef743e_0, local_t2p_l2265_6a80d3f0f1_1):
    "Generated function: fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3"
    global _linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringReplace_177858____3df68b39f3 = True
    with state._heap.frame(state, (local_t2p_l2264_adfcef743e_0, local_t2p_l2265_6a80d3f0f1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2264_adfcef743e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
                _stmt_stack[-1].append(value_6)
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
                value_7 = local_t2p_l2265_6a80d3f0f1_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2266_ea174b0837_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2266_ea174b0837_10)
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
                value_12 = local_t2p_l2266_ea174b0837_10
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("replace")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2267_4ea27f0f15_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2267_4ea27f0f15_16)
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
                value_18 = local_t2p_l2267_4ea27f0f15_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 != 0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2267_4ea27f0f15_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2266_ea174b0837_10
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2264_adfcef743e_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l2265_6a80d3f0f1_1.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(1.0)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _roots.keep(_Vector([value_29, value_34], 2))
                                local_t2p_l2268_b089d2ef09_35 = _roots.bind(_Cell(value_35))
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
                            value_37 = _roots.keep(local_t2p_l2268_b089d2ef09_35)
                            value_38 = value_37
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_26, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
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
                value_41 = local_t2p_l2264_adfcef743e_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2265_6a80d3f0f1_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("replace")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e(state, value_43, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262 = False
def fn_t2p_rt_core_ts_stringSearch_179238____55a718a262(state, local_t2p_l2286_8007a5bccd_0, local_t2p_l2287_275f1999bb_1):
    "Generated function: fn_t2p_rt_core_ts_stringSearch_179238____55a718a262"
    global _linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringSearch_179238____55a718a262 = True
    with state._heap.frame(state, (local_t2p_l2286_8007a5bccd_0, local_t2p_l2287_275f1999bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2286_8007a5bccd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
                _stmt_stack[-1].append(value_6)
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
                value_7 = local_t2p_l2287_275f1999bb_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2288_a507475d5f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2288_a507475d5f_10)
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
                value_12 = local_t2p_l2288_a507475d5f_10
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("search")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2289_1cf227b0d9_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2289_1cf227b0d9_16)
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
                value_18 = local_t2p_l2289_1cf227b0d9_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 != 0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2289_1cf227b0d9_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2288_a507475d5f_10
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l2286_8007a5bccd_0.get()
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_29], 1)
                                local_t2p_l2290_6d1b98ad54_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l2290_6d1b98ad54_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_26, value_34)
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
                value_36 = local_t2p_l2286_8007a5bccd_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_38)
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                _stmt_stack[-1].append(value_41)
                state._heap.poll()
                local_t2p_l2291_f043f8c07b_41 = value_41
                _roots.scopes[-1].append(local_t2p_l2291_f043f8c07b_41)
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
                value_43 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                state._heap.poll()
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l2288_a507475d5f_10
                        value_48 = _storage._copy_722c8d56560652(value_47, False)
                        value_49 = _Cell(value_48)
                        value_50 = _Vector([value_49], 1)
                        local_t2p_l2292_b2ab7afeb7_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l2292_b2ab7afeb7_50)
                    value_53 = value_52
                if value_45 is None:
                    raise PortableFault(1, None)
                value_54 = value_45.invoke(value_46, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l2293_7ff8aea2ec_54 = value_54
                _roots.scopes[-1].append(local_t2p_l2293_7ff8aea2ec_54)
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
                value_56 = local_t2p_l2293_7ff8aea2ec_54
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("search")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2293_7ff8aea2ec_54
                value_65 = _storage._copy_722c8d56560652(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l2291_f043f8c07b_41
                        value_68 = _storage._copy_722c8d56560652(value_67, False)
                        value_69 = _Cell(value_68)
                        value_70 = _Vector([value_69], 1)
                        local_t2p_l2294_fa6268923a_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l2294_fa6268923a_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_63, value_66, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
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

def fn_t2p_rt_core_ts_codePoints_188173____f64c827379(state, local_t2p_l2342_2f737e7ace_0):
    "Generated function: fn_t2p_rt_core_ts_codePoints_188173____f64c827379"
    with state._heap.frame(state, (local_t2p_l2342_2f737e7ace_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l2343_dd5209a7e6_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l2343_dd5209a7e6_2)
                    value_5 = value_4
                local_t2p_l2344_70d877a1d5_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2344_70d877a1d5_5)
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
                    local_t2p_l2345_cd29fafb41_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l2345_cd29fafb41_6
                            value_9 = local_t2p_l2342_2f737e7ace_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_8 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            try:
                                value_16 = local_t2p_l2342_2f737e7ace_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                value_18 = local_t2p_l2345_cd29fafb41_6
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                local_t2p_l2346_a1a331084c_21 = value_21
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l2346_a1a331084c_21
                                value_24 = value_23 >= 55296.0
                                value_25 = value_24
                                if value_24:
                                    value_26 = local_t2p_l2346_a1a331084c_21
                                    value_27 = value_26 <= 56319.0
                                    value_25 = value_27
                                value_28 = value_25
                                if value_25:
                                    value_29 = local_t2p_l2345_cd29fafb41_6
                                    value_30 = value_29 + 1.0
                                    value_31 = local_t2p_l2342_2f737e7ace_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = len(value_32.cells)
                                    value_34 = int(value_33) & ((1 << 64) - 1)
                                    value_35 = float(value_34)
                                    value_36 = value_30 < value_35
                                    value_28 = value_36
                                value_37 = value_28
                                if value_28:
                                    value_38 = local_t2p_l2342_2f737e7ace_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2345_cd29fafb41_6
                                    value_41 = value_40 + 1.0
                                    value_42 = value_41
                                    if math.isnan(value_42):
                                        value_42 = 0
                                    elif math.isinf(value_42):
                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                    else:
                                        value_42 = int(value_42)
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    if value_43 < 0 or value_43 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_44 = value_39.cells[value_43].get()
                                    value_45 = value_44 >= 56320.0
                                    value_37 = value_45
                                value_46 = value_37
                                if value_37:
                                    value_47 = local_t2p_l2342_2f737e7ace_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l2345_cd29fafb41_6
                                    value_50 = value_49 + 1.0
                                    value_51 = value_50
                                    if math.isnan(value_51):
                                        value_51 = 0
                                    elif math.isinf(value_51):
                                        value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                    else:
                                        value_51 = int(value_51)
                                    value_52 = int(value_51) & ((1 << 64) - 1)
                                    if value_52 < 0 or value_52 >= len(value_48.cells):
                                        raise PortableFault(1, None)
                                    value_53 = value_48.cells[value_52].get()
                                    value_54 = value_53 <= 57343.0
                                    value_46 = value_54
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l2344_70d877a1d5_5
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l2346_a1a331084c_21
                                        value_58 = value_57 - 55296.0
                                        value_59 = value_58 * 1024.0
                                        value_60 = local_t2p_l2342_2f737e7ace_0.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l2345_cd29fafb41_6
                                        value_63 = value_62 + 1.0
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
                                        value_67 = value_66 - 56320.0
                                        value_68 = value_59 + value_67
                                        value_69 = value_68 + 65536.0
                                        value_70 = value_56.capacity
                                        try:
                                            value_56.cells.append(_Cell(value_69))
                                            value_71 = len(value_56.cells)
                                            value_56.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                                            if value_56.capacity != value_70:
                                                value_56.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_72 = local_t2p_l2345_cd29fafb41_6
                                        value_73 = value_72 + 1.0
                                        local_t2p_l2345_cd29fafb41_6 = value_73
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l2344_70d877a1d5_5
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = local_t2p_l2346_a1a331084c_21
                                        value_77 = value_75.capacity
                                        try:
                                            value_75.cells.append(_Cell(value_76))
                                            value_78 = len(value_75.cells)
                                            value_75.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                            if value_75.capacity != value_77:
                                                value_75.owner = object()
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
                                value_79 = local_t2p_l2345_cd29fafb41_6
                                value_80 = value_79 + 1.0
                                local_t2p_l2345_cd29fafb41_6 = value_80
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
                value_81 = local_t2p_l2344_70d877a1d5_5
                _roots.operands[0].append(value_81)
                return value_81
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

_linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda = False
def fn_t2p_rt_core_ts_caseRows_189457____517e127cda(state, local_t2p_l2357_9b19cb3a78_0):
    "Generated function: fn_t2p_rt_core_ts_caseRows_189457____517e127cda"
    global _linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda, unit_4d89f1d7a209, unit_716063a2aab9, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_caseRows_189457____517e127cda = True
    with state._heap.frame(state, (local_t2p_l2357_9b19cb3a78_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2357_9b19cb3a78_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_core_ts_uppercaseRows_189317____9307d9b5de.get()
                    _stmt_stack[-1].append(value_4)
                    value_3 = value_4
                else:
                    value_5 = state.global_t2p_rt_core_ts_lowercaseRows_189352____65617edaa4.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                local_t2p_l2358_8bcb59057d_5 = value_3
                _roots.scopes[-1].append(local_t2p_l2358_8bcb59057d_5)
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
                value_7 = local_t2p_l2358_8bcb59057d_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 != 0.0
                if value_12:
                    try:
                        value_13 = local_t2p_l2358_8bcb59057d_5
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l2357_9b19cb3a78_0.get()
                if value_14:
                    value_16 = state.global_t2p_rt_unicode_properties_ts_unicodeUppe_16bb16e18b.get()
                    value_15 = value_16
                else:
                    value_17 = state.global_t2p_rt_unicode_properties_ts_unicodeLowe_a12578e6a9.get()
                    value_15 = value_17
                value_18 = _Cell(value_15)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2358_8bcb59057d_5
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDecodeUnicodeRows_18968_dc0a5e7d3d(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e = False
def fn_t2p_rt_core_ts_appendCase_190806____003dc5512e(state, local_t2p_l2374_81b193bfd9_0, local_t2p_l2375_4d6e20cb2e_1, local_t2p_l2376_82adad8ebe_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendCase_190806____003dc5512e"
    global _linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_appendCase_190806____003dc5512e = True
    with state._heap.frame(state, (local_t2p_l2374_81b193bfd9_0, local_t2p_l2375_4d6e20cb2e_1, local_t2p_l2376_82adad8ebe_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l2377_fdca215500_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l2375_4d6e20cb2e_1.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                if 4.0 == 0.0:
                    value_10 = float('nan') if value_9 == 0.0 or math.isnan(value_9) else math.copysign(float('inf'), value_9 * math.copysign(1.0, 4.0))
                else:
                    value_10 = value_9 / 4.0
                local_t2p_l2378_e598130898_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_12 = local_t2p_l2377_fdca215500_3
                        value_13 = local_t2p_l2378_e598130898_10
                        value_14 = value_12 < value_13
                        value_15 = value_14
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        try:
                            value_16 = local_t2p_l2377_fdca215500_3
                            value_17 = local_t2p_l2378_e598130898_10
                            value_18 = local_t2p_l2377_fdca215500_3
                            value_19 = value_17 - value_18
                            value_20 = local_t2p_l2378_e598130898_10
                            value_21 = local_t2p_l2377_fdca215500_3
                            value_22 = value_20 - value_21
                            if 2.0 == 0.0:
                                value_23 = float('nan')
                            else:
                                try:
                                    value_23 = math.fmod(value_22, 2.0)
                                except ValueError:
                                    value_23 = float('nan')
                            value_24 = value_19 - value_23
                            if 2.0 == 0.0:
                                value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 2.0))
                            else:
                                value_25 = value_24 / 2.0
                            value_26 = value_16 + value_25
                            local_t2p_l2379_235b47e7fe_26 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l2376_82adad8ebe_2.get()
                            value_29 = local_t2p_l2375_4d6e20cb2e_1.get()
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l2379_235b47e7fe_26
                            value_32 = 4.0 * value_31
                            value_33 = value_32
                            if math.isnan(value_33):
                                value_33 = 0
                            elif math.isinf(value_33):
                                value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                            else:
                                value_33 = int(value_33)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            if value_34 < 0 or value_34 >= len(value_30.cells):
                                raise PortableFault(1, None)
                            value_35 = value_30.cells[value_34].get()
                            value_36 = value_28 < value_35
                            if value_36:
                                try:
                                    value_37 = local_t2p_l2379_235b47e7fe_26
                                    local_t2p_l2378_e598130898_10 = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_38 = local_t2p_l2376_82adad8ebe_2.get()
                                    value_39 = local_t2p_l2375_4d6e20cb2e_1.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l2379_235b47e7fe_26
                                    value_42 = 4.0 * value_41
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_40.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_40.cells[value_44].get()
                                    value_46 = value_38 > value_45
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l2377_fdca215500_3, local_t2p_l2378_e598130898_10, local_t2p_l2379_235b47e7fe_26
                                            try:
                                                value_48 = local_t2p_l2379_235b47e7fe_26
                                                value_49 = value_48 + 1.0
                                                local_t2p_l2377_fdca215500_3 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    else:
                                        def value_50():
                                            nonlocal local_t2p_l2377_fdca215500_3, local_t2p_l2378_e598130898_10, local_t2p_l2379_235b47e7fe_26
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l2380_79e4731f5d_50 = 1.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_52 = local_t2p_l2380_79e4731f5d_50
                                                            value_53 = value_52 < 4.0
                                                            value_54 = value_53
                                                            if value_53:
                                                                value_55 = local_t2p_l2375_4d6e20cb2e_1.get()
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                value_57 = local_t2p_l2379_235b47e7fe_26
                                                                value_58 = 4.0 * value_57
                                                                value_59 = local_t2p_l2380_79e4731f5d_50
                                                                value_60 = value_58 + value_59
                                                                value_61 = value_60
                                                                if math.isnan(value_61):
                                                                    value_61 = 0
                                                                elif math.isinf(value_61):
                                                                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                                else:
                                                                    value_61 = int(value_61)
                                                                value_62 = int(value_61) & ((1 << 64) - 1)
                                                                if value_62 < 0 or value_62 >= len(value_56.cells):
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_56.cells[value_62].get()
                                                                value_64 = value_63 != 0.0
                                                                value_54 = value_64
                                                            value_65 = value_54
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_65:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_66 = local_t2p_l2374_81b193bfd9_0.get()
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = _Cell(value_66)
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = local_t2p_l2375_4d6e20cb2e_1.get()
                                                                _stmt_stack[-1].append(value_68)
                                                                if value_68 is None:
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_68.get()
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = local_t2p_l2379_235b47e7fe_26
                                                                value_71 = 4.0 * value_70
                                                                value_72 = local_t2p_l2380_79e4731f5d_50
                                                                value_73 = value_71 + value_72
                                                                value_74 = value_73
                                                                if math.isnan(value_74):
                                                                    value_74 = 0
                                                                elif math.isinf(value_74):
                                                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                                                else:
                                                                    value_74 = int(value_74)
                                                                value_75 = int(value_74) & ((1 << 64) - 1)
                                                                if value_75 < 0 or value_75 >= len(value_69.cells):
                                                                    raise PortableFault(1, None)
                                                                value_76 = value_69.cells[value_75].get()
                                                                value_77 = _Cell(value_76)
                                                                _stmt_stack[-1].append(value_77)
                                                                value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, value_67, value_77)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_79 = local_t2p_l2380_79e4731f5d_50
                                                                value_80 = value_79 + 1.0
                                                                local_t2p_l2380_79e4731f5d_50 = value_80
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(None)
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
                                        value_50()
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
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l2374_81b193bfd9_0.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l2376_82adad8ebe_2.get()
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_pushCodePoint_187879____b69742f87f(state, value_82, value_84)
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

_linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5 = False
def fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5(state, local_t2p_l2396_f7888f7815_0, local_t2p_l2397_41e4c50039_1, local_t2p_l2398_8fbc045fe4_2):
    "Generated function: fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5"
    global _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1922_6eeb940fd5 = True
    with state._heap.frame(state, (local_t2p_l2396_f7888f7815_0, local_t2p_l2397_41e4c50039_1, local_t2p_l2398_8fbc045fe4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2396_f7888f7815_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l2397_41e4c50039_1.get()
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        value_9 = _Cell(value_8)
                        value_10 = local_t2p_l2398_8fbc045fe4_2.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_9, value_12], 2)
                        local_t2p_l2399_59d403042f_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2399_59d403042f_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_stringSplit_174179____bd2eb8b88b(state, value_6, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd = False
def fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd(state, local_t2p_l2400_f66aabf3ee_0, local_t2p_l2401_867febf691_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd"
    global _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringToLocaleUpperCase_1_84bace05dd = True
    with state._heap.frame(state, (local_t2p_l2400_f66aabf3ee_0, local_t2p_l2401_867febf691_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2400_f66aabf3ee_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toLocaleUpperCase")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f = False
def fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f(state, local_t2p_l2402_533fd0da7e_0, local_t2p_l2403_13502bb314_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f"
    global _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_831c20c07f = True
    with state._heap.frame(state, (local_t2p_l2402_533fd0da7e_0, local_t2p_l2403_13502bb314_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2402_533fd0da7e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toLocaleLowerCase")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_caseMap_191255____2ace0a1dde(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0 = False
def fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0(state, local_t2p_l2419_b020fd77bd_0, local_t2p_l2420_5f8d40f5de_1):
    "Generated function: fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0"
    global _linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0 = True
    with state._heap.frame(state, (local_t2p_l2419_b020fd77bd_0, local_t2p_l2420_5f8d40f5de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2420_5f8d40f5de_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(0.0)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_11], 1))
                        local_t2p_l2421_01107d367e_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l2421_01107d367e_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l2422_d11a2ed80d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2422_d11a2ed80d_17)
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
                value_19 = local_t2p_l2422_d11a2ed80d_17
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("raw")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l2423_81d544b1c5_25 = value_25
                _roots.scopes[-1].append(local_t2p_l2423_81d544b1c5_25)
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
                value_27 = local_t2p_l2423_81d544b1c5_25
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 == 4
                if value_29:
                    value_31 = local_t2p_l2423_81d544b1c5_25
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_30 = value_32
                else:
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_33)
                    state._heap.poll()
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l2423_81d544b1c5_25
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l2424_712b84b5cb_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l2424_712b84b5cb_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_34, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_30 = value_43
                local_t2p_l2425_df8ff3e925_43 = value_30
                _roots.scopes[-1].append(local_t2p_l2425_df8ff3e925_43)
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
                value_45 = local_t2p_l2425_df8ff3e925_43
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("length")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_50)
                local_t2p_l2426_d559016a14_51 = value_51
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
                value_53 = local_t2p_l2426_d559016a14_51
                value_54 = value_53 > 9007199254740991.0
                if value_54:
                    try:
                        local_t2p_l2426_d559016a14_51 = 9007199254740991.0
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
                local_t2p_l2427_473be28c5c_54 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2428_80b17c7690_55 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_57 = local_t2p_l2428_80b17c7690_55
                            value_58 = local_t2p_l2426_d559016a14_51
                            value_59 = value_57 < value_58
                            value_60 = value_59
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_60:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l2428_80b17c7690_55
                                value_62 = value_61 > 0.0
                                value_63 = value_62
                                if value_62:
                                    value_64 = local_t2p_l2428_80b17c7690_55
                                    value_65 = local_t2p_l2420_5f8d40f5de_1.get()
                                    _stmt_stack[-1].append(value_65)
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = len(value_66.cells)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    value_69 = float(value_68)
                                    value_70 = value_64 < value_69
                                    value_63 = value_70
                                if value_63:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l2427_473be28c5c_54
                                        value_72 = local_t2p_l2420_5f8d40f5de_1.get()
                                        _stmt_stack[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = local_t2p_l2428_80b17c7690_55
                                        value_75 = value_74
                                        if math.isnan(value_75):
                                            value_75 = 0
                                        elif math.isinf(value_75):
                                            value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                        else:
                                            value_75 = int(value_75)
                                        value_76 = int(value_75) & ((1 << 64) - 1)
                                        if value_76 < 0 or value_76 >= len(value_73.cells):
                                            raise PortableFault(1, None)
                                        value_77 = value_73.cells[value_76].get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_79)
                                        value_81 = value_71 + value_80
                                        local_t2p_l2427_473be28c5c_54 = value_81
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
                                value_82 = local_t2p_l2427_473be28c5c_54
                                value_83 = local_t2p_l2425_df8ff3e925_43
                                value_84 = _storage._copy_722c8d56560652(value_83, False)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = local_t2p_l2428_80b17c7690_55
                                        local_t2p_l2429_f0a598bf9f_86 = value_86
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = local_t2p_l2429_f0a598bf9f_86
                                    value_89 = value_88 == 0.0
                                    if value_89:
                                        value_90 = "0"
                                    else:
                                        value_91 = local_t2p_l2429_f0a598bf9f_86
                                        value_92 = _roots.keep(_t2p_float_text(value_91, 64, "Decimal"))
                                        value_90 = value_92
                                    value_93 = _roots.keep(value_90)
                                value_94 = "" + value_93
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_97)
                                value_99 = value_82 + value_98
                                local_t2p_l2427_473be28c5c_54 = value_99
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
                                value_100 = local_t2p_l2428_80b17c7690_55
                                value_101 = value_100 + 1.0
                                local_t2p_l2428_80b17c7690_55 = value_101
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
                value_102 = local_t2p_l2427_473be28c5c_54
                value_103 = value_102
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                _stmt_stack[-1].append(value_104)
                state._heap.poll()
                _roots.operands[0].append(value_104)
                return value_104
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

_linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f = False
def fn_t2p_rt_core_ts_arrayToString_198961____d45307805f(state, local_t2p_l2475_4c16e8c6e2_0, local_t2p_l2476_09940a1f15_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToString_198961____d45307805f"
    global _linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f, unit_8bbb157562b1, unit_a3f5c78ce292, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayToString_198961____d45307805f = True
    with state._heap.frame(state, (local_t2p_l2475_4c16e8c6e2_0, local_t2p_l2476_09940a1f15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2475_4c16e8c6e2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("join")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2477_e40d9d8c69_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2477_e40d9d8c69_7)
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
                value_9 = local_t2p_l2477_e40d9d8c69_7
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_11)
                if value_12:
                    value_14 = local_t2p_l2477_e40d9d8c69_7
                    value_15 = _storage._copy_722c8d56560652(value_14, False)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l2475_4c16e8c6e2_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    with _roots.heap.scope_context:
                        try:
                            value_20 = _Vector([], 0)
                            local_t2p_l2478_b2fda79303_20 = _roots.bind(_Cell(value_20))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = _roots.keep(local_t2p_l2478_b2fda79303_20)
                        value_23 = value_22
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_16, value_19, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_13 = value_25
                else:
                    value_26 = local_t2p_l2475_4c16e8c6e2_0.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = _Vector([], 0)
                            local_t2p_l2479_deeb509f92_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l2479_deeb509f92_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectToStringBuiltin_231_92a1bba44b(state, value_28, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_13 = value_34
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

_linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1 = False
def fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1(state, local_t2p_l2600_2d595c7e9d_0, local_t2p_l2601_3d6a60b0eb_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1"
    global _linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayIncludes_206614____71b233cfc1 = True
    with state._heap.frame(state, (local_t2p_l2600_2d595c7e9d_0, local_t2p_l2601_3d6a60b0eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2600_2d595c7e9d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2602_68ee85f8b3_6 = value_6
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
                value_8 = local_t2p_l2602_68ee85f8b3_6
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = False
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        state._heap.poll()
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = local_t2p_l2601_3d6a60b0eb_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2603_084089738a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2603_084089738a_15)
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
                value_17 = local_t2p_l2601_3d6a60b0eb_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2602_68ee85f8b3_6
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_21, value_23, value_24)
                local_t2p_l2604_3f0dd93e69_25 = value_25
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
                    value_27 = local_t2p_l2604_3f0dd93e69_25
                    local_t2p_l2605_62ffa0b13a_27 = value_27
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l2605_62ffa0b13a_27
                            value_30 = local_t2p_l2602_68ee85f8b3_6
                            value_31 = value_29 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l2600_2d595c7e9d_0.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l2605_62ffa0b13a_27
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l2603_084089738a_15
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, value_39, value_42)
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = True
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_45)
                                        return value_45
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
                                value_46 = local_t2p_l2605_62ffa0b13a_27
                                value_47 = value_46 + 1.0
                                local_t2p_l2605_62ffa0b13a_27 = value_47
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
                value_48 = False
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                _stmt_stack[-1].append(value_49)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e = False
def fn_t2p_rt_core_ts_arraySplice_211067____638857031e(state, local_t2p_l2662_8ee177aea1_0, local_t2p_l2663_5073f6205c_1):
    "Generated function: fn_t2p_rt_core_ts_arraySplice_211067____638857031e"
    global _linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arraySplice_211067____638857031e = True
    with state._heap.frame(state, (local_t2p_l2662_8ee177aea1_0, local_t2p_l2663_5073f6205c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2662_8ee177aea1_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l2664_55074d5486_10 = _roots.bind(_Cell(value_10))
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
                    value_12 = _roots.keep(local_t2p_l2664_55074d5486_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2665_801c35dd20_15 = _roots.bind(_Cell(value_15))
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
                value_17 = local_t2p_l2665_801c35dd20_15.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("length")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_22)
                local_t2p_l2666_8a1fe421eb_23 = value_23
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
                value_25 = local_t2p_l2666_8a1fe421eb_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l2666_8a1fe421eb_23 = 0.0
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
                value_27 = local_t2p_l2666_8a1fe421eb_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l2666_8a1fe421eb_23 = 9007199254740991.0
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
                value_29 = local_t2p_l2663_5073f6205c_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2666_8a1fe421eb_23
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_relativeIndex_195399____3a9412367c(state, value_33, value_35, value_36)
                local_t2p_l2667_ed06f3093e_37 = value_37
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
                value_39 = local_t2p_l2663_5073f6205c_1.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = float(value_42)
                value_44 = value_43 > 2.0
                if value_44:
                    value_46 = local_t2p_l2663_5073f6205c_1.get()
                    _stmt_stack[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = value_50 - 2.0
                    value_45 = value_51
                else:
                    value_45 = 0.0
                local_t2p_l2668_88db75a495_51 = value_45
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
                local_t2p_l2669_51c0d98159_52 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l2663_5073f6205c_1.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = len(value_55.cells)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = float(value_57)
                value_59 = value_58 == 1.0
                if value_59:
                    try:
                        value_60 = local_t2p_l2666_8a1fe421eb_23
                        value_61 = local_t2p_l2667_ed06f3093e_37
                        value_62 = value_60 - value_61
                        local_t2p_l2669_51c0d98159_52 = value_62
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l2663_5073f6205c_1.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = len(value_64.cells)
                        value_66 = int(value_65) & ((1 << 64) - 1)
                        value_67 = float(value_66)
                        value_68 = value_67 > 1.0
                        if value_68:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l2663_5073f6205c_1.get()
                                _stmt_stack[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = 1.0
                                if math.isnan(value_71):
                                    value_71 = 0
                                elif math.isinf(value_71):
                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                else:
                                    value_71 = int(value_71)
                                value_72 = int(value_71) & ((1 << 64) - 1)
                                if value_72 < 0 or value_72 >= len(value_70.cells):
                                    raise PortableFault(1, None)
                                value_73 = value_70.cells[value_72].get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _storage._copy_722c8d56560652(value_73, False)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_75)
                                local_t2p_l2669_51c0d98159_52 = value_76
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
                                value_77 = local_t2p_l2669_51c0d98159_52
                                value_78 = value_77 < 0.0
                                if value_78:
                                    try:
                                        local_t2p_l2669_51c0d98159_52 = 0.0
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
                                value_79 = local_t2p_l2669_51c0d98159_52
                                value_80 = local_t2p_l2666_8a1fe421eb_23
                                value_81 = local_t2p_l2667_ed06f3093e_37
                                value_82 = value_80 - value_81
                                value_83 = value_79 > value_82
                                if value_83:
                                    try:
                                        value_84 = local_t2p_l2666_8a1fe421eb_23
                                        value_85 = local_t2p_l2667_ed06f3093e_37
                                        value_86 = value_84 - value_85
                                        local_t2p_l2669_51c0d98159_52 = value_86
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
                value_87 = local_t2p_l2666_8a1fe421eb_23
                value_88 = local_t2p_l2668_88db75a495_51
                value_89 = value_87 + value_88
                value_90 = local_t2p_l2669_51c0d98159_52
                value_91 = value_89 - value_90
                value_92 = value_91 > 9007199254740991.0
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        _roots.operands[0].append(value_94)
                        return value_94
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
                value_95 = local_t2p_l2665_801c35dd20_15.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l2669_51c0d98159_52
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_97, value_99)
                _stmt_stack[-1].append(value_100)
                local_t2p_l2670_63dc496705_100 = _roots.bind(_Cell(value_100))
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2671_a152dd866f_101 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_103 = local_t2p_l2671_a152dd866f_101
                            value_104 = local_t2p_l2669_51c0d98159_52
                            value_105 = value_103 < value_104
                            value_106 = value_105
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_106:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_107 = local_t2p_l2667_ed06f3093e_37
                                            value_108 = local_t2p_l2671_a152dd866f_101
                                            value_109 = value_107 + value_108
                                            local_t2p_l2672_71cba14d80_109 = value_109
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_111 = local_t2p_l2672_71cba14d80_109
                                        value_112 = value_111 == 0.0
                                        if value_112:
                                            value_113 = "0"
                                        else:
                                            value_114 = local_t2p_l2672_71cba14d80_109
                                            value_115 = _roots.keep(_t2p_float_text(value_114, 64, "Decimal"))
                                            value_113 = value_115
                                        value_116 = _roots.keep(value_113)
                                    value_117 = "" + value_116
                                    value_118 = value_117
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                    _stmt_stack[-1].append(value_119)
                                    state._heap.poll()
                                    local_t2p_l2673_d95e56851b_119 = _roots.bind(_Cell(value_119))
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
                                with _roots.heap.statement_context:
                                    value_121 = local_t2p_l2665_801c35dd20_15.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _storage._copy_722c8d56560652(value_121, False)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l2673_d95e56851b_119.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _storage._copy_722c8d56560652(value_124, False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_123, value_126)
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l2666_8a1fe421eb_23, local_t2p_l2667_ed06f3093e_37, local_t2p_l2668_88db75a495_51, local_t2p_l2669_51c0d98159_52, local_t2p_l2671_a152dd866f_101
                                            with _roots.heap.statement_context:
                                                value_129 = local_t2p_l2670_63dc496705_100.get()
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _storage._copy_722c8d56560652(value_129, False)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_132 = local_t2p_l2671_a152dd866f_101
                                                        local_t2p_l2674_2ea4419074_132 = value_132
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_134 = local_t2p_l2674_2ea4419074_132
                                                    value_135 = value_134 == 0.0
                                                    if value_135:
                                                        value_136 = "0"
                                                    else:
                                                        value_137 = local_t2p_l2674_2ea4419074_132
                                                        value_138 = _roots.keep(_t2p_float_text(value_137, 64, "Decimal"))
                                                        value_136 = value_138
                                                    value_139 = _roots.keep(value_136)
                                                value_140 = "" + value_139
                                                value_141 = value_140
                                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                                _stmt_stack[-1].append(value_142)
                                                state._heap.poll()
                                                value_143 = _Cell(value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = local_t2p_l2665_801c35dd20_15.get()
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = _storage._copy_722c8d56560652(value_144, False)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = local_t2p_l2673_d95e56851b_119.get()
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = _storage._copy_722c8d56560652(value_147, False)
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell(value_148)
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_146, value_149)
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_131, value_143, value_151)
                                        value_128()
                                    else:
                                        def value_153():
                                            nonlocal local_t2p_l2666_8a1fe421eb_23, local_t2p_l2667_ed06f3093e_37, local_t2p_l2668_88db75a495_51, local_t2p_l2669_51c0d98159_52, local_t2p_l2671_a152dd866f_101
                                            _stmt_stack.append([])
                                            try:
                                                value_154 = local_t2p_l2670_63dc496705_100.get()
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = _storage._copy_722c8d56560652(value_154, False)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_156)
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
                                        value_153()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_158 = local_t2p_l2671_a152dd866f_101
                                value_159 = value_158 + 1.0
                                local_t2p_l2671_a152dd866f_101 = value_159
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l2670_63dc496705_100.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _storage._copy_722c8d56560652(value_160, False)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("length")
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l2669_51c0d98159_52
                value_165 = value_164
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_165,))
                _stmt_stack[-1].append(value_166)
                state._heap.poll()
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_162, value_163, value_167)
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
                value_169 = local_t2p_l2665_801c35dd20_15.get()
                _stmt_stack[-1].append(value_169)
                value_170 = _storage._copy_722c8d56560652(value_169, False)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l2666_8a1fe421eb_23
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l2667_ed06f3093e_37
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l2669_51c0d98159_52
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = local_t2p_l2668_88db75a495_51
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, value_171, value_173, value_175, value_177, value_179)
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
                    local_t2p_l2675_9c086e6359_180 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_182 = local_t2p_l2675_9c086e6359_180
                            value_183 = local_t2p_l2668_88db75a495_51
                            value_184 = value_182 < value_183
                            value_185 = value_184
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_185:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_186 = local_t2p_l2665_801c35dd20_15.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = _storage._copy_722c8d56560652(value_186, False)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = local_t2p_l2667_ed06f3093e_37
                                value_190 = local_t2p_l2675_9c086e6359_180
                                value_191 = value_189 + value_190
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = local_t2p_l2663_5073f6205c_1.get()
                                _stmt_stack[-1].append(value_193)
                                if value_193 is None:
                                    raise PortableFault(1, None)
                                value_194 = value_193.get()
                                _stmt_stack[-1].append(value_194)
                                value_195 = local_t2p_l2675_9c086e6359_180
                                value_196 = value_195 + 2.0
                                value_197 = value_196
                                if math.isnan(value_197):
                                    value_197 = 0
                                elif math.isinf(value_197):
                                    value_197 = ((1 << 64) - 1) if value_197 > 0 else 0
                                else:
                                    value_197 = int(value_197)
                                value_198 = int(value_197) & ((1 << 64) - 1)
                                if value_198 < 0 or value_198 >= len(value_194.cells):
                                    raise PortableFault(1, None)
                                value_199 = value_194.cells[value_198].get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = _storage._copy_722c8d56560652(value_199, False)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_188, value_192, value_201)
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
                                value_203 = local_t2p_l2675_9c086e6359_180
                                value_204 = value_203 + 1.0
                                local_t2p_l2675_9c086e6359_180 = value_204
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
                value_205 = local_t2p_l2665_801c35dd20_15.get()
                _stmt_stack[-1].append(value_205)
                value_206 = _storage._copy_722c8d56560652(value_205, False)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("length")
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l2666_8a1fe421eb_23
                value_210 = local_t2p_l2669_51c0d98159_52
                value_211 = value_209 - value_210
                value_212 = local_t2p_l2668_88db75a495_51
                value_213 = value_211 + value_212
                value_214 = value_213
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_214,))
                _stmt_stack[-1].append(value_215)
                state._heap.poll()
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_207, value_208, value_216)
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
                value_218 = local_t2p_l2670_63dc496705_100.get()
                value_219 = _storage._copy_722c8d56560652(value_218, False)
                _roots.operands[0].append(value_219)
                return value_219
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

_linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3 = False
def fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3(state, local_t2p_l2721_d5b2e90a01_0, local_t2p_l2722_c8511b3ffc_1, local_t2p_l2723_335b374f26_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3"
    global _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortCountAndMakeRun_21689_acced40dc3 = True
    with state._heap.frame(state, (local_t2p_l2721_d5b2e90a01_0, local_t2p_l2722_c8511b3ffc_1, local_t2p_l2723_335b374f26_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l2721_d5b2e90a01_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                local_t2p_l2724_7a41f7a24a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2724_7a41f7a24a_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l2722_c8511b3ffc_1.get()
                value_9 = value_8 + 1.0
                local_t2p_l2725_184d5c3999_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2725_184d5c3999_9
                value_12 = local_t2p_l2723_335b374f26_2.get()
                value_13 = value_11 == value_12
                if value_13:
                    try:
                        return 1.0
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
                local_t2p_l2726_5408b73ac5_13 = 2.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l2724_7a41f7a24a_6
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l2725_184d5c3999_9
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19].get()
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                local_t2p_l2727_3707101972_21 = value_21
                _roots.scopes[-1].append(local_t2p_l2727_3707101972_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2721_d5b2e90a01_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2727_3707101972_21
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2724_7a41f7a24a_6
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2725_184d5c3999_9
                value_31 = value_30 - 1.0
                value_32 = value_31
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_34 = value_29.cells[value_33].get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_24, value_27, value_36)
                value_38 = value_37 < 0.0
                local_t2p_l2728_20eb83c28a_38 = value_38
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
                value_40 = local_t2p_l2727_3707101972_21
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                local_t2p_l2729_4acbf1fbfd_41 = _roots.bind(_Cell(value_41))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_43 = local_t2p_l2725_184d5c3999_9
                    value_44 = value_43 + 1.0
                    local_t2p_l2730_ab07790db6_44 = value_44
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_46 = local_t2p_l2730_ab07790db6_44
                            value_47 = local_t2p_l2723_335b374f26_2.get()
                            value_48 = value_46 < value_47
                            value_49 = value_48
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_49:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_50 = local_t2p_l2724_7a41f7a24a_6
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    value_52 = local_t2p_l2730_ab07790db6_44
                                    value_53 = value_52
                                    if math.isnan(value_53):
                                        value_53 = 0
                                    elif math.isinf(value_53):
                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                    else:
                                        value_53 = int(value_53)
                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                    if value_54 < 0 or value_54 >= len(value_51.cells):
                                        raise PortableFault(1, None)
                                    value_55 = value_51.cells[value_54].get()
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    local_t2p_l2731_31cfe86c7f_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l2731_31cfe86c7f_56)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l2721_d5b2e90a01_0.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l2731_31cfe86c7f_56
                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l2729_4acbf1fbfd_41.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_59, value_62, value_65)
                                    local_t2p_l2732_79cec42f0e_66 = value_66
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
                                with _roots.heap.statement_context:
                                    value_68 = local_t2p_l2728_20eb83c28a_38
                                    if value_68:
                                        def value_69():
                                            nonlocal local_t2p_l2725_184d5c3999_9, local_t2p_l2726_5408b73ac5_13, local_t2p_l2728_20eb83c28a_38, local_t2p_l2730_ab07790db6_44, local_t2p_l2732_79cec42f0e_66
                                            with _roots.heap.statement_context:
                                                value_70 = local_t2p_l2732_79cec42f0e_66
                                                value_71 = value_70 >= 0.0
                                                if value_71:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_69()
                                    else:
                                        def value_72():
                                            nonlocal local_t2p_l2725_184d5c3999_9, local_t2p_l2726_5408b73ac5_13, local_t2p_l2728_20eb83c28a_38, local_t2p_l2730_ab07790db6_44, local_t2p_l2732_79cec42f0e_66
                                            with _roots.heap.statement_context:
                                                value_73 = local_t2p_l2732_79cec42f0e_66
                                                value_74 = value_73 < 0.0
                                                if value_74:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_72()
                                try:
                                    value_75 = local_t2p_l2731_31cfe86c7f_56
                                    value_76 = _storage._copy_722c8d56560652(value_75, False)
                                    local_t2p_l2729_4acbf1fbfd_41.value = _storage._store_722c8d56560652(local_t2p_l2729_4acbf1fbfd_41.value, value_76)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_77 = local_t2p_l2726_5408b73ac5_13
                                    value_78 = value_77 + 1.0
                                    local_t2p_l2726_5408b73ac5_13 = value_78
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
                                value_79 = local_t2p_l2730_ab07790db6_44
                                value_80 = value_79 + 1.0
                                local_t2p_l2730_ab07790db6_44 = value_80
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l2728_20eb83c28a_38
                if value_81:
                    try:
                        value_82 = local_t2p_l2722_c8511b3ffc_1.get()
                        local_t2p_l2733_78d7a10d67_82 = value_82
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_84 = local_t2p_l2722_c8511b3ffc_1.get()
                        value_85 = local_t2p_l2726_5408b73ac5_13
                        value_86 = value_84 + value_85
                        value_87 = value_86 - 1.0
                        local_t2p_l2734_635ad4ada6_87 = value_87
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_89 = local_t2p_l2733_78d7a10d67_82
                                value_90 = local_t2p_l2734_635ad4ada6_87
                                value_91 = value_89 < value_90
                                value_92 = value_91
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_92:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_93 = local_t2p_l2724_7a41f7a24a_6
                                        if value_93 is None:
                                            raise PortableFault(1, None)
                                        value_94 = value_93.get()
                                        value_95 = local_t2p_l2733_78d7a10d67_82
                                        value_96 = value_95
                                        if math.isnan(value_96):
                                            value_96 = 0
                                        elif math.isinf(value_96):
                                            value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                        else:
                                            value_96 = int(value_96)
                                        value_97 = int(value_96) & ((1 << 64) - 1)
                                        if value_97 < 0 or value_97 >= len(value_94.cells):
                                            raise PortableFault(1, None)
                                        value_98 = value_94.cells[value_97].get()
                                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                                        local_t2p_l2735_c034ba3038_99 = value_99
                                        _roots.scopes[-1].append(local_t2p_l2735_c034ba3038_99)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_101 = None
                                        try:
                                            value_103 = local_t2p_l2724_7a41f7a24a_6
                                            if value_103 is None:
                                                raise PortableFault(1, None)
                                            value_104 = value_103.get()
                                            value_102 = value_104
                                        except PortableFault as value_105:
                                            value_101 = value_105
                                            value_102 = None
                                        value_106 = local_t2p_l2733_78d7a10d67_82
                                        value_107 = value_106
                                        if math.isnan(value_107):
                                            value_107 = 0
                                        elif math.isinf(value_107):
                                            value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                        else:
                                            value_107 = int(value_107)
                                        value_108 = int(value_107) & ((1 << 64) - 1)
                                        value_109 = local_t2p_l2724_7a41f7a24a_6
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_111 = local_t2p_l2734_635ad4ada6_87
                                        value_112 = value_111
                                        if math.isnan(value_112):
                                            value_112 = 0
                                        elif math.isinf(value_112):
                                            value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                        else:
                                            value_112 = int(value_112)
                                        value_113 = int(value_112) & ((1 << 64) - 1)
                                        if value_113 < 0 or value_113 >= len(value_110.cells):
                                            raise PortableFault(1, None)
                                        value_114 = value_110.cells[value_113].get()
                                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                                        if value_101 is not None:
                                            raise value_101
                                        if value_108 < 0 or value_108 >= len(value_102.cells):
                                            raise PortableFault(1, None)
                                        value_102.cells[value_108].value = _storage._store_722c8d56560652(value_102.cells[value_108].value, value_115)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_116 = None
                                        try:
                                            value_118 = local_t2p_l2724_7a41f7a24a_6
                                            if value_118 is None:
                                                raise PortableFault(1, None)
                                            value_119 = value_118.get()
                                            value_117 = value_119
                                        except PortableFault as value_120:
                                            value_116 = value_120
                                            value_117 = None
                                        value_121 = local_t2p_l2734_635ad4ada6_87
                                        value_122 = value_121
                                        if math.isnan(value_122):
                                            value_122 = 0
                                        elif math.isinf(value_122):
                                            value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                        else:
                                            value_122 = int(value_122)
                                        value_123 = int(value_122) & ((1 << 64) - 1)
                                        value_124 = local_t2p_l2735_c034ba3038_99
                                        value_125 = _storage._copy_722c8d56560652(value_124, False)
                                        if value_116 is not None:
                                            raise value_116
                                        if value_123 < 0 or value_123 >= len(value_117.cells):
                                            raise PortableFault(1, None)
                                        value_117.cells[value_123].value = _storage._store_722c8d56560652(value_117.cells[value_123].value, value_125)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_126 = local_t2p_l2733_78d7a10d67_82
                                        value_127 = value_126 + 1.0
                                        local_t2p_l2733_78d7a10d67_82 = value_127
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_128 = local_t2p_l2734_635ad4ada6_87
                                        value_129 = value_128 - 1.0
                                        local_t2p_l2734_635ad4ada6_87 = value_129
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
                value_130 = local_t2p_l2726_5408b73ac5_13
                return value_130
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

_linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a = False
def fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, local_t2p_l2844_52f5119ac8_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a"
    global _linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a = True
    with state._heap.frame(state, (local_t2p_l2844_52f5119ac8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2844_52f5119ac8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("length")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7)
                local_t2p_l2845_44f7e27253_8 = value_8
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
                value_10 = local_t2p_l2845_44f7e27253_8
                value_11 = value_10 < 0.0
                if value_11:
                    try:
                        local_t2p_l2845_44f7e27253_8 = 0.0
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
                value_12 = local_t2p_l2845_44f7e27253_8
                value_13 = value_12 > 9007199254740991.0
                if value_13:
                    try:
                        local_t2p_l2845_44f7e27253_8 = 9007199254740991.0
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
                value_14 = local_t2p_l2845_44f7e27253_8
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

def fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9(state, local_t2p_l2900_6ede755032_0, local_t2p_l2901_d47f5c823d_1):
    "Generated function: fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9"
    with state._heap.frame(state, (local_t2p_l2900_6ede755032_0, local_t2p_l2901_d47f5c823d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2902_bd0ea40e7b_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2902_bd0ea40e7b_3)
                    value_6 = value_5
                local_t2p_l2903_7675bd90fe_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2903_7675bd90fe_6)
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
                    local_t2p_l2904_3277d39b56_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l2904_3277d39b56_7
                            value_10 = local_t2p_l2900_6ede755032_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l2903_7675bd90fe_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l2900_6ede755032_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l2904_3277d39b56_7
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_25))
                                    value_27 = len(value_18.cells)
                                    value_18.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                                    if value_18.capacity != value_26:
                                        value_18.owner = object()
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
                                value_28 = local_t2p_l2904_3277d39b56_7
                                value_29 = value_28 + 1.0
                                local_t2p_l2904_3277d39b56_7 = value_29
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
                    local_t2p_l2905_f27de97a05_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l2905_f27de97a05_29
                            value_32 = local_t2p_l2901_d47f5c823d_1.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l2903_7675bd90fe_6
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l2901_d47f5c823d_1.get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l2905_f27de97a05_29
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _storage._copy_722c8d56560652(value_46, False)
                                _stmt_stack[-1].append(value_47)
                                value_48 = value_40.capacity
                                try:
                                    value_40.cells.append(_Cell(value_47))
                                    value_49 = len(value_40.cells)
                                    value_40.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                    if value_40.capacity != value_48:
                                        value_40.owner = object()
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
                                value_50 = local_t2p_l2905_f27de97a05_29
                                value_51 = value_50 + 1.0
                                local_t2p_l2905_f27de97a05_29 = value_51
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
                value_52 = local_t2p_l2903_7675bd90fe_6
                _roots.operands[0].append(value_52)
                return value_52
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

_linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd = False
def fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd"
    global _linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = ""
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_restrictedFunctionPropert_a62edf41f3), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (value_5, value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = value_11
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
                _stmt_stack[-1].append(value_13)
                local_t2p_l3201_5907389f62_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3201_5907389f62_13)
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
                value_15 = local_t2p_l3201_5907389f62_13
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = 0.0
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_17, value_18, value_21, value_22, value_23, value_24)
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
                value_26 = local_t2p_l3201_5907389f62_13
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = value_26._read(0)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("name")
                _stmt_stack[-1].append(value_29)
                value_30 = ""
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_28, value_29, value_32, value_33, value_34, value_35)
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
                value_37 = None
                try:
                    value_39 = local_t2p_l3201_5907389f62_13
                    if value_39.tag != 7:
                        raise PortableFault(1, None)
                    value_40 = value_39._read(0)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_38 = value_41
                except PortableFault as value_42:
                    value_37 = value_42
                    value_38 = None
                if value_37 is not None:
                    raise value_37
                value_38._cell(9).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = local_t2p_l3201_5907389f62_13
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6.value, value_44)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("caller")
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l3201_5907389f62_13
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l3201_5907389f62_13
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_46, value_47, value_50, value_53, value_54)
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
                value_56 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("arguments")
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3201_5907389f62_13
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l3201_5907389f62_13
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(False)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_57, value_58, value_61, value_64, value_65)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68 = False
def fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272569____02a571ea68 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("push")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f = False
def fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273021____8b11b2fd7f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("flatMap")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMap_201758____34a743015c), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22 = False
def fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("findLast")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9 = False
def fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("sort")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("sort")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_arraySort_229668____5298785955(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arraySort_229668____5298785955, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_arraySort_229668____5298785955), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_10, value_11, value_12, value_13)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34 = False
def fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274605____edd5f19f34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("substring")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstring_169873____f543297081(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstring_169873____f543297081, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_stringSubstring_169873____f543297081), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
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

_linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a = False
def fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a(state, local_t2p_l3232_9ee610461c_0, local_t2p_l3233_dadc03ec19_1):
    "Generated function: fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a"
    global _linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_setEntries_278603____0a0dcb0f4a = True
    with state._heap.frame(state, (local_t2p_l3232_9ee610461c_0, local_t2p_l3233_dadc03ec19_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3232_9ee610461c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("entries")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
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
                value_8 = local_t2p_l3232_9ee610461c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("set-entries")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_setIteratorPrototype_2769_1f39d48c7e.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_10, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

def fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, local_t2p_l3318_b6e4c7e105_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3318_b6e4c7e105_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            value_5 = not (value_4)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3318_b6e4c7e105_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99 = False
def fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, local_t2p_l3321_1313c503ec_0, local_t2p_l3322_67e6dba040_1, local_t2p_l3323_94f13788cc_2):
    "Generated function: fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99"
    global _linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99 = True
    with state._heap.frame(state, (local_t2p_l3321_1313c503ec_0, local_t2p_l3322_67e6dba040_1, local_t2p_l3323_94f13788cc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3321_1313c503ec_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l3321_1313c503ec_0.get()
                            if value_7.tag != 7:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                            value_11 = _storage._copy_bd2038ed2e069f(value_10, False)
                            local_t2p_l3324_37eb72f12d_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l3324_37eb72f12d_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l3322_67e6dba040_1.get()
                            value_14 = value_13 == "WeakMap"
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l3324_37eb72f12d_11
                                value_17 = _storage._read_tag_bd2038ed2e069f(value_16, _roots.operands[-1])
                                value_18 = value_17 == 19
                                value_15 = value_18
                            if value_15:
                                try:
                                    value_19 = local_t2p_l3324_37eb72f12d_11
                                    if value_19.tag != 19:
                                        raise PortableFault(1, None)
                                    value_20 = value_19._read(0)
                                    _roots.operands[0].append(value_20)
                                    return value_20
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
                            value_21 = local_t2p_l3322_67e6dba040_1.get()
                            value_22 = value_21 == "WeakSet"
                            value_23 = value_22
                            if value_22:
                                value_24 = local_t2p_l3324_37eb72f12d_11
                                value_25 = _storage._read_tag_bd2038ed2e069f(value_24, _roots.operands[-1])
                                value_26 = value_25 == 20
                                value_23 = value_26
                            if value_23:
                                try:
                                    value_27 = local_t2p_l3324_37eb72f12d_11
                                    if value_27.tag != 20:
                                        raise PortableFault(1, None)
                                    value_28 = value_27._read(0)
                                    _roots.operands[0].append(value_28)
                                    return value_28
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
                value_29 = local_t2p_l3322_67e6dba040_1.get()
                value_30 = value_29 + ".prototype."
                value_31 = "Method " + value_30
                value_32 = local_t2p_l3323_94f13788cc_2.get()
                value_33 = value_32 + " called on incompatible receiver "
                value_34 = local_t2p_l3321_1313c503ec_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_36)
                value_38 = value_37 + ""
                value_39 = value_33 + value_38
                value_40 = value_31 + value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_41)
                _stmt_stack[-1].append(value_42)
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
                value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f(state)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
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

_linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2 = False
def fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2(state, local_t2p_l3381_f96a8287c5_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2"
    global _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionAdderDiagnostic_0dc2c8bab2 = True
    with state._heap.frame(state, (local_t2p_l3381_f96a8287c5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3381_f96a8287c5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3381_f96a8287c5_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                    value_11 = value_10 != 12
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l3381_f96a8287c5_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_14)
                        return value_15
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
                value_16 = local_t2p_l3381_f96a8287c5_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("name")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871(state, value_18, value_19)
                local_t2p_l3382_7dea389c6c_20 = value_20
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
                value_22 = local_t2p_l3381_f96a8287c5_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("message")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871(state, value_24, value_25)
                local_t2p_l3383_f5da89935e_26 = value_26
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
                value_28 = local_t2p_l3382_7dea389c6c_20
                value_29 = value_28 == ""
                if value_29:
                    try:
                        value_30 = local_t2p_l3383_f5da89935e_26
                        return value_30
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
                value_31 = local_t2p_l3383_f5da89935e_26
                value_32 = value_31 == ""
                if value_32:
                    try:
                        value_33 = local_t2p_l3382_7dea389c6c_20
                        return value_33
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
                value_34 = local_t2p_l3382_7dea389c6c_20
                value_35 = value_34 + ": "
                value_36 = local_t2p_l3383_f5da89935e_26
                value_37 = value_35 + value_36
                return value_37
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

_linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7 = False
def fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7(state, local_t2p_l3565_edc7bc94bb_0, local_t2p_l3566_2e9f5dc92c_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7"
    global _linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7, unit_232313f05355, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7 = True
    with state._heap.frame(state, (local_t2p_l3565_edc7bc94bb_0, local_t2p_l3566_2e9f5dc92c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3565_edc7bc94bb_0.get()
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                local_t2p_l3567_d118b66780_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_6 = local_t2p_l3567_d118b66780_4.get()
                        value_7 = _storage._read_tag_722c8d56560652(value_6, None)
                        value_8 = value_7 == 7
                        value_9 = value_8
                        if not value_8:
                            value_10 = local_t2p_l3567_d118b66780_4.get()
                            value_11 = _storage._read_tag_722c8d56560652(value_10, None)
                            value_12 = value_11 == 4
                            value_9 = value_12
                        value_13 = value_9
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_13:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3567_d118b66780_4.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l3566_2e9f5dc92c_1.get()
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_16, value_18)
                            if value_19:
                                try:
                                    return True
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
                            value_20 = local_t2p_l3567_d118b66780_4.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _storage._copy_722c8d56560652(value_20, False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, value_22)
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l3567_d118b66780_4.value = _storage._store_722c8d56560652(local_t2p_l3567_d118b66780_4.value, value_23)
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
            try:
                return False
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

_linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54 = False
def fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54(state, local_t2p_l3658_b1abc3f158_0):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_d10470dd54 = True
    with state._heap.frame(state, (local_t2p_l3658_b1abc3f158_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2)
                state._heap.poll()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l3658_b1abc3f158_0.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l3659_0fe7a21bfe_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l3659_0fe7a21bfe_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_3, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3 = False
def fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3(state, local_t2p_l3672_feb43a1c7b_0, local_t2p_l3673_2db817e351_1):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3"
    global _linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectPrototypeSet_329085_4f7509e6b3 = True
    with state._heap.frame(state, (local_t2p_l3672_feb43a1c7b_0, local_t2p_l3673_2db817e351_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3672_feb43a1c7b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
                _stmt_stack[-1].append(value_6)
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
                value_7 = local_t2p_l3673_2db817e351_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3674_1a2dc82137_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3674_1a2dc82137_10)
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
                value_12 = local_t2p_l3674_1a2dc82137_10
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l3674_1a2dc82137_10
                    value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                    value_18 = value_17 == 1
                    value_15 = value_18
                value_19 = value_15
                if value_15:
                    value_20 = local_t2p_l3672_feb43a1c7b_0.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                    value_22 = value_21 == 7
                    value_19 = value_22
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_23)
                        state._heap.poll()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l3672_feb43a1c7b_0.get()
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                value_27 = _Cell(value_26)
                                value_28 = local_t2p_l3674_1a2dc82137_10
                                value_29 = _storage._copy_722c8d56560652(value_28, False)
                                value_30 = _Cell(value_29)
                                value_31 = _Vector([value_27, value_30], 2)
                                local_t2p_l3675_fade0ef370_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l3675_fade0ef370_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, value_24, value_35)
                        _stmt_stack[-1].append(value_36)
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
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                state._heap.poll()
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959 = False
def fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959(state, local_t2p_l3706_1a7809a3b3_0, local_t2p_l3707_8e6f85028d_1):
    "Generated function: fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959"
    global _linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959, unit_978244ecfe9e, unit_ac2a4879f67a, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_defineProperties_333642___ac5e833959 = True
    with state._heap.frame(state, (local_t2p_l3706_1a7809a3b3_0, local_t2p_l3707_8e6f85028d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3707_8e6f85028d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3708_46c61a7bf1_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3708_46c61a7bf1_8)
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
                        local_t2p_l3709_2d377a3025_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l3709_2d377a3025_10)
                    value_13 = value_12
                local_t2p_l3710_0ba0b3652c_13 = _roots.bind(_Cell(value_13))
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
                        value_15 = _Vector([], 0)
                        local_t2p_l3711_16f2f53b3b_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l3711_16f2f53b3b_15)
                    value_18 = value_17
                local_t2p_l3712_0de46df8c1_18 = _roots.bind(_Cell(value_18))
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3713_0391face23_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = local_t2p_l3713_0391face23_19
                            value_22 = local_t2p_l3708_46c61a7bf1_8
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
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l3708_46c61a7bf1_8
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = local_t2p_l3713_0391face23_19
                                    value_32 = value_31
                                    if math.isnan(value_32):
                                        value_32 = 0
                                    elif math.isinf(value_32):
                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                    else:
                                        value_32 = int(value_32)
                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                    if value_33 < 0 or value_33 >= len(value_30.cells):
                                        raise PortableFault(1, None)
                                    value_34 = value_30.cells[value_33].get()
                                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                                    local_t2p_l3714_5ff7054921_35 = _roots.bind(_Cell(value_35))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_37 = local_t2p_l3707_8e6f85028d_1.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l3714_5ff7054921_35.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _storage._copy_722c8d56560652(value_40, False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(True)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_39, value_42, value_43)
                                    if value_44:
                                        def value_45():
                                            nonlocal local_t2p_l3713_0391face23_19
                                            with _roots.heap.statement_context:
                                                value_46 = local_t2p_l3712_0de46df8c1_18.get()
                                                _stmt_stack[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = local_t2p_l3707_8e6f85028d_1.get()
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _storage._copy_722c8d56560652(value_48, False)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l3714_5ff7054921_35.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = value_47.capacity
                                                try:
                                                    value_47.cells.append(_Cell(value_56))
                                                    value_58 = len(value_47.cells)
                                                    value_47.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                                                    if value_47.capacity != value_57:
                                                        value_47.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            with _roots.heap.statement_context:
                                                value_59 = local_t2p_l3710_0ba0b3652c_13.get()
                                                _stmt_stack[-1].append(value_59)
                                                if value_59 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = local_t2p_l3714_5ff7054921_35.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _storage._copy_722c8d56560652(value_61, False)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = value_60.capacity
                                                try:
                                                    value_60.cells.append(_Cell(value_62))
                                                    value_64 = len(value_60.cells)
                                                    value_60.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                                    if value_60.capacity != value_63:
                                                        value_60.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_45()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l3713_0391face23_19
                                value_66 = value_65 + 1.0
                                local_t2p_l3713_0391face23_19 = value_66
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3715_5d6e6b5bcc_66 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_68 = local_t2p_l3715_5d6e6b5bcc_66
                            value_69 = local_t2p_l3710_0ba0b3652c_13.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = len(value_70.cells)
                            value_72 = int(value_71) & ((1 << 64) - 1)
                            value_73 = float(value_72)
                            value_74 = value_68 < value_73
                            value_75 = value_74
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_75:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l3706_1a7809a3b3_0.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _storage._copy_722c8d56560652(value_76, False)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = local_t2p_l3710_0ba0b3652c_13.get()
                                _stmt_stack[-1].append(value_79)
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l3715_5d6e6b5bcc_66
                                value_82 = value_81
                                if math.isnan(value_82):
                                    value_82 = 0
                                elif math.isinf(value_82):
                                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                else:
                                    value_82 = int(value_82)
                                value_83 = int(value_82) & ((1 << 64) - 1)
                                if value_83 < 0 or value_83 >= len(value_80.cells):
                                    raise PortableFault(1, None)
                                value_84 = value_80.cells[value_83].get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _storage._copy_722c8d56560652(value_84, False)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l3712_0de46df8c1_18.get()
                                _stmt_stack[-1].append(value_87)
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = local_t2p_l3715_5d6e6b5bcc_66
                                value_90 = value_89
                                if math.isnan(value_90):
                                    value_90 = 0
                                elif math.isinf(value_90):
                                    value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                else:
                                    value_90 = int(value_90)
                                value_91 = int(value_90) & ((1 << 64) - 1)
                                if value_91 < 0 or value_91 >= len(value_88.cells):
                                    raise PortableFault(1, None)
                                value_92 = value_88.cells[value_91].get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _storage._copy_722c8d56560652(value_92, False)
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, value_78, value_86, value_94)
                                _stmt_stack[-1].append(value_95)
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
                                value_96 = local_t2p_l3715_5d6e6b5bcc_66
                                value_97 = value_96 + 1.0
                                local_t2p_l3715_5d6e6b5bcc_66 = value_97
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
                value_98 = local_t2p_l3706_1a7809a3b3_0.get()
                value_99 = _storage._copy_722c8d56560652(value_98, False)
                _roots.operands[0].append(value_99)
                return value_99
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

_linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5 = False
def fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, local_t2p_l3716_368c3678c3_0, local_t2p_l3717_99ae79391c_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5"
    global _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5 = True
    with state._heap.frame(state, (local_t2p_l3716_368c3678c3_0, local_t2p_l3717_99ae79391c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3717_99ae79391c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3718_ae1a8eee94_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3718_ae1a8eee94_8)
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
                value_10 = local_t2p_l3717_99ae79391c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3719_cfd931711f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3719_cfd931711f_15)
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
                value_17 = local_t2p_l3718_ae1a8eee94_8
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 != 7
                if value_19:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l3718_ae1a8eee94_8
                            value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                            value_22 = value_21 != 4
                            value_23 = value_22
                            if not value_22:
                                value_24 = local_t2p_l3719_cfd931711f_15
                                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                                value_26 = value_25 != 4
                                value_23 = value_26
                            if value_23:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_27)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_27)
                                    return value_27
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
                            value_28 = local_t2p_l3718_ae1a8eee94_8
                            if value_28.tag != 4:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_30)
                            local_t2p_l3720_1b1450e5c8_31 = value_31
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
                            value_33 = local_t2p_l3719_cfd931711f_15
                            if value_33.tag != 4:
                                raise PortableFault(1, None)
                            value_34 = value_33._read(0)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_35)
                            local_t2p_l3721_142ef24494_36 = value_36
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
                            value_38 = local_t2p_l3719_cfd931711f_15
                            if value_38.tag != 4:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            value_40 = value_39 != "length"
                            value_41 = value_40
                            if value_40:
                                value_42 = local_t2p_l3721_142ef24494_36
                                value_43 = value_42 < 0.0
                                value_44 = value_43
                                if not value_43:
                                    value_45 = local_t2p_l3721_142ef24494_36
                                    value_46 = local_t2p_l3720_1b1450e5c8_31
                                    value_47 = value_45 >= value_46
                                    value_44 = value_47
                                value_41 = value_44
                            if value_41:
                                _stmt_stack.append([])
                                try:
                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_48)
                                    state._heap.poll()
                                    _roots.operands[0].append(value_48)
                                    return value_48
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
                            value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_49)
                            local_t2p_l3722_5c14e8ee6e_49 = value_49
                            _roots.scopes[-1].append(local_t2p_l3722_5c14e8ee6e_49)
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
                            value_51 = local_t2p_l3722_5c14e8ee6e_49
                            value_52 = _storage._copy_722c8d56560652(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("value")
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l3719_cfd931711f_15
                            if value_55.tag != 4:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            value_57 = value_56 == "length"
                            if value_57:
                                value_59 = local_t2p_l3720_1b1450e5c8_31
                                value_60 = value_59
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
                                _stmt_stack[-1].append(value_61)
                                state._heap.poll()
                                value_58 = value_61
                            else:
                                value_62 = local_t2p_l3718_ae1a8eee94_8
                                value_63 = _storage._copy_722c8d56560652(value_62, False)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l3719_cfd931711f_15
                                value_66 = _storage._copy_722c8d56560652(value_65, False)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_58 = value_68
                            value_69 = _Cell(value_58)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, value_54, value_69)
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
                            value_71 = local_t2p_l3722_5c14e8ee6e_49
                            value_72 = _storage._copy_722c8d56560652(value_71, False)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("writable")
                            _stmt_stack[-1].append(value_74)
                            value_75 = False
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                            _stmt_stack[-1].append(value_76)
                            state._heap.poll()
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, value_74, value_77)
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
                            value_79 = local_t2p_l3722_5c14e8ee6e_49
                            value_80 = _storage._copy_722c8d56560652(value_79, False)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell("enumerable")
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l3719_cfd931711f_15
                            if value_83.tag != 4:
                                raise PortableFault(1, None)
                            value_84 = value_83._read(0)
                            value_85 = value_84 != "length"
                            value_86 = value_85
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            state._heap.poll()
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_81, value_82, value_88)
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
                            value_90 = local_t2p_l3722_5c14e8ee6e_49
                            value_91 = _storage._copy_722c8d56560652(value_90, False)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell("configurable")
                            _stmt_stack[-1].append(value_93)
                            value_94 = False
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                            _stmt_stack[-1].append(value_95)
                            state._heap.poll()
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_92, value_93, value_96)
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
                            value_98 = local_t2p_l3722_5c14e8ee6e_49
                            value_99 = _storage._copy_722c8d56560652(value_98, False)
                            _roots.operands[0].append(value_99)
                            return value_99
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
                value_100 = local_t2p_l3718_ae1a8eee94_8
                if value_100.tag != 7:
                    raise PortableFault(1, None)
                value_101 = value_100._read(0)
                _stmt_stack[-1].append(value_101)
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _stmt_stack[-1].append(value_102)
                value_103 = (value_102._fields[6].get() if value_102._addressed & (1 << 6) else value_102._fields[6])
                _stmt_stack[-1].append(value_103)
                value_104 = _storage._read_tag_bd2038ed2e069f(value_103, _roots.operands[-1])
                value_105 = value_104 == 1
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l3718_ae1a8eee94_8
                        value_107 = _storage._copy_722c8d56560652(value_106, False)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l3719_cfd931711f_15
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_108, value_111)
                        _stmt_stack[-1].append(value_112)
                        _roots.operands[0].append(value_112)
                        return value_112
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
                value_113 = local_t2p_l3718_ae1a8eee94_8
                if value_113.tag != 7:
                    raise PortableFault(1, None)
                value_114 = value_113._read(0)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l3719_cfd931711f_15
                value_117 = _storage._copy_722c8d56560652(value_116, False)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_115, value_118)
                local_t2p_l3723_a1300b7e6f_119 = value_119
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
                value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_121)
                local_t2p_l3724_aeb2fec6c3_121 = value_121
                _roots.scopes[-1].append(local_t2p_l3724_aeb2fec6c3_121)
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
                value_123 = local_t2p_l3718_ae1a8eee94_8
                if value_123.tag != 7:
                    raise PortableFault(1, None)
                value_124 = value_123._read(0)
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                value_126 = (value_125._fields[6].get() if value_125._addressed & (1 << 6) else value_125._fields[6])
                value_127 = _storage._copy_bd2038ed2e069f(value_126, False)
                local_t2p_l3725_272d9ce349_127 = value_127
                _roots.scopes[-1].append(local_t2p_l3725_272d9ce349_127)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l3725_272d9ce349_127
                value_130 = _storage._read_tag_bd2038ed2e069f(value_129, _roots.operands[-1])
                value_131 = value_130 == 33
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l3725_272d9ce349_127
                        if value_132.tag != 33:
                            raise PortableFault(1, None)
                        value_133 = value_132._read(0)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l3719_cfd931711f_15
                        value_136 = _storage._copy_722c8d56560652(value_135, False)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_134, value_137)
                        local_t2p_l3726_9d3c5b6680_138 = value_138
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
                        value_140 = local_t2p_l3726_9d3c5b6680_138
                        value_141 = -(1.0)
                        value_142 = value_140 == value_141
                        if value_142:
                            try:
                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_143)
                                return value_143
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
                        value_144 = local_t2p_l3726_9d3c5b6680_138
                        value_145 = value_144 >= 0.0
                        if value_145:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l3724_aeb2fec6c3_121
                                value_147 = _storage._copy_722c8d56560652(value_146, False)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell("value")
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l3725_272d9ce349_127
                                if value_150.tag != 33:
                                    raise PortableFault(1, None)
                                value_151 = value_150._read(0)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l3726_9d3c5b6680_138
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, value_152, value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_148, value_149, value_156)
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
                                value_158 = local_t2p_l3724_aeb2fec6c3_121
                                value_159 = _storage._copy_722c8d56560652(value_158, False)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell("writable")
                                _stmt_stack[-1].append(value_161)
                                value_162 = True
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, value_161, value_164)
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
                                value_166 = local_t2p_l3724_aeb2fec6c3_121
                                value_167 = _storage._copy_722c8d56560652(value_166, False)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell("enumerable")
                                _stmt_stack[-1].append(value_169)
                                value_170 = True
                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_168, value_169, value_172)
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
                                value_174 = local_t2p_l3724_aeb2fec6c3_121
                                value_175 = _storage._copy_722c8d56560652(value_174, False)
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell("configurable")
                                _stmt_stack[-1].append(value_177)
                                value_178 = True
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_176, value_177, value_180)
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
                                value_182 = local_t2p_l3724_aeb2fec6c3_121
                                value_183 = _storage._copy_722c8d56560652(value_182, False)
                                _roots.operands[0].append(value_183)
                                return value_183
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
                value_184 = local_t2p_l3725_272d9ce349_127
                value_185 = _storage._read_tag_bd2038ed2e069f(value_184, _roots.operands[-1])
                value_186 = value_185 == 30
                value_187 = value_186
                if value_186:
                    value_188 = local_t2p_l3719_cfd931711f_15
                    value_189 = _storage._read_tag_722c8d56560652(value_188, _roots.operands[-1])
                    value_190 = value_189 == 4
                    value_187 = value_190
                if value_187:
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l3725_272d9ce349_127
                        if value_191.tag != 30:
                            raise PortableFault(1, None)
                        value_192 = value_191._read(1)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l3719_cfd931711f_15
                        if value_194.tag != 4:
                            raise PortableFault(1, None)
                        value_195 = value_194._read(0)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_193, value_196)
                        local_t2p_l3727_18fc6cadb8_197 = value_197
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
                        value_199 = local_t2p_l3727_18fc6cadb8_197
                        value_200 = value_199 < 0.0
                        if value_200:
                            try:
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_201)
                                return value_201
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
                        value_202 = local_t2p_l3724_aeb2fec6c3_121
                        value_203 = _storage._copy_722c8d56560652(value_202, False)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell("value")
                        _stmt_stack[-1].append(value_205)
                        value_206 = local_t2p_l3725_272d9ce349_127
                        if value_206.tag != 30:
                            raise PortableFault(1, None)
                        value_207 = value_206._read(0)
                        _stmt_stack[-1].append(value_207)
                        if value_207 is None:
                            raise PortableFault(1, None)
                        value_208 = value_207.get()
                        _stmt_stack[-1].append(value_208)
                        value_209 = local_t2p_l3727_18fc6cadb8_197
                        value_210 = value_209
                        if math.isnan(value_210):
                            value_210 = 0
                        elif math.isinf(value_210):
                            value_210 = ((1 << 64) - 1) if value_210 > 0 else 0
                        else:
                            value_210 = int(value_210)
                        value_211 = int(value_210) & ((1 << 64) - 1)
                        if value_211 < 0 or value_211 >= len(value_208.cells):
                            raise PortableFault(1, None)
                        value_212 = value_208.cells[value_211].get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(True)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_213, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_204, value_205, value_216)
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
                        value_218 = local_t2p_l3724_aeb2fec6c3_121
                        value_219 = _storage._copy_722c8d56560652(value_218, False)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("writable")
                        _stmt_stack[-1].append(value_221)
                        value_222 = True
                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_222,))
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_220, value_221, value_224)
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
                        value_226 = local_t2p_l3724_aeb2fec6c3_121
                        value_227 = _storage._copy_722c8d56560652(value_226, False)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_229)
                        value_230 = True
                        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_230,))
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, value_229, value_232)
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
                        value_234 = local_t2p_l3724_aeb2fec6c3_121
                        value_235 = _storage._copy_722c8d56560652(value_234, False)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell("configurable")
                        _stmt_stack[-1].append(value_237)
                        value_238 = False
                        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_238,))
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_236, value_237, value_240)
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
                        value_242 = local_t2p_l3724_aeb2fec6c3_121
                        value_243 = _storage._copy_722c8d56560652(value_242, False)
                        _roots.operands[0].append(value_243)
                        return value_243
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
                value_244 = local_t2p_l3725_272d9ce349_127
                value_245 = _storage._read_tag_bd2038ed2e069f(value_244, _roots.operands[-1])
                value_246 = value_245 == 3
                value_247 = value_246
                if value_246:
                    value_248 = local_t2p_l3719_cfd931711f_15
                    value_249 = _storage._read_tag_722c8d56560652(value_248, _roots.operands[-1])
                    value_250 = value_249 == 4
                    value_247 = value_250
                value_251 = value_247
                if value_247:
                    value_252 = local_t2p_l3719_cfd931711f_15
                    if value_252.tag != 4:
                        raise PortableFault(1, None)
                    value_253 = value_252._read(0)
                    value_254 = value_253 == "length"
                    value_255 = value_254
                    if not value_254:
                        value_256 = local_t2p_l3719_cfd931711f_15
                        if value_256.tag != 4:
                            raise PortableFault(1, None)
                        value_257 = value_256._read(0)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_258)
                        value_260 = value_259 >= 0.0
                        value_261 = value_260
                        if value_260:
                            value_262 = local_t2p_l3719_cfd931711f_15
                            if value_262.tag != 4:
                                raise PortableFault(1, None)
                            value_263 = value_262._read(0)
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_264)
                            value_266 = local_t2p_l3725_272d9ce349_127
                            if value_266.tag != 3:
                                raise PortableFault(1, None)
                            value_267 = value_266._read(0)
                            _stmt_stack[-1].append(value_267)
                            if value_267 is None:
                                raise PortableFault(1, None)
                            value_268 = value_267.get()
                            _stmt_stack[-1].append(value_268)
                            value_269 = len(value_268.cells)
                            value_270 = int(value_269) & ((1 << 64) - 1)
                            value_271 = float(value_270)
                            value_272 = value_265 < value_271
                            value_261 = value_272
                        value_273 = value_261
                        if value_261:
                            value_274 = local_t2p_l3725_272d9ce349_127
                            if value_274.tag != 3:
                                raise PortableFault(1, None)
                            value_275 = value_274._read(1)
                            _stmt_stack[-1].append(value_275)
                            if value_275 is None:
                                raise PortableFault(1, None)
                            value_276 = value_275.get()
                            _stmt_stack[-1].append(value_276)
                            value_277 = local_t2p_l3719_cfd931711f_15
                            if value_277.tag != 4:
                                raise PortableFault(1, None)
                            value_278 = value_277._read(0)
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_279)
                            value_281 = value_280
                            if math.isnan(value_281):
                                value_281 = 0
                            elif math.isinf(value_281):
                                value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                            else:
                                value_281 = int(value_281)
                            value_282 = int(value_281) & ((1 << 64) - 1)
                            if value_282 < 0 or value_282 >= len(value_276.cells):
                                raise PortableFault(1, None)
                            value_283 = value_276.cells[value_282].get()
                            value_273 = value_283
                        value_255 = value_273
                    value_251 = value_255
                if value_251:
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l3724_aeb2fec6c3_121
                        value_285 = _storage._copy_722c8d56560652(value_284, False)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell("value")
                        _stmt_stack[-1].append(value_287)
                        value_288 = local_t2p_l3719_cfd931711f_15
                        if value_288.tag != 4:
                            raise PortableFault(1, None)
                        value_289 = value_288._read(0)
                        value_290 = value_289 == "length"
                        if value_290:
                            value_292 = local_t2p_l3725_272d9ce349_127
                            if value_292.tag != 3:
                                raise PortableFault(1, None)
                            value_293 = value_292._read(2)
                            _stmt_stack[-1].append(value_293)
                            if value_293 is None:
                                raise PortableFault(1, None)
                            value_294 = value_293.get()
                            _stmt_stack[-1].append(value_294)
                            value_295 = (value_294._fields[0].get() if value_294._addressed & (1 << 0) else value_294._fields[0])
                            value_296 = value_295
                            value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_296,))
                            _stmt_stack[-1].append(value_297)
                            value_291 = value_297
                        else:
                            value_298 = local_t2p_l3725_272d9ce349_127
                            if value_298.tag != 3:
                                raise PortableFault(1, None)
                            value_299 = value_298._read(0)
                            _stmt_stack[-1].append(value_299)
                            if value_299 is None:
                                raise PortableFault(1, None)
                            value_300 = value_299.get()
                            _stmt_stack[-1].append(value_300)
                            value_301 = local_t2p_l3719_cfd931711f_15
                            if value_301.tag != 4:
                                raise PortableFault(1, None)
                            value_302 = value_301._read(0)
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_303)
                            value_305 = value_304
                            if math.isnan(value_305):
                                value_305 = 0
                            elif math.isinf(value_305):
                                value_305 = ((1 << 64) - 1) if value_305 > 0 else 0
                            else:
                                value_305 = int(value_305)
                            value_306 = int(value_305) & ((1 << 64) - 1)
                            if value_306 < 0 or value_306 >= len(value_300.cells):
                                raise PortableFault(1, None)
                            value_307 = value_300.cells[value_306].get()
                            _stmt_stack[-1].append(value_307)
                            value_308 = _storage._copy_722c8d56560652(value_307, False)
                            _stmt_stack[-1].append(value_308)
                            value_291 = value_308
                        value_309 = _Cell(value_291)
                        _stmt_stack[-1].append(value_309)
                        value_310 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_286, value_287, value_309)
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
                        value_311 = local_t2p_l3724_aeb2fec6c3_121
                        value_312 = _storage._copy_722c8d56560652(value_311, False)
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell("writable")
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l3719_cfd931711f_15
                        if value_315.tag != 4:
                            raise PortableFault(1, None)
                        value_316 = value_315._read(0)
                        value_317 = value_316 == "length"
                        if value_317:
                            value_319 = local_t2p_l3725_272d9ce349_127
                            if value_319.tag != 3:
                                raise PortableFault(1, None)
                            value_320 = value_319._read(2)
                            _stmt_stack[-1].append(value_320)
                            if value_320 is None:
                                raise PortableFault(1, None)
                            value_321 = value_320.get()
                            _stmt_stack[-1].append(value_321)
                            value_322 = (value_321._fields[4].get() if value_321._addressed & (1 << 4) else value_321._fields[4])
                            value_318 = value_322
                        else:
                            value_323 = local_t2p_l3725_272d9ce349_127
                            if value_323.tag != 3:
                                raise PortableFault(1, None)
                            value_324 = value_323._read(2)
                            _stmt_stack[-1].append(value_324)
                            if value_324 is None:
                                raise PortableFault(1, None)
                            value_325 = value_324.get()
                            _stmt_stack[-1].append(value_325)
                            value_326 = (value_325._fields[2].get() if value_325._addressed & (1 << 2) else value_325._fields[2])
                            value_327 = not (value_326)
                            value_318 = value_327
                        value_328 = value_318
                        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_328,))
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_313, value_314, value_330)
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
                        value_332 = local_t2p_l3724_aeb2fec6c3_121
                        value_333 = _storage._copy_722c8d56560652(value_332, False)
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_335)
                        value_336 = local_t2p_l3719_cfd931711f_15
                        if value_336.tag != 4:
                            raise PortableFault(1, None)
                        value_337 = value_336._read(0)
                        value_338 = value_337 != "length"
                        value_339 = value_338
                        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_339,))
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_334, value_335, value_341)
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
                        value_343 = local_t2p_l3724_aeb2fec6c3_121
                        value_344 = _storage._copy_722c8d56560652(value_343, False)
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("configurable")
                        _stmt_stack[-1].append(value_346)
                        value_347 = local_t2p_l3719_cfd931711f_15
                        if value_347.tag != 4:
                            raise PortableFault(1, None)
                        value_348 = value_347._read(0)
                        value_349 = value_348 != "length"
                        value_350 = value_349
                        if value_349:
                            value_351 = local_t2p_l3725_272d9ce349_127
                            if value_351.tag != 3:
                                raise PortableFault(1, None)
                            value_352 = value_351._read(2)
                            _stmt_stack[-1].append(value_352)
                            if value_352 is None:
                                raise PortableFault(1, None)
                            value_353 = value_352.get()
                            _stmt_stack[-1].append(value_353)
                            value_354 = (value_353._fields[3].get() if value_353._addressed & (1 << 3) else value_353._fields[3])
                            value_355 = not (value_354)
                            value_350 = value_355
                        value_356 = value_350
                        value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_356,))
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_345, value_346, value_358)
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
                        value_360 = local_t2p_l3724_aeb2fec6c3_121
                        value_361 = _storage._copy_722c8d56560652(value_360, False)
                        _roots.operands[0].append(value_361)
                        return value_361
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
                value_362 = local_t2p_l3723_a1300b7e6f_119
                value_363 = value_362 < 0.0
                if value_363:
                    try:
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_364)
                        return value_364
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
                value_365 = local_t2p_l3718_ae1a8eee94_8
                if value_365.tag != 7:
                    raise PortableFault(1, None)
                value_366 = value_365._read(0)
                if value_366 is None:
                    raise PortableFault(1, None)
                value_367 = value_366.get()
                value_368 = (value_367._fields[3].get() if value_367._addressed & (1 << 3) else value_367._fields[3])
                if value_368 is None:
                    raise PortableFault(1, None)
                value_369 = value_368.get()
                value_370 = local_t2p_l3723_a1300b7e6f_119
                value_371 = value_370
                if math.isnan(value_371):
                    value_371 = 0
                elif math.isinf(value_371):
                    value_371 = ((1 << 64) - 1) if value_371 > 0 else 0
                else:
                    value_371 = int(value_371)
                value_372 = int(value_371) & ((1 << 64) - 1)
                if value_372 < 0 or value_372 >= len(value_369.cells):
                    raise PortableFault(1, None)
                value_373 = value_369.cells[value_372].get()
                local_t2p_l3728_b228c706fa_373 = value_373
                _roots.scopes[-1].append(local_t2p_l3728_b228c706fa_373)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_375 = local_t2p_l3718_ae1a8eee94_8
                if value_375.tag != 7:
                    raise PortableFault(1, None)
                value_376 = value_375._read(0)
                _stmt_stack[-1].append(value_376)
                value_377 = _Cell(value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = local_t2p_l3728_b228c706fa_373
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_377, value_379)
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
                value_381 = local_t2p_l3728_b228c706fa_373
                if value_381 is None:
                    raise PortableFault(1, None)
                value_382 = value_381.get()
                _stmt_stack[-1].append(value_382)
                value_383 = (value_382._fields[8].get() if value_382._addressed & (1 << 8) else value_382._fields[8])
                value_384 = value_383 != ""
                if value_384:
                    _stmt_stack.append([])
                    try:
                        value_385 = local_t2p_l3728_b228c706fa_373
                        if value_385 is None:
                            raise PortableFault(1, None)
                        value_386 = value_385.get()
                        _stmt_stack[-1].append(value_386)
                        value_387 = (value_386._fields[8].get() if value_386._addressed & (1 << 8) else value_386._fields[8])
                        value_388 = value_387 + " needs its original builtin descriptor protocol"
                        value_389 = "t2p: " + value_388
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_390)
                        _stmt_stack[-1].append(value_391)
                        _roots.operands[0].append(value_391)
                        return value_391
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
                value_392 = local_t2p_l3728_b228c706fa_373
                if value_392 is None:
                    raise PortableFault(1, None)
                value_393 = value_392.get()
                _stmt_stack[-1].append(value_393)
                value_394 = (value_393._fields[4].get() if value_393._addressed & (1 << 4) else value_393._fields[4])
                if value_394:
                    _stmt_stack.append([])
                    try:
                        value_395 = local_t2p_l3724_aeb2fec6c3_121
                        value_396 = _storage._copy_722c8d56560652(value_395, False)
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell("get")
                        _stmt_stack[-1].append(value_398)
                        value_399 = local_t2p_l3728_b228c706fa_373
                        if value_399 is None:
                            raise PortableFault(1, None)
                        value_400 = value_399.get()
                        _stmt_stack[-1].append(value_400)
                        value_401 = (value_400._fields[2].get() if value_400._addressed & (1 << 2) else value_400._fields[2])
                        _stmt_stack[-1].append(value_401)
                        value_402 = _storage._copy_722c8d56560652(value_401, False)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_397, value_398, value_403)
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
                        value_405 = local_t2p_l3724_aeb2fec6c3_121
                        value_406 = _storage._copy_722c8d56560652(value_405, False)
                        _stmt_stack[-1].append(value_406)
                        value_407 = _Cell(value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell("set")
                        _stmt_stack[-1].append(value_408)
                        value_409 = local_t2p_l3728_b228c706fa_373
                        if value_409 is None:
                            raise PortableFault(1, None)
                        value_410 = value_409.get()
                        _stmt_stack[-1].append(value_410)
                        value_411 = (value_410._fields[3].get() if value_410._addressed & (1 << 3) else value_410._fields[3])
                        _stmt_stack[-1].append(value_411)
                        value_412 = _storage._copy_722c8d56560652(value_411, False)
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_407, value_408, value_413)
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
                        value_415 = local_t2p_l3724_aeb2fec6c3_121
                        value_416 = _storage._copy_722c8d56560652(value_415, False)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell(value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell("value")
                        _stmt_stack[-1].append(value_418)
                        value_419 = local_t2p_l3718_ae1a8eee94_8
                        if value_419.tag != 7:
                            raise PortableFault(1, None)
                        value_420 = value_419._read(0)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = local_t2p_l3728_b228c706fa_373
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_421, value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_417, value_418, value_425)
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
                        value_427 = local_t2p_l3724_aeb2fec6c3_121
                        value_428 = _storage._copy_722c8d56560652(value_427, False)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = _Cell("writable")
                        _stmt_stack[-1].append(value_430)
                        value_431 = local_t2p_l3728_b228c706fa_373
                        if value_431 is None:
                            raise PortableFault(1, None)
                        value_432 = value_431.get()
                        _stmt_stack[-1].append(value_432)
                        value_433 = (value_432._fields[6].get() if value_432._addressed & (1 << 6) else value_432._fields[6])
                        value_434 = value_433
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_434,))
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_429, value_430, value_436)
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
                value_438 = local_t2p_l3724_aeb2fec6c3_121
                value_439 = _storage._copy_722c8d56560652(value_438, False)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell("enumerable")
                _stmt_stack[-1].append(value_441)
                value_442 = local_t2p_l3728_b228c706fa_373
                if value_442 is None:
                    raise PortableFault(1, None)
                value_443 = value_442.get()
                _stmt_stack[-1].append(value_443)
                value_444 = (value_443._fields[5].get() if value_443._addressed & (1 << 5) else value_443._fields[5])
                value_445 = value_444
                value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_445,))
                _stmt_stack[-1].append(value_446)
                value_447 = _Cell(value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_440, value_441, value_447)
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
                value_449 = local_t2p_l3724_aeb2fec6c3_121
                value_450 = _storage._copy_722c8d56560652(value_449, False)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell("configurable")
                _stmt_stack[-1].append(value_452)
                value_453 = local_t2p_l3728_b228c706fa_373
                if value_453 is None:
                    raise PortableFault(1, None)
                value_454 = value_453.get()
                _stmt_stack[-1].append(value_454)
                value_455 = (value_454._fields[7].get() if value_454._addressed & (1 << 7) else value_454._fields[7])
                value_456 = value_455
                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_456,))
                _stmt_stack[-1].append(value_457)
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_451, value_452, value_458)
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
                value_460 = local_t2p_l3724_aeb2fec6c3_121
                value_461 = _storage._copy_722c8d56560652(value_460, False)
                _roots.operands[0].append(value_461)
                return value_461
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

_linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8 = False
def fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, local_t2p_l3819_ca2b5f0600_0):
    "Generated function: fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8"
    global _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8 = True
    with state._heap.frame(state, (local_t2p_l3819_ca2b5f0600_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3819_ca2b5f0600_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754 = False
def fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754(state, local_t2p_l3824_a277c311b8_0, local_t2p_l3825_5ebcbcdda4_1):
    "Generated function: fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754"
    global _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754 = True
    with state._heap.frame(state, (local_t2p_l3824_a277c311b8_0, local_t2p_l3825_5ebcbcdda4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3825_5ebcbcdda4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3826_5c914413ce_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3826_5c914413ce_6)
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
                value_8 = local_t2p_l3826_5c914413ce_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_10)
                if value_11:
                    try:
                        value_12 = local_t2p_l3826_5c914413ce_6
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _roots.operands[0].append(value_13)
                        return value_13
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
                value_14 = local_t2p_l3826_5c914413ce_6
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 7
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l3826_5c914413ce_6
                    if value_18.tag != 7:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._read_tag_bd2038ed2e069f(value_21, _roots.operands[-1])
                    value_23 = value_22 == 1
                    value_17 = value_23
                if value_17:
                    value_24 = "'preventExtensions' on proxy: trap returned falsish"
                else:
                    value_24 = "Cannot prevent extensions"
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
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

_linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c = False
def fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c(state, local_t2p_l3872_e74b92c07b_0, local_t2p_l3873_eddbc3eac8_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c"
    global _linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsDeleteKey_354848____bebc8b4c7c = True
    with state._heap.frame(state, (local_t2p_l3872_e74b92c07b_0, local_t2p_l3873_eddbc3eac8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3872_e74b92c07b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3873_eddbc3eac8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_5, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d = False
def fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d(state, local_t2p_l3963_092daa4553_0, local_t2p_l3964_990294b1eb_1):
    "Generated function: fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d"
    global _linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayConstruct_365985____f7a4172c8d = True
    with state._heap.frame(state, (local_t2p_l3963_092daa4553_0, local_t2p_l3964_990294b1eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l3965_c874aba7df_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l3965_c874aba7df_3)
                    value_6 = value_5
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3966_f57b819e72_8 = _roots.bind(_Cell(value_8))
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
            with _roots.heap.statement_context:
                value_10 = local_t2p_l3964_990294b1eb_1.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 1.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l3964_990294b1eb_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = 0.0
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    if value_20 < 0 or value_20 >= len(value_18.cells):
                        raise PortableFault(1, None)
                    value_21 = value_18.cells[value_20].get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                    value_23 = value_22 == 3
                    value_16 = value_23
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l3964_990294b1eb_1.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = 0.0
                        if math.isnan(value_26):
                            value_26 = 0
                        elif math.isinf(value_26):
                            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                        else:
                            value_26 = int(value_26)
                        value_27 = int(value_26) & ((1 << 64) - 1)
                        if value_27 < 0 or value_27 >= len(value_25.cells):
                            raise PortableFault(1, None)
                        value_28 = value_25.cells[value_27].get()
                        _stmt_stack[-1].append(value_28)
                        if value_28.tag != 3:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l3966_f57b819e72_8.value = _storage._store_722c8d56560652(local_t2p_l3966_f57b819e72_8.value, value_31)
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = _Vector([], 0)
                                    local_t2p_l3967_1706607112_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l3967_1706607112_32)
                                value_35 = value_34
                            local_t2p_l3968_2f17905c87_35 = _roots.bind(_Cell(value_35))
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
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3969_46a3f15e86_36 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_38 = local_t2p_l3969_46a3f15e86_36
                                        value_39 = local_t2p_l3964_990294b1eb_1.get()
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_41 = len(value_40.cells)
                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                        value_43 = float(value_42)
                                        value_44 = value_38 < value_43
                                        value_45 = value_44
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_45:
                                        break
                                    try:
                                        def value_46():
                                            nonlocal local_t2p_l3969_46a3f15e86_36
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l3968_2f17905c87_35.get()
                                                _stmt_stack[-1].append(value_47)
                                                if value_47 is None:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47.get()
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l3964_990294b1eb_1.get()
                                                _stmt_stack[-1].append(value_49)
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l3969_46a3f15e86_36
                                                value_52 = value_51
                                                if math.isnan(value_52):
                                                    value_52 = 0
                                                elif math.isinf(value_52):
                                                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                                else:
                                                    value_52 = int(value_52)
                                                value_53 = int(value_52) & ((1 << 64) - 1)
                                                if value_53 < 0 or value_53 >= len(value_50.cells):
                                                    raise PortableFault(1, None)
                                                value_54 = value_50.cells[value_53].get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = value_48.capacity
                                                try:
                                                    value_48.cells.append(_Cell(value_55))
                                                    value_57 = len(value_48.cells)
                                                    value_48.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                                    if value_48.capacity != value_56:
                                                        value_48.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_46()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_58():
                                            nonlocal local_t2p_l3969_46a3f15e86_36
                                            try:
                                                value_59 = local_t2p_l3969_46a3f15e86_36
                                                value_60 = value_59 + 1.0
                                                local_t2p_l3969_46a3f15e86_36 = value_60
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l3968_2f17905c87_35.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_62)
                            _stmt_stack[-1].append(value_63)
                            local_t2p_l3966_f57b819e72_8.value = _storage._store_722c8d56560652(local_t2p_l3966_f57b819e72_8.value, value_63)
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
                value_64 = local_t2p_l3963_092daa4553_0.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _storage._read_tag_722c8d56560652(value_64, _roots.operands[-1])
                value_66 = value_65 == 7
                value_67 = value_66
                if value_66:
                    value_68 = local_t2p_l3966_f57b819e72_8.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _storage._read_tag_722c8d56560652(value_68, _roots.operands[-1])
                    value_70 = value_69 == 7
                    value_67 = value_70
                if value_67:
                    try:
                        value_71 = None
                        try:
                            value_73 = local_t2p_l3963_092daa4553_0.get()
                            if value_73.tag != 7:
                                raise PortableFault(1, None)
                            value_74 = value_73._read(0)
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_72 = value_75
                        except PortableFault as value_76:
                            value_71 = value_76
                            value_72 = None
                        value_77 = local_t2p_l3966_f57b819e72_8.get()
                        if value_77.tag != 7:
                            raise PortableFault(1, None)
                        value_78 = value_77._read(0)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                        value_81 = _storage._copy_bd2038ed2e069f(value_80, False)
                        if value_71 is not None:
                            raise value_71
                        value_72._cell(6).value = _storage._store_bd2038ed2e069f(value_72._cell(6).value, value_81)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_82 = local_t2p_l3963_092daa4553_0.get()
                        value_83 = _storage._copy_722c8d56560652(value_82, False)
                        _roots.operands[0].append(value_83)
                        return value_83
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
                value_84 = local_t2p_l3966_f57b819e72_8.get()
                value_85 = _storage._copy_722c8d56560652(value_84, False)
                _roots.operands[0].append(value_85)
                return value_85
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

def fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, local_t2p_l4072_bce473fbbd_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4072_bce473fbbd_0.get()
            value_3 = local_t2p_l4072_bce473fbbd_0.get()
            value_4 = value_2 == value_3
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l4072_bce473fbbd_0.get()
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 != value_7
                value_5 = value_8
            value_9 = value_5
            if value_5:
                value_10 = local_t2p_l4072_bce473fbbd_0.get()
                value_11 = -(1.0)
                if 0.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                else:
                    value_12 = value_11 / 0.0
                value_13 = value_10 != value_12
                value_9 = value_13
            _leaf_result = value_9
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4072_bce473fbbd_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8 = False
def fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8(state, local_t2p_l4077_db1cb06279_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8"
    global _linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8 = True
    with state._heap.frame(state, (local_t2p_l4077_db1cb06279_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4077_db1cb06279_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l4077_db1cb06279_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l4077_db1cb06279_0.get()
                        return value_9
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
                value_10 = local_t2p_l4077_db1cb06279_0.get()
                value_11 = value_10 < 0.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l4077_db1cb06279_0.get()
                    value_14 = -(0.5)
                    value_15 = value_13 >= value_14
                    value_12 = value_15
                if value_12:
                    try:
                        value_16 = -(0.0)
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
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l4077_db1cb06279_0.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_18)
                local_t2p_l4078_90c3bebfb9_19 = value_19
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
                value_21 = local_t2p_l4077_db1cb06279_0.get()
                value_22 = local_t2p_l4078_90c3bebfb9_19
                value_23 = value_21 - value_22
                value_24 = value_23 >= 0.5
                if value_24:
                    value_26 = local_t2p_l4078_90c3bebfb9_19
                    value_27 = value_26 + 1.0
                    value_25 = value_27
                else:
                    value_28 = local_t2p_l4078_90c3bebfb9_19
                    value_25 = value_28
                return value_25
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

_linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01 = False
def fn_t2p_rt_core_ts_mathClz32_380199____92f933be01(state, local_t2p_l4095_5bb7b32a6f_0, local_t2p_l4096_d157624db5_1):
    "Generated function: fn_t2p_rt_core_ts_mathClz32_380199____92f933be01"
    global _linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathClz32_380199____92f933be01 = True
    with state._heap.frame(state, (local_t2p_l4095_5bb7b32a6f_0, local_t2p_l4096_d157624db5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4096_d157624db5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_7)
                local_t2p_l4097_4d134b9bbe_8 = value_8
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
                value_10 = local_t2p_l4097_4d134b9bbe_8
                value_11 = value_10 == 0.0
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = 32.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        state._heap.poll()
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
            try:
                local_t2p_l4098_dcc7a6d101_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l4097_4d134b9bbe_8
                value_16 = value_15 < 65536.0
                if value_16:
                    try:
                        value_17 = local_t2p_l4098_dcc7a6d101_13
                        value_18 = value_17 + 16.0
                        local_t2p_l4098_dcc7a6d101_13 = value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_19 = local_t2p_l4097_4d134b9bbe_8
                        value_20 = value_19 * 65536.0
                        local_t2p_l4097_4d134b9bbe_8 = value_20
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
                value_21 = local_t2p_l4097_4d134b9bbe_8
                value_22 = value_21 < 16777216.0
                if value_22:
                    try:
                        value_23 = local_t2p_l4098_dcc7a6d101_13
                        value_24 = value_23 + 8.0
                        local_t2p_l4098_dcc7a6d101_13 = value_24
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_25 = local_t2p_l4097_4d134b9bbe_8
                        value_26 = value_25 * 256.0
                        local_t2p_l4097_4d134b9bbe_8 = value_26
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
                value_27 = local_t2p_l4097_4d134b9bbe_8
                value_28 = value_27 < 268435456.0
                if value_28:
                    try:
                        value_29 = local_t2p_l4098_dcc7a6d101_13
                        value_30 = value_29 + 4.0
                        local_t2p_l4098_dcc7a6d101_13 = value_30
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_31 = local_t2p_l4097_4d134b9bbe_8
                        value_32 = value_31 * 16.0
                        local_t2p_l4097_4d134b9bbe_8 = value_32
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
                value_33 = local_t2p_l4097_4d134b9bbe_8
                value_34 = value_33 < 1073741824.0
                if value_34:
                    try:
                        value_35 = local_t2p_l4098_dcc7a6d101_13
                        value_36 = value_35 + 2.0
                        local_t2p_l4098_dcc7a6d101_13 = value_36
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_37 = local_t2p_l4097_4d134b9bbe_8
                        value_38 = value_37 * 4.0
                        local_t2p_l4097_4d134b9bbe_8 = value_38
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
                value_39 = local_t2p_l4097_4d134b9bbe_8
                value_40 = value_39 < 2147483648.0
                if value_40:
                    try:
                        value_41 = local_t2p_l4098_dcc7a6d101_13
                        value_42 = value_41 + 1.0
                        local_t2p_l4098_dcc7a6d101_13 = value_42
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
                value_43 = local_t2p_l4098_dcc7a6d101_13
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                _stmt_stack[-1].append(value_45)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210 = False
def fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210(state, local_t2p_l4324_a48a89fd0f_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210"
    global _linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsEnqueueJob_405490____8325a14210 = True
    with state._heap.frame(state, (local_t2p_l4324_a48a89fd0f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmJobs_404568____41d463a9a7.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l4324_a48a89fd0f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_3.capacity
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = len(value_3.cells)
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891 = False
def fn_t2p_rt_core_ts_t2p_top_409250____26ef966891(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409250____26ef966891"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409250____26ef966891 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(8).value = "String"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce = False
def fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce(state):
    "Generated function: fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce"
    global _linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringGlobalCache_15225___3d6d3451ce = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832 = False
def fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832(state):
    "Generated function: fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832"
    global _linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stackGetter_107438___init_4ee2c5a832 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec = False
def fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec(state):
    "Generated function: fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec"
    global _linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolGlobalCache_116439__2eea7a28ec = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_indexedText_162159___init_3314aa08a6(state) -> str:
    "Generated function: fn_t2p_rt_core_ts_indexedText_162159___init_3314aa08a6"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = ""
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a = False
def fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_272469_done___ini_06fba2ee4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53 = False
def fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_272747_done___ini_b5f52dad53 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272747____c02c70c23e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377 = False
def fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273207_done___ini_7974980377 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a(state)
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

def fn_t2p_rt_core_ts_t2p_top_273303_done___ini_f17bd14ad7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273303_done___ini_f17bd14ad7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_273303____af64a50b22(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e = False
def fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2 = False
def fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_274914_done___ini_7fb7f9cbc2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_274914____15bd270517(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420 = False
def fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_276511_done___ini_d450927420 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe(state)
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

_linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8 = False
def fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8(state):
    "Generated function: fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8"
    global _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2769_a7b638fce8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_2)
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

def fn_t2p_rt_core_ts_realmHostInstalled_404937_808381be74(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmHostInstalled_404937_808381be74"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c47b14128 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c47b14128(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c47b14128"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c47b14128, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c47b14128:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3c47b14128 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5706b92093 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5706b92093(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5706b92093"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5706b92093, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5706b92093:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5706b92093 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_errorPrototype_103797___i_1490d87235(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e75e871202 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e75e871202(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e75e871202"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e75e871202, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e75e871202:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e75e871202 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_errorStacks_106021___init_15e967c118(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_18ddf2ea3e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_18ddf2ea3e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_18ddf2ea3e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_18ddf2ea3e, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_18ddf2ea3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_18ddf2ea3e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_wellKnownSymbols_116292___9ff3a246d8(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b870f327e0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b870f327e0(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b870f327e0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b870f327e0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b870f327e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_b870f327e0 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3379baf01d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3379baf01d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3379baf01d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3379baf01d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3379baf01d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3379baf01d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_272379_done___ini_5c57a17a63(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93b11bfe3f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93b11bfe3f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93b11bfe3f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93b11bfe3f, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93b11bfe3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_93b11bfe3f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fbedf74c3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fbedf74c3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fbedf74c3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fbedf74c3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fbedf74c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1fbedf74c3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5670445d3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5670445d3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5670445d3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5670445d3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5670445d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5670445d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_273617_done___ini_d0cb8f48b1(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_09ca585451 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_09ca585451(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_09ca585451"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_09ca585451, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_09ca585451:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_09ca585451 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_274605_done___ini_0c6cf78f83(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b361535c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b361535c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b361535c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b361535c, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b361535c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_20b361535c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275971_done___ini_cd044a0454(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_db0e54471d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_db0e54471d(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_db0e54471d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_db0e54471d, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_db0e54471d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_db0e54471d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7(state)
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
