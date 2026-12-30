# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af = False
def fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af(state):
    "Generated function: fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af"
    global _linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_executionScope_2295____c13518979b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34 = False
def fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34(state, local_t2p_l26_3953cfda15_0):
    "Generated function: fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34"
    global _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_2493_beb2d0ea34 = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_executionScope_2295____c13518979b.get()
                local_t2p_l27_bbe1d21ecf_2 = value_2
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l26_3953cfda15_0.get()
                state.global_t2p_rt_core_ts_executionScope_2295____c13518979b.value = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l27_bbe1d21ecf_2
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f = False
def fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f"
    global _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_18dc166c3f = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l58_6c79e4146d_2.get()
                    value_9 = value_8 < 0.0
                    value_7 = value_9
                if value_7:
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
                value_10 = local_t2p_l56_3eec12e389_0.get()
                if value_10.tag != 7:
                    raise PortableFault(1, None)
                value_11 = value_10._read(0)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = _storage._copy_1ace6f09ebc9cd(value_13, False)
                local_t2p_l59_1390630493_14 = value_14
                _roots.scopes[-1].append(local_t2p_l59_1390630493_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l59_1390630493_14
                value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                value_18 = value_17 != 4
                if value_18:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l60_9f8a8b22eb_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l60_9f8a8b22eb_19)
                    value_22 = value_21
                local_t2p_l61_2f58a2b6a6_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_24)
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = value_24._read(0)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("length")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l58_6c79e4146d_2.get()
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                _stmt_stack[-1].append(value_30)
                state._heap.poll()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_26, value_27, value_31, value_32, value_33, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_36)
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("name")
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l57_b6d032597d_1.get()
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                _stmt_stack[-1].append(value_42)
                state._heap.poll()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_38, value_39, value_43, value_44, value_45, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_48)
                if value_48.tag != 7:
                    raise PortableFault(1, None)
                value_49 = value_48._read(0)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("length")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_50, value_51)
                local_t2p_l62_b3013a9588_52 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_54)
                if value_54.tag != 7:
                    raise PortableFault(1, None)
                value_55 = value_54._read(0)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("name")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_56, value_57)
                local_t2p_l63_db453540ac_58 = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l61_2f58a2b6a6_22.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_62)
                if value_62.tag != 7:
                    raise PortableFault(1, None)
                value_63 = value_62._read(0)
                _stmt_stack[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[3].get() if value_64._addressed & (1 << 3) else value_64._fields[3])
                _stmt_stack[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l62_b3013a9588_52
                value_68 = value_67
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_69 < 0 or value_69 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_70 = value_66.cells[value_69].get()
                _stmt_stack[-1].append(value_70)
                value_71 = value_61.capacity
                try:
                    value_61.cells.append(_Cell(value_70))
                    value_72 = len(value_61.cells)
                    value_61.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                    if value_61.capacity != value_71:
                        value_61.owner = object()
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
                value_73 = local_t2p_l61_2f58a2b6a6_22.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_75)
                if value_75.tag != 7:
                    raise PortableFault(1, None)
                value_76 = value_75._read(0)
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l63_db453540ac_58
                value_81 = value_80
                if math.isnan(value_81):
                    value_81 = 0
                elif math.isinf(value_81):
                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                else:
                    value_81 = int(value_81)
                value_82 = int(value_81) & ((1 << 64) - 1)
                if value_82 < 0 or value_82 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_83 = value_79.cells[value_82].get()
                _stmt_stack[-1].append(value_83)
                value_84 = value_74.capacity
                try:
                    value_74.cells.append(_Cell(value_83))
                    value_85 = len(value_74.cells)
                    value_74.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                    if value_74.capacity != value_84:
                        value_74.owner = object()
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l64_adcd6ff785_85 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_87 = local_t2p_l64_adcd6ff785_85
                            value_88 = local_t2p_l56_3eec12e389_0.get()
                            if value_88.tag != 7:
                                raise PortableFault(1, None)
                            value_89 = value_88._read(0)
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89.get()
                            value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            value_93 = len(value_92.cells)
                            value_94 = int(value_93) & ((1 << 64) - 1)
                            value_95 = float(value_94)
                            value_96 = value_87 < value_95
                            value_97 = value_96
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_97:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_98 = local_t2p_l56_3eec12e389_0.get()
                                    if value_98.tag != 7:
                                        raise PortableFault(1, None)
                                    value_99 = value_98._read(0)
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
                                    if value_101 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_101.get()
                                    value_103 = local_t2p_l64_adcd6ff785_85
                                    value_104 = value_103
                                    if math.isnan(value_104):
                                        value_104 = 0
                                    elif math.isinf(value_104):
                                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                    else:
                                        value_104 = int(value_104)
                                    value_105 = int(value_104) & ((1 << 64) - 1)
                                    if value_105 < 0 or value_105 >= len(value_102.cells):
                                        raise PortableFault(1, None)
                                    value_106 = value_102.cells[value_105].get()
                                    local_t2p_l65_f9c133897b_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_108 = local_t2p_l65_f9c133897b_106.get()
                                    _stmt_stack[-1].append(value_108)
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell("length")
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_111, value_112)
                                    value_114 = not (value_113)
                                    value_115 = value_114
                                    if value_114:
                                        value_116 = local_t2p_l65_f9c133897b_106.get()
                                        _stmt_stack[-1].append(value_116)
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell("name")
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_119, value_120)
                                        value_122 = not (value_121)
                                        value_115 = value_122
                                    if value_115:
                                        def value_123():
                                            nonlocal local_t2p_l62_b3013a9588_52, local_t2p_l63_db453540ac_58, local_t2p_l64_adcd6ff785_85
                                            with _roots.heap.statement_context:
                                                value_124 = local_t2p_l61_2f58a2b6a6_22.get()
                                                _stmt_stack[-1].append(value_124)
                                                if value_124 is None:
                                                    raise PortableFault(1, None)
                                                value_125 = value_124.get()
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = local_t2p_l65_f9c133897b_106.get()
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = value_125.capacity
                                                try:
                                                    value_125.cells.append(_Cell(value_126))
                                                    value_128 = len(value_125.cells)
                                                    value_125.capacity = value_127 if value_128 <= value_127 else max(value_128, max(1, value_127 * 2))
                                                    if value_125.capacity != value_127:
                                                        value_125.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_123()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_129 = local_t2p_l64_adcd6ff785_85
                                value_130 = value_129 + 1.0
                                local_t2p_l64_adcd6ff785_85 = value_130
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
                value_131 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_131)
                if value_131.tag != 7:
                    raise PortableFault(1, None)
                value_132 = value_131._read(0)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l61_2f58a2b6a6_22.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsReplaceProperties_4673__500cf1ac78(state, value_133, value_135)
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = None
                try:
                    value_139 = local_t2p_l56_3eec12e389_0.get()
                    if value_139.tag != 7:
                        raise PortableFault(1, None)
                    value_140 = value_139._read(0)
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140.get()
                    value_138 = value_141
                except PortableFault as value_142:
                    value_137 = value_142
                    value_138 = None
                value_143 = local_t2p_l57_b6d032597d_1.get()
                value_144 = _Cell(value_143)
                value_145 = local_t2p_l59_1390630493_14
                if value_145.tag != 4:
                    raise PortableFault(1, None)
                value_146 = value_145.cells[1].get()
                value_147 = _Cell(value_146)
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(9, [value_144, value_147])
                if value_137 is not None:
                    raise value_137
                value_138._cell(5).value = _storage._store_1ace6f09ebc9cd(value_138._cell(5).value, value_148)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8 = False
def fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1):
    "Generated function: fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8"
    global _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8 = True
    with state._heap.frame(state, (local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l138_ca7e7b6362_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: symbol property inventory needs an object")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
                value_8 = local_t2p_l138_ca7e7b6362_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[12].get() if value_10._addressed & (1 << 12) else value_10._fields[12])
                local_t2p_l140_e536a2cffc_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l138_ca7e7b6362_0.get()
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                value_17 = _storage._copy_1ace6f09ebc9cd(value_16, False)
                local_t2p_l141_870182163f_17 = value_17
                _roots.scopes[-1].append(local_t2p_l141_870182163f_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l141_870182163f_17
                value_20 = _storage._read_tag_1ace6f09ebc9cd(value_19, _roots.operands[-1])
                value_21 = value_20 == 32
                if value_21:
                    try:
                        value_22 = local_t2p_l141_870182163f_17
                        if value_22.tag != 32:
                            raise PortableFault(1, None)
                        value_23 = value_22.cells[5].get()
                        local_t2p_l140_e536a2cffc_11.value = value_23
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l138_ca7e7b6362_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[10].get() if value_26._addressed & (1 << 10) else value_26._fields[10])
                        value_28 = value_27 == ""
                        if value_28:
                            _stmt_stack.append([])
                            try:
                                value_29 = _Cell("t2p: symbol property inventory needs an explicit native boundary")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l142_7614050236_30 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l142_7614050236_30
                            value_33 = local_t2p_l139_5521bc3a57_1.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = len(value_34.cells)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            value_37 = float(value_36)
                            value_38 = value_32 < value_37
                            value_39 = value_38
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_39:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_40 = local_t2p_l139_5521bc3a57_1.get()
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = local_t2p_l142_7614050236_30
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
                                    local_t2p_l143_6d81c35155_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l143_6d81c35155_45.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = value_47.tag
                                    value_49 = value_48 != 6
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l142_7614050236_30
                                            _stmt_stack.append([])
                                            try:
                                                value_51 = _Cell("t2p: native symbol inventory needs Symbol identities")
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_51)
                                                _stmt_stack[-1].append(value_52)
                                                _roots.operands[0].append(value_52)
                                                return (value_52,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_50()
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
                                with _roots.heap.statement_context:
                                    value_53 = local_t2p_l140_e536a2cffc_11.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l143_6d81c35155_45.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e(state, value_54, value_56)
                                    value_58 = not (value_57)
                                    if value_58:
                                        def value_59():
                                            nonlocal local_t2p_l142_7614050236_30
                                            with _roots.heap.statement_context:
                                                value_60 = local_t2p_l140_e536a2cffc_11.get()
                                                _stmt_stack[-1].append(value_60)
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = local_t2p_l143_6d81c35155_45.get()
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = value_61.capacity
                                                try:
                                                    value_61.cells.append(_Cell(value_62))
                                                    value_64 = len(value_61.cells)
                                                    value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                                    if value_61.capacity != value_63:
                                                        value_61.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_59()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l142_7614050236_30
                                value_66 = value_65 + 1.0
                                local_t2p_l142_7614050236_30 = value_66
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
                value_67 = local_t2p_l138_ca7e7b6362_0.get()
                _roots.operands[0].append(value_67)
                return value_67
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

_linked_fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e = False
def fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e"
    global _linked_fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_knownSymbolKey_24300____57adb6ad0e = True
    with state._heap.frame(state, (local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l146_e0c98ecf34_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l146_e0c98ecf34_2
                            value_5 = local_t2p_l144_afba9a0f90_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l144_afba9a0f90_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l146_e0c98ecf34_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l145_0cd52f4c23_1.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_18, value_20)
                                if value_21:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l146_e0c98ecf34_2
                                value_23 = value_22 + 1.0
                                local_t2p_l146_e0c98ecf34_2 = value_23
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

_linked_fn_t2p_rt_core_ts_jsIndexedCollection_28037_7baebcb32f = False
def fn_t2p_rt_core_ts_jsIndexedCollection_28037_7baebcb32f(state, local_t2p_l183_c8ce4b4dfb_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsIndexedCollection_28037_7baebcb32f"
    global _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28037_7baebcb32f, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28037_7baebcb32f:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28037_7baebcb32f = True
    with state._heap.frame(state, (local_t2p_l183_c8ce4b4dfb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_indexedCollections_27959__587770f557.get()
                _stmt_stack[-1].append(value_2)
                value_3 = local_t2p_l183_c8ce4b4dfb_0.get()
                _stmt_stack[-1].append(value_3)
                if not isinstance(value_2, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_2.check(state._heap, value_3, 1, "t2p: invalid weak-table handle")
                value_2.set_entry(value_3, True)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26 = False
def fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26"
    global _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26 = True
    with state._heap.frame(state, (local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l280_ccb2842d97_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_7)
                        state._heap.poll()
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
                value_8 = local_t2p_l280_ccb2842d97_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_1ace6f09ebc9cd(value_11, False)
                local_t2p_l283_a60f7df81f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l283_a60f7df81f_12
                value_15 = _storage._read_tag_1ace6f09ebc9cd(value_14, _roots.operands[-1])
                value_16 = value_15 == 1
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l280_ccb2842d97_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l281_864fd093f5_1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l282_eccd916f33_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda(state, value_18, value_20, value_22)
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
                value_24 = local_t2p_l283_a60f7df81f_12
                value_25 = _storage._read_tag_1ace6f09ebc9cd(value_24, _roots.operands[-1])
                value_26 = value_25 == 30
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l281_864fd093f5_1.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28.tag
                    value_30 = value_29 == 4
                    value_27 = value_30
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l283_a60f7df81f_12
                        if value_31.tag != 30:
                            raise PortableFault(1, None)
                        value_32 = value_31.cells[1].get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l281_864fd093f5_1.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34.tag != 4:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(0)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_33, value_36)
                        local_t2p_l284_dfa7d30a39_37 = value_37
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l284_dfa7d30a39_37
                        value_40 = value_39 < 0.0
                        if value_40:
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_42)
                            state._heap.poll()
                            value_41 = value_42
                        else:
                            value_43 = local_t2p_l283_a60f7df81f_12
                            if value_43.tag != 30:
                                raise PortableFault(1, None)
                            value_44 = value_43.cells[0].get()
                            _stmt_stack[-1].append(value_44)
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l284_dfa7d30a39_37
                            value_47 = value_46
                            if math.isnan(value_47):
                                value_47 = 0
                            elif math.isinf(value_47):
                                value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                            else:
                                value_47 = int(value_47)
                            value_48 = int(value_47) & ((1 << 64) - 1)
                            if value_48 < 0 or value_48 >= len(value_45.cells):
                                raise PortableFault(1, None)
                            value_49 = value_45.cells[value_48].get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(False)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_41 = value_52
                        _roots.operands[0].append(value_41)
                        return value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l283_a60f7df81f_12
                value_54 = _storage._read_tag_1ace6f09ebc9cd(value_53, _roots.operands[-1])
                value_55 = value_54 == 3
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l281_864fd093f5_1.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57.tag
                    value_59 = value_58 == 4
                    value_56 = value_59
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l281_864fd093f5_1.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60.tag != 4:
                            raise PortableFault(1, None)
                        value_61 = value_60._read(0)
                        value_62 = value_61 == "length"
                        if value_62:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l283_a60f7df81f_12
                                if value_63.tag != 3:
                                    raise PortableFault(1, None)
                                value_64 = value_63.cells[2].get()
                                _stmt_stack[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                value_67 = value_66
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
                                _stmt_stack[-1].append(value_68)
                                state._heap.poll()
                                _roots.operands[0].append(value_68)
                                return value_68
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l281_864fd093f5_1.get()
                        _stmt_stack[-1].append(value_69)
                        if value_69.tag != 4:
                            raise PortableFault(1, None)
                        value_70 = value_69._read(0)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_71)
                        local_t2p_l285_2425caa580_72 = value_72
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l285_2425caa580_72
                        value_75 = value_74 >= 0.0
                        value_76 = value_75
                        if value_75:
                            value_77 = local_t2p_l285_2425caa580_72
                            value_78 = local_t2p_l283_a60f7df81f_12
                            if value_78.tag != 3:
                                raise PortableFault(1, None)
                            value_79 = value_78.cells[0].get()
                            _stmt_stack[-1].append(value_79)
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = len(value_80.cells)
                            value_82 = int(value_81) & ((1 << 64) - 1)
                            value_83 = float(value_82)
                            value_84 = value_77 < value_83
                            value_76 = value_84
                        value_85 = value_76
                        if value_76:
                            value_86 = local_t2p_l283_a60f7df81f_12
                            if value_86.tag != 3:
                                raise PortableFault(1, None)
                            value_87 = value_86.cells[1].get()
                            _stmt_stack[-1].append(value_87)
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l285_2425caa580_72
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
                            value_85 = value_92
                        if value_85:
                            try:
                                value_93 = local_t2p_l283_a60f7df81f_12
                                if value_93.tag != 3:
                                    raise PortableFault(1, None)
                                value_94 = value_93.cells[0].get()
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                value_96 = local_t2p_l285_2425caa580_72
                                value_97 = value_96
                                if math.isnan(value_97):
                                    value_97 = 0
                                elif math.isinf(value_97):
                                    value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                else:
                                    value_97 = int(value_97)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                if value_98 < 0 or value_98 >= len(value_95.cells):
                                    raise PortableFault(1, None)
                                value_99 = value_95.cells[value_98].get()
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
                value_100 = local_t2p_l283_a60f7df81f_12
                value_101 = _storage._read_tag_1ace6f09ebc9cd(value_100, _roots.operands[-1])
                value_102 = value_101 == 33
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l283_a60f7df81f_12
                        if value_103.tag != 33:
                            raise PortableFault(1, None)
                        value_104 = value_103.cells[0].get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l281_864fd093f5_1.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_105, value_107)
                        local_t2p_l286_8dc26dbca8_108 = value_108
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l286_8dc26dbca8_108
                        value_111 = -(2.0)
                        value_112 = value_110 != value_111
                        if value_112:
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l283_a60f7df81f_12
                                if value_113.tag != 33:
                                    raise PortableFault(1, None)
                                value_114 = value_113.cells[0].get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = local_t2p_l286_8dc26dbca8_108
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb(state, value_115, value_117)
                                _stmt_stack[-1].append(value_118)
                                _roots.operands[0].append(value_118)
                                return value_118
                            except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l280_ccb2842d97_0.get()
                if value_119.tag != 7:
                    raise PortableFault(1, None)
                value_120 = value_119._read(0)
                local_t2p_l287_01dde00aec_120 = _roots.bind(_Cell(value_120))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_122 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_122:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l287_01dde00aec_120.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l281_864fd093f5_1.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_124, value_126)
                                    local_t2p_l288_8122bdc4d3_127 = value_127
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_129 = local_t2p_l288_8122bdc4d3_127
                                    value_130 = value_129 >= 0.0
                                    if value_130:
                                        def value_131():
                                            nonlocal local_t2p_l288_8122bdc4d3_127
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_132 = local_t2p_l287_01dde00aec_120.get()
                                                    if value_132 is None:
                                                        raise PortableFault(1, None)
                                                    value_133 = value_132.get()
                                                    value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
                                                    if value_134 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134.get()
                                                    value_136 = local_t2p_l288_8122bdc4d3_127
                                                    value_137 = value_136
                                                    if math.isnan(value_137):
                                                        value_137 = 0
                                                    elif math.isinf(value_137):
                                                        value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                                    else:
                                                        value_137 = int(value_137)
                                                    value_138 = int(value_137) & ((1 << 64) - 1)
                                                    if value_138 < 0 or value_138 >= len(value_135.cells):
                                                        raise PortableFault(1, None)
                                                    value_139 = value_135.cells[value_138].get()
                                                    local_t2p_l289_4cb4af9464_139 = value_139
                                                    _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_139)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_141 = local_t2p_l289_4cb4af9464_139
                                                    if value_141 is None:
                                                        raise PortableFault(1, None)
                                                    value_142 = value_141.get()
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = (value_142._fields[8].get() if value_142._addressed & (1 << 8) else value_142._fields[8])
                                                    value_144 = value_143 == ""
                                                    value_145 = value_144
                                                    if value_144:
                                                        value_146 = local_t2p_l289_4cb4af9464_139
                                                        if value_146 is None:
                                                            raise PortableFault(1, None)
                                                        value_147 = value_146.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = (value_147._fields[4].get() if value_147._addressed & (1 << 4) else value_147._fields[4])
                                                        value_149 = not (value_148)
                                                        value_145 = value_149
                                                    value_150 = value_145
                                                    if value_145:
                                                        value_151 = local_t2p_l287_01dde00aec_120.get()
                                                        _stmt_stack[-1].append(value_151)
                                                        if value_151 is None:
                                                            raise PortableFault(1, None)
                                                        value_152 = value_151.get()
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = (value_152._fields[5].get() if value_152._addressed & (1 << 5) else value_152._fields[5])
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = _storage._read_tag_1ace6f09ebc9cd(value_153, _roots.operands[-1])
                                                        value_155 = value_154 != 31
                                                        value_150 = value_155
                                                    if value_150:
                                                        with _roots.heap.statement_context:
                                                            value_156 = local_t2p_l289_4cb4af9464_139
                                                            if value_156 is None:
                                                                raise PortableFault(1, None)
                                                            value_157 = value_156.get()
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = (value_157._fields[1].get() if value_157._addressed & (1 << 1) else value_157._fields[1])
                                                            _stmt_stack[-1].append(value_158)
                                                            _roots.operands[0].append(value_158)
                                                            return (value_158,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_159 = local_t2p_l289_4cb4af9464_139
                                                    if value_159 is None:
                                                        raise PortableFault(1, None)
                                                    value_160 = value_159.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = (value_160._fields[8].get() if value_160._addressed & (1 << 8) else value_160._fields[8])
                                                    value_162 = value_161 != ""
                                                    if value_162:
                                                        with _roots.heap.statement_context:
                                                            value_163 = local_t2p_l287_01dde00aec_120.get()
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = _Cell(value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = local_t2p_l289_4cb4af9464_139
                                                            value_166 = _Cell(value_165)
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_materializeGlobalProperty_8732d4d5f1(state, value_164, value_166)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_168 = local_t2p_l289_4cb4af9464_139
                                                    if value_168 is None:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = (value_169._fields[8].get() if value_169._addressed & (1 << 8) else value_169._fields[8])
                                                    value_171 = value_170 != ""
                                                    if value_171:
                                                        with _roots.heap.statement_context:
                                                            value_172 = local_t2p_l289_4cb4af9464_139
                                                            if value_172 is None:
                                                                raise PortableFault(1, None)
                                                            value_173 = value_172.get()
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = (value_173._fields[8].get() if value_173._addressed & (1 << 8) else value_173._fields[8])
                                                            value_175 = value_174 + " needs its original builtin value protocol"
                                                            value_176 = "t2p: " + value_175
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            _roots.operands[0].append(value_178)
                                                            return (value_178,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_179 = local_t2p_l289_4cb4af9464_139
                                                    if value_179 is None:
                                                        raise PortableFault(1, None)
                                                    value_180 = value_179.get()
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = (value_180._fields[4].get() if value_180._addressed & (1 << 4) else value_180._fields[4])
                                                    value_182 = not (value_181)
                                                    if value_182:
                                                        with _roots.heap.statement_context:
                                                            value_183 = local_t2p_l287_01dde00aec_120.get()
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = _Cell(value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = local_t2p_l289_4cb4af9464_139
                                                            value_186 = _Cell(value_185)
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5(state, value_184, value_186)
                                                            _stmt_stack[-1].append(value_187)
                                                            _roots.operands[0].append(value_187)
                                                            return (value_187,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_188 = local_t2p_l289_4cb4af9464_139
                                                    if value_188 is None:
                                                        raise PortableFault(1, None)
                                                    value_189 = value_188.get()
                                                    _stmt_stack[-1].append(value_189)
                                                    value_190 = (value_189._fields[2].get() if value_189._addressed & (1 << 2) else value_189._fields[2])
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = value_190.tag
                                                    value_192 = value_191 == 0
                                                    if value_192:
                                                        with _roots.heap.statement_context:
                                                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_193)
                                                            state._heap.poll()
                                                            _roots.operands[0].append(value_193)
                                                            return (value_193,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_194 = local_t2p_l289_4cb4af9464_139
                                                    if value_194 is None:
                                                        raise PortableFault(1, None)
                                                    value_195 = value_194.get()
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = (value_195._fields[2].get() if value_195._addressed & (1 << 2) else value_195._fields[2])
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = local_t2p_l282_eccd916f33_2.get()
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_200 = _Vector([], 0)
                                                            local_t2p_l290_3751000242_200 = _roots.bind(_Cell(value_200))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_202 = _roots.keep(local_t2p_l290_3751000242_200)
                                                        value_203 = value_202
                                                    value_204 = _Cell(value_203)
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_197, value_199, value_204)
                                                    _stmt_stack[-1].append(value_205)
                                                    _roots.operands[0].append(value_205)
                                                    return (value_205,)
                                        _forwarded = value_131()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_206 = local_t2p_l287_01dde00aec_120.get()
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_207)
                                    _stmt_stack[-1].append(value_208)
                                    local_t2p_l291_5809a249c8_208 = _roots.bind(_Cell(value_208))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_210 = local_t2p_l291_5809a249c8_208.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = value_210.tag
                                    value_212 = value_211 != 7
                                    if value_212:
                                        def value_213():
                                            nonlocal local_t2p_l288_8122bdc4d3_127
                                            _stmt_stack.append([])
                                            try:
                                                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_214)
                                                state._heap.poll()
                                                _roots.operands[0].append(value_214)
                                                return (value_214,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_213()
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
                                try:
                                    value_215 = local_t2p_l291_5809a249c8_208.get()
                                    if value_215.tag != 7:
                                        raise PortableFault(1, None)
                                    value_216 = value_215._read(0)
                                    local_t2p_l287_01dde00aec_120.value = value_216
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_217 = local_t2p_l287_01dde00aec_120.get()
                                    if value_217 is None:
                                        raise PortableFault(1, None)
                                    value_218 = value_217.get()
                                    value_219 = (value_218._fields[5].get() if value_218._addressed & (1 << 5) else value_218._fields[5])
                                    value_220 = _storage._copy_1ace6f09ebc9cd(value_219, False)
                                    local_t2p_l292_88a9b18506_220 = value_220
                                    _roots.scopes[-1].append(local_t2p_l292_88a9b18506_220)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_222 = local_t2p_l292_88a9b18506_220
                                    value_223 = _storage._read_tag_1ace6f09ebc9cd(value_222, _roots.operands[-1])
                                    value_224 = value_223 == 3
                                    value_225 = value_224
                                    if not value_224:
                                        value_226 = local_t2p_l292_88a9b18506_220
                                        value_227 = _storage._read_tag_1ace6f09ebc9cd(value_226, _roots.operands[-1])
                                        value_228 = value_227 == 30
                                        value_225 = value_228
                                    value_229 = value_225
                                    if not value_225:
                                        value_230 = local_t2p_l292_88a9b18506_220
                                        value_231 = _storage._read_tag_1ace6f09ebc9cd(value_230, _roots.operands[-1])
                                        value_232 = value_231 == 1
                                        value_229 = value_232
                                    value_233 = value_229
                                    if not value_229:
                                        value_234 = local_t2p_l292_88a9b18506_220
                                        value_235 = _storage._read_tag_1ace6f09ebc9cd(value_234, _roots.operands[-1])
                                        value_236 = value_235 == 33
                                        value_233 = value_236
                                    if value_233:
                                        def value_237():
                                            nonlocal local_t2p_l288_8122bdc4d3_127
                                            _stmt_stack.append([])
                                            try:
                                                value_238 = local_t2p_l291_5809a249c8_208.get()
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = _Cell(value_238)
                                                _stmt_stack[-1].append(value_239)
                                                value_240 = local_t2p_l281_864fd093f5_1.get()
                                                _stmt_stack[-1].append(value_240)
                                                value_241 = _Cell(value_240)
                                                _stmt_stack[-1].append(value_241)
                                                value_242 = local_t2p_l282_eccd916f33_2.get()
                                                _stmt_stack[-1].append(value_242)
                                                value_243 = _Cell(value_242)
                                                _stmt_stack[-1].append(value_243)
                                                value_244 = fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_239, value_241, value_243)
                                                _stmt_stack[-1].append(value_244)
                                                _roots.operands[0].append(value_244)
                                                return (value_244,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_237()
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
                            pass
                        except _Continue:
                            continue
                        except _Break:
                            break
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

_linked_fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084 = False
def fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084(state, local_t2p_l300_5837fcac6d_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084"
    global _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084, unit_232313f05355, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084 = True
    with state._heap.frame(state, (local_t2p_l300_5837fcac6d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l300_5837fcac6d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l300_5837fcac6d_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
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
            try:
                value_8 = local_t2p_l300_5837fcac6d_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_1ace6f09ebc9cd(value_11, False)
                local_t2p_l301_ffbfeb1fe0_12 = value_12
                _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l301_ffbfeb1fe0_12
                value_15 = _storage._read_tag_1ace6f09ebc9cd(value_14, _roots.operands[-1])
                value_16 = value_15 == 1
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l300_5837fcac6d_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("diagnostic")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084(state, value_23)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l301_ffbfeb1fe0_12
                value_26 = _storage._read_tag_1ace6f09ebc9cd(value_25, _roots.operands[-1])
                value_27 = value_26 == 35
                if value_27:
                    try:
                        return "#<Window>"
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
                value_28 = local_t2p_l301_ffbfeb1fe0_12
                value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                value_30 = value_29 == 36
                if value_30:
                    try:
                        return "#<EventTarget>"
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
                value_31 = local_t2p_l301_ffbfeb1fe0_12
                value_32 = _storage._read_tag_1ace6f09ebc9cd(value_31, _roots.operands[-1])
                value_33 = value_32 == 3
                if value_33:
                    try:
                        return "[object Array]"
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
                value_34 = local_t2p_l301_ffbfeb1fe0_12
                value_35 = _storage._read_tag_1ace6f09ebc9cd(value_34, _roots.operands[-1])
                value_36 = value_35 == 30
                if value_36:
                    try:
                        return "[object Module]"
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
                value_37 = local_t2p_l300_5837fcac6d_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_38)
                if value_39:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l300_5837fcac6d_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = _Vector([], 0)
                                    local_t2p_l302_10e8864d93_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = _roots.keep(local_t2p_l302_10e8864d93_42)
                                value_45 = value_44
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionToString_265606___42e6f5c07c(state, value_41, value_46)
                            _stmt_stack[-1].append(value_47)
                            local_t2p_l303_3e82642130_47 = value_47
                            _roots.scopes[-1].append(local_t2p_l303_3e82642130_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l303_3e82642130_47
                            value_50 = value_49.tag
                            value_51 = value_50 == 4
                            value_52 = value_51
                            if value_51:
                                value_53 = local_t2p_l303_3e82642130_47
                                if value_53.tag != 4:
                                    raise PortableFault(1, None)
                                value_54 = value_53._read(0)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_55)
                                value_57 = value_56 <= 100.0
                                value_52 = value_57
                            if value_52:
                                try:
                                    value_58 = local_t2p_l303_3e82642130_47
                                    if value_58.tag != 4:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    return value_59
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
                            value_60 = _Cell("t2p: callable property diagnostics need the native long-source rendering profile")
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_60)
                            _stmt_stack[-1].append(value_61)
                        except (_Return, _Thrown) as _stmt_error:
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
                            return ""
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
            with _roots.heap.statement_context:
                value_62 = local_t2p_l301_ffbfeb1fe0_12
                value_63 = _storage._read_tag_1ace6f09ebc9cd(value_62, _roots.operands[-1])
                value_64 = value_63 == 0
                value_65 = value_64
                if not value_64:
                    value_66 = local_t2p_l301_ffbfeb1fe0_12
                    value_67 = _storage._read_tag_1ace6f09ebc9cd(value_66, _roots.operands[-1])
                    value_68 = value_67 == 31
                    value_65 = value_68
                value_69 = value_65
                if not value_65:
                    value_70 = local_t2p_l301_ffbfeb1fe0_12
                    value_71 = _storage._read_tag_1ace6f09ebc9cd(value_70, _roots.operands[-1])
                    value_72 = value_71 == 14
                    value_69 = value_72
                if value_69:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l300_5837fcac6d_0.get()
                            _stmt_stack[-1].append(value_73)
                            if value_73.tag != 7:
                                raise PortableFault(1, None)
                            value_74 = value_73._read(0)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = value_76.tag
                            value_78 = value_77 == 1
                            if value_78:
                                try:
                                    return "[object Object]"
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
                            value_79 = local_t2p_l300_5837fcac6d_0.get()
                            if value_79.tag != 7:
                                raise PortableFault(1, None)
                            value_80 = value_79._read(0)
                            local_t2p_l304_f7bf752b09_80 = _roots.bind(_Cell(value_80))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_82 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_82:
                                        break
                                    try:
                                        def value_83():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_84 = local_t2p_l304_f7bf752b09_80.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = _Cell("toString")
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_85, value_86)
                                                    local_t2p_l305_b60955803d_87 = value_87
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_89 = local_t2p_l305_b60955803d_87
                                                    value_90 = value_89 >= 0.0
                                                    if value_90:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_91 = local_t2p_l304_f7bf752b09_80.get()
                                                                if value_91 is None:
                                                                    raise PortableFault(1, None)
                                                                value_92 = value_91.get()
                                                                value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                                                                if value_93 is None:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93.get()
                                                                value_95 = local_t2p_l305_b60955803d_87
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
                                                                local_t2p_l306_e215249c92_98 = value_98
                                                                _roots.scopes[-1].append(local_t2p_l306_e215249c92_98)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_100 = local_t2p_l306_e215249c92_98
                                                                if value_100 is None:
                                                                    raise PortableFault(1, None)
                                                                value_101 = value_100.get()
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                                                                value_103 = value_102
                                                                if not value_102:
                                                                    value_104 = local_t2p_l306_e215249c92_98
                                                                    if value_104 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_105 = value_104.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = (value_105._fields[8].get() if value_105._addressed & (1 << 8) else value_105._fields[8])
                                                                    value_107 = value_106 != ""
                                                                    value_103 = value_107
                                                                value_108 = value_103
                                                                if not value_103:
                                                                    value_109 = local_t2p_l306_e215249c92_98
                                                                    if value_109 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_110 = value_109.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = _Cell(value_111)
                                                                    _stmt_stack[-1].append(value_112)
                                                                    value_113 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e.get()
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = _Cell(value_113)
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_112, value_114)
                                                                    value_116 = not (value_115)
                                                                    value_108 = value_116
                                                                if value_108:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("[object Object]")
                                                                else:
                                                                    pass
                                                            try:
                                                                value_117 = local_t2p_l300_5837fcac6d_0.get()
                                                                if value_117.tag != 7:
                                                                    raise PortableFault(1, None)
                                                                value_118 = value_117._read(0)
                                                                local_t2p_l307_165bfd6498_118 = _roots.bind(_Cell(value_118))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_120 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_120:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_121 = local_t2p_l307_165bfd6498_118.get()
                                                                                    _stmt_stack[-1].append(value_121)
                                                                                    value_122 = _Cell(value_121)
                                                                                    _stmt_stack[-1].append(value_122)
                                                                                    value_123 = _Cell("constructor")
                                                                                    _stmt_stack[-1].append(value_123)
                                                                                    value_124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_122, value_123)
                                                                                    local_t2p_l308_3e54626ab3_124 = value_124
                                                                                with _roots.heap.statement_context:
                                                                                    value_126 = local_t2p_l308_3e54626ab3_124
                                                                                    value_127 = value_126 >= 0.0
                                                                                    if value_127:
                                                                                        def value_128():
                                                                                            nonlocal local_t2p_l305_b60955803d_87, local_t2p_l308_3e54626ab3_124
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_129 = local_t2p_l307_165bfd6498_118.get()
                                                                                                    if value_129 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_130 = value_129.get()
                                                                                                    value_131 = (value_130._fields[3].get() if value_130._addressed & (1 << 3) else value_130._fields[3])
                                                                                                    if value_131 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_132 = value_131.get()
                                                                                                    value_133 = local_t2p_l308_3e54626ab3_124
                                                                                                    value_134 = value_133
                                                                                                    if math.isnan(value_134):
                                                                                                        value_134 = 0
                                                                                                    elif math.isinf(value_134):
                                                                                                        value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                                                                                    else:
                                                                                                        value_134 = int(value_134)
                                                                                                    value_135 = int(value_134) & ((1 << 64) - 1)
                                                                                                    if value_135 < 0 or value_135 >= len(value_132.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_136 = value_132.cells[value_135].get()
                                                                                                    local_t2p_l309_1a90556cb8_136 = value_136
                                                                                                    _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_136)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_138 = local_t2p_l309_1a90556cb8_136
                                                                                                    if value_138 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_139 = value_138.get()
                                                                                                    _stmt_stack[-1].append(value_139)
                                                                                                    value_140 = (value_139._fields[4].get() if value_139._addressed & (1 << 4) else value_139._fields[4])
                                                                                                    value_141 = value_140
                                                                                                    if not value_140:
                                                                                                        value_142 = local_t2p_l309_1a90556cb8_136
                                                                                                        if value_142 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_143 = value_142.get()
                                                                                                        _stmt_stack[-1].append(value_143)
                                                                                                        value_144 = (value_143._fields[8].get() if value_143._addressed & (1 << 8) else value_143._fields[8])
                                                                                                        value_145 = value_144 != ""
                                                                                                        value_141 = value_145
                                                                                                    value_146 = value_141
                                                                                                    if not value_141:
                                                                                                        value_147 = local_t2p_l309_1a90556cb8_136
                                                                                                        if value_147 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_148 = value_147.get()
                                                                                                        _stmt_stack[-1].append(value_148)
                                                                                                        value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                                                                                                        _stmt_stack[-1].append(value_149)
                                                                                                        value_150 = _Cell(value_149)
                                                                                                        _stmt_stack[-1].append(value_150)
                                                                                                        value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_150)
                                                                                                        value_152 = not (value_151)
                                                                                                        value_146 = value_152
                                                                                                    value_153 = value_146
                                                                                                    if not value_146:
                                                                                                        value_154 = local_t2p_l309_1a90556cb8_136
                                                                                                        if value_154 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_155 = value_154.get()
                                                                                                        _stmt_stack[-1].append(value_155)
                                                                                                        value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                                                                                                        _stmt_stack[-1].append(value_156)
                                                                                                        value_157 = value_156.tag
                                                                                                        value_158 = value_157 != 7
                                                                                                        value_153 = value_158
                                                                                                    if value_153:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            raise _Return("[object Object]")
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_159 = local_t2p_l309_1a90556cb8_136
                                                                                                    if value_159 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_160 = value_159.get()
                                                                                                    _stmt_stack[-1].append(value_160)
                                                                                                    value_161 = (value_160._fields[1].get() if value_160._addressed & (1 << 1) else value_160._fields[1])
                                                                                                    _stmt_stack[-1].append(value_161)
                                                                                                    value_162 = _Cell(value_161)
                                                                                                    _stmt_stack[-1].append(value_162)
                                                                                                    value_163 = unit_232313f05355.fn_t2p_rt_core_ts_diagnosticFunctionName_41_84471abba9(state, value_162)
                                                                                                    local_t2p_l310_3975a271aa_163 = value_163
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_165 = local_t2p_l310_3975a271aa_163
                                                                                                    value_166 = value_165 == ""
                                                                                                    if value_166:
                                                                                                        value_167 = "[object Object]"
                                                                                                    else:
                                                                                                        value_168 = local_t2p_l310_3975a271aa_163
                                                                                                        value_169 = value_168 + ">"
                                                                                                        value_170 = "#<" + value_169
                                                                                                        value_167 = value_170
                                                                                                    raise _Return(value_167)
                                                                                        value_128()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    value_171 = local_t2p_l307_165bfd6498_118.get()
                                                                                    _stmt_stack[-1].append(value_171)
                                                                                    value_172 = _Cell(value_171)
                                                                                    _stmt_stack[-1].append(value_172)
                                                                                    value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_172)
                                                                                    _stmt_stack[-1].append(value_173)
                                                                                    local_t2p_l311_53ad2dc0e0_173 = value_173
                                                                                    _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_173)
                                                                                with _roots.heap.statement_context:
                                                                                    value_175 = local_t2p_l311_53ad2dc0e0_173
                                                                                    value_176 = value_175.tag
                                                                                    value_177 = value_176 != 7
                                                                                    if value_177:
                                                                                        def value_178():
                                                                                            nonlocal local_t2p_l305_b60955803d_87, local_t2p_l308_3e54626ab3_124
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Return("[object Object]")
                                                                                        value_178()
                                                                                    else:
                                                                                        pass
                                                                                try:
                                                                                    value_179 = local_t2p_l311_53ad2dc0e0_173
                                                                                    if value_179.tag != 7:
                                                                                        raise PortableFault(1, None)
                                                                                    value_180 = value_179._read(0)
                                                                                    local_t2p_l307_165bfd6498_118.value = value_180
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
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_181 = local_t2p_l304_f7bf752b09_80.get()
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_182)
                                                    _stmt_stack[-1].append(value_183)
                                                    local_t2p_l312_ab6f8b126c_183 = value_183
                                                    _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_183)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_185 = local_t2p_l312_ab6f8b126c_183
                                                    value_186 = value_185.tag
                                                    value_187 = value_186 != 7
                                                    if value_187:
                                                        with _roots.heap.statement_context:
                                                            raise _Return("[object Object]")
                                                    else:
                                                        pass
                                                try:
                                                    value_188 = local_t2p_l312_ab6f8b126c_183
                                                    if value_188.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_189 = value_188._read(0)
                                                    local_t2p_l304_f7bf752b09_80.value = value_189
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_83()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_190 = local_t2p_l300_5837fcac6d_0.get()
                _stmt_stack[-1].append(value_190)
                if value_190.tag != 7:
                    raise PortableFault(1, None)
                value_191 = value_190._read(0)
                _stmt_stack[-1].append(value_191)
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191.get()
                _stmt_stack[-1].append(value_192)
                value_193 = (value_192._fields[7].get() if value_192._addressed & (1 << 7) else value_192._fields[7])
                value_194 = value_193 == "process"
                if value_194:
                    try:
                        return "#<process>"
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
                value_195 = _Cell("t2p: property diagnostics need the original native receiver profile")
                _stmt_stack[-1].append(value_195)
                value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_195)
                _stmt_stack[-1].append(value_196)
            except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

_linked_fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f = False
def fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f"
    global _linked_fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f = True
    with state._heap.frame(state, (local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l316_152145f1e3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l317_421895d534_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l318_9016ab678c_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetMode_44646____ef0cd095b1(state, value_5, value_7, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81(state, local_t2p_l370_2b87c65c33_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81"
    with state._heap.frame(state, (local_t2p_l370_2b87c65c33_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l371_6ecd3c440e_1 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l372_e9c71ca793_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l372_e9c71ca793_2
                            value_5 = local_t2p_l370_2b87c65c33_0.get()
                            value_6 = value_4 < value_5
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
                                value_8 = local_t2p_l371_6ecd3c440e_1
                                value_9 = value_8 * 2.0
                                local_t2p_l371_6ecd3c440e_1 = value_9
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
                                value_10 = local_t2p_l372_e9c71ca793_2
                                value_11 = value_10 + 1.0
                                local_t2p_l372_e9c71ca793_2 = value_11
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
                    local_t2p_l373_fd1ef3ff75_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l373_fd1ef3ff75_11
                            value_14 = local_t2p_l370_2b87c65c33_0.get()
                            value_15 = value_13 > value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            try:
                                value_17 = local_t2p_l371_6ecd3c440e_1
                                if 2.0 == 0.0:
                                    value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                                else:
                                    value_18 = value_17 / 2.0
                                local_t2p_l371_6ecd3c440e_1 = value_18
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
                                value_19 = local_t2p_l373_fd1ef3ff75_11
                                value_20 = value_19 - 1.0
                                local_t2p_l373_fd1ef3ff75_11 = value_20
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
                value_21 = local_t2p_l371_6ecd3c440e_1
                return value_21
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

_linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb = False
def fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1):
    "Generated function: fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb"
    global _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSpeciesConstructor_6745_fffe0444eb = True
    with state._heap.frame(state, (local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l498_469f77a78e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("constructor")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l500_93817ce5d7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l500_93817ce5d7_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l500_93817ce5d7_6
                value_9 = value_8.tag
                value_10 = value_9 == 0
                if value_10:
                    try:
                        value_11 = local_t2p_l499_e1383f4d52_1.get()
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = local_t2p_l500_93817ce5d7_6
                value_13 = value_12.tag
                value_14 = value_13 != 7
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("The .constructor property is not an object")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l500_93817ce5d7_6
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("species")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l501_1fb8749e80_22 = value_22
                _roots.scopes[-1].append(local_t2p_l501_1fb8749e80_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l501_1fb8749e80_22
                value_25 = value_24.tag
                value_26 = value_25 == 0
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l501_1fb8749e80_22
                    value_29 = value_28.tag
                    value_30 = value_29 == 1
                    value_27 = value_30
                if value_27:
                    try:
                        value_31 = local_t2p_l499_e1383f4d52_1.get()
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l501_1fb8749e80_22
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_33)
                if value_34:
                    try:
                        value_35 = local_t2p_l501_1fb8749e80_22
                        _roots.operands[0].append(value_35)
                        return value_35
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
                value_36 = local_t2p_l501_1fb8749e80_22
                value_37 = value_36.tag
                value_38 = value_37 == 7
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l501_1fb8749e80_22
                    if value_40.tag != 7:
                        raise PortableFault(1, None)
                    value_41 = value_40._read(0)
                    _stmt_stack[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                    _stmt_stack[-1].append(value_43)
                    value_44 = _storage._read_tag_1ace6f09ebc9cd(value_43, _roots.operands[-1])
                    value_45 = value_44 == 4
                    value_39 = value_45
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_46 = _Cell("t2p: species selection needs the source function constructor protocol")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                value_48 = _Cell("object.constructor[Symbol.species] is not a constructor")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_48)
                _stmt_stack[-1].append(value_49)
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

_linked_fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999 = False
def fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, local_t2p_l520_24a0ed1c81_5):
    "Generated function: fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999"
    global _linked_fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999 = True
    with state._heap.frame(state, (local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, local_t2p_l520_24a0ed1c81_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l515_5a7553e71f_0.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l520_24a0ed1c81_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l518_0660c091ee_3.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l517_0d317d136f_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(5, [value_12, value_14, value_16, value_18])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_10, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = value_21
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_22,))
                _stmt_stack[-1].append(value_23)
                local_t2p_l521_fb7dbd9e24_23 = value_23
                _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l521_fb7dbd9e24_23
                if value_25.tag != 7:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l515_5a7553e71f_0.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l516_ae30b01bc5_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_27, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l518_0660c091ee_3.get()
                if value_33:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l522_60f1e343f3_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l522_60f1e343f3_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 7
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l522_60f1e343f3_34
                                    if value_39.tag != 7:
                                        raise PortableFault(1, None)
                                    value_40 = value_39._read(0)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("constructor")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l521_fb7dbd9e24_23
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(False)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(True)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(True)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_41, value_42, value_44, value_45, value_46, value_47)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_49 = local_t2p_l521_fb7dbd9e24_23
                            if value_49.tag != 7:
                                raise PortableFault(1, None)
                            value_50 = value_49._read(0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("prototype")
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l522_60f1e343f3_34
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(False)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_51, value_52, value_54, value_55, value_56, value_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l519_8cffd8b1b1_4.get()
                            value_60 = not (value_59)
                            if value_60:
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l521_fb7dbd9e24_23
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("sloppy source function")
                                    _stmt_stack[-1].append(value_63)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_64 = _Cell("caller")
                                            value_65 = _Cell("arguments")
                                            value_66 = _Vector([value_64, value_65], 2)
                                            local_t2p_l523_dc52ff6926_66 = _roots.bind(_Cell(value_66))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_68 = _roots.keep(local_t2p_l523_dc52ff6926_66)
                                        value_69 = value_68
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsFunctionPropertyBoundar_eab0af13be(state, value_62, value_63, value_70)
                                    _stmt_stack[-1].append(value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l521_fb7dbd9e24_23
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_74 = _Cell("toPrimitive")
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell("toStringTag")
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell("hasInstance")
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _roots.keep(_Vector([value_76, value_79, value_82], 3))
                                            local_t2p_l524_fe15ee999e_83 = _roots.bind(_Cell(value_83))
                                        value_85 = _roots.keep(local_t2p_l524_fe15ee999e_83)
                                        value_86 = value_85
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_73, value_87)
                                    _stmt_stack[-1].append(value_88)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l521_fb7dbd9e24_23
                _roots.operands[0].append(value_89)
                return value_89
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

_linked_fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052 = False
def fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052(state, local_t2p_l808_fcfd6368a8_0, local_t2p_l809_89e6ac0d34_1):
    "Generated function: fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052"
    global _linked_fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052 = True
    with state._heap.frame(state, (local_t2p_l808_fcfd6368a8_0, local_t2p_l809_89e6ac0d34_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l809_89e6ac0d34_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 7
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l809_89e6ac0d34_1.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("prepareStackTrace")
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_15)
                    value_8 = value_16
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: custom stack formatting requires CallSite objects")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_17)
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
                value_19 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l810_81e3dd0f30_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l810_81e3dd0f30_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_errorToString_113678____676516945f(state, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_27)
                local_t2p_l811_dbc73851c1_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l812_8be75d12a9_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l812_8be75d12a9_29
                            value_32 = local_t2p_l809_89e6ac0d34_1.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = float(value_37)
                            value_39 = value_31 < value_38
                            value_40 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_40:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l811_dbc73851c1_28
                                value_42 = local_t2p_l809_89e6ac0d34_1.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l812_8be75d12a9_29
                                value_47 = value_46
                                if math.isnan(value_47):
                                    value_47 = 0
                                elif math.isinf(value_47):
                                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                else:
                                    value_47 = int(value_47)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                if value_48 < 0 or value_48 >= len(value_45.cells):
                                    raise PortableFault(1, None)
                                value_49 = value_45.cells[value_48].get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_frameText_105985____423175a234(state, value_50)
                                value_52 = "\n    at " + value_51
                                value_53 = value_41 + value_52
                                local_t2p_l811_dbc73851c1_28 = value_53
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_54 = local_t2p_l812_8be75d12a9_29
                                value_55 = value_54 + 1.0
                                local_t2p_l812_8be75d12a9_29 = value_55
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
                value_56 = local_t2p_l811_dbc73851c1_28
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7 = False
def fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7(state):
    "Generated function: fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7"
    global _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_suppressedErrorConstructo_0ac208c414.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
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
                                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_static_fn_111521____5ce0db1c3d), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l850_0b696ecda2_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l850_0b696ecda2_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("prototype")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_18, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l851_e0ba5d4a20_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l851_e0ba5d4a20_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l851_e0ba5d4a20_21
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("constructor")
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l850_0b696ecda2_12
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(True)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_24, value_25, value_27, value_28, value_29, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l851_e0ba5d4a20_21
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("name")
                            _stmt_stack[-1].append(value_34)
                            value_35 = "SuppressedError"
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                            _stmt_stack[-1].append(value_36)
                            state._heap.poll()
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_33, value_34, value_37, value_38, value_39, value_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l851_e0ba5d4a20_21
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("message")
                            _stmt_stack[-1].append(value_44)
                            value_45 = ""
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            state._heap.poll()
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_43, value_44, value_47, value_48, value_49, value_50)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l850_0b696ecda2_12
                            value_53 = value_52.tag
                            value_54 = value_53 == 7
                            if value_54:
                                _stmt_stack.append([])
                                try:
                                    value_55 = None
                                    try:
                                        value_57 = local_t2p_l850_0b696ecda2_12
                                        if value_57.tag != 7:
                                            raise PortableFault(1, None)
                                        value_58 = value_57._read(0)
                                        _stmt_stack[-1].append(value_58)
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        _stmt_stack[-1].append(value_59)
                                        value_56 = value_59
                                    except PortableFault as value_60:
                                        value_55 = value_60
                                        value_56 = None
                                    value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                                    _stmt_stack[-1].append(value_61)
                                    if value_55 is not None:
                                        raise value_55
                                    value_56._cell(0).value = value_61
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l850_0b696ecda2_12
                                    if value_62.tag != 7:
                                        raise PortableFault(1, None)
                                    value_63 = value_62._read(0)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l851_e0ba5d4a20_21
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(False)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(False)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_64, value_65, value_69, value_70, value_71, value_72)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_74 = local_t2p_l850_0b696ecda2_12
                            state.global_t2p_rt_core_ts_suppressedErrorConstructo_0ac208c414.value = value_74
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
                value_75 = state.global_t2p_rt_core_ts_suppressedErrorConstructo_0ac208c414.get()
                _roots.operands[0].append(value_75)
                return value_75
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

_linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11 = False
def fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state):
    "Generated function: fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11"
    global _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("SyntaxError")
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
                value_7 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("SyntaxError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747.get()
                _roots.operands[0].append(value_12)
                return value_12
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

def fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, local_t2p_l872_b37558516d_0, local_t2p_l873_0f0d041dcc_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l872_b37558516d_0.get()
            value_4 = value_3.tag
            value_5 = value_4 == 4
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l872_b37558516d_0.get()
                if value_7.tag != 4:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                value_9 = local_t2p_l873_0f0d041dcc_1.get()
                value_10 = value_8 == value_9
                value_6 = value_10
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l872_b37558516d_0, local_t2p_l873_0f0d041dcc_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b = False
def fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b(state, local_t2p_l907_a3437a993c_0, local_t2p_l908_7db36b2428_1):
    "Generated function: fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b"
    global _linked_fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b = True
    with state._heap.frame(state, (local_t2p_l907_a3437a993c_0, local_t2p_l908_7db36b2428_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l907_a3437a993c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 6
                if value_5:
                    try:
                        value_6 = local_t2p_l907_a3437a993c_0.get()
                        _roots.operands[0].append(value_6)
                        return value_6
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
                value_7 = local_t2p_l907_a3437a993c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    with _roots.heap.scope_context:
                        try:
                            value_10 = local_t2p_l907_a3437a993c_0.get()
                            if value_10.tag != 7:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                            value_14 = _storage._copy_1ace6f09ebc9cd(value_13, False)
                            local_t2p_l909_909fbe256a_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l909_909fbe256a_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l909_909fbe256a_14
                            value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                            value_18 = value_17 == 21
                            value_19 = value_18
                            if value_18:
                                value_20 = local_t2p_l909_909fbe256a_14
                                if value_20.tag != 21:
                                    raise PortableFault(1, None)
                                value_21 = value_20.cells[0].get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = value_21.tag
                                value_23 = value_22 == 6
                                value_19 = value_23
                            if value_19:
                                try:
                                    value_24 = local_t2p_l909_909fbe256a_14
                                    if value_24.tag != 21:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.cells[0].get()
                                    _roots.operands[0].append(value_25)
                                    return value_25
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
                value_26 = local_t2p_l908_7db36b2428_1.get()
                value_27 = value_26 == "[Symbol.toPrimitive]"
                if value_27:
                    value_28 = "Symbol.prototype [ @@toPrimitive ] requires that 'this' be a Symbol"
                else:
                    value_29 = local_t2p_l908_7db36b2428_1.get()
                    value_30 = value_29 + " requires that 'this' be a Symbol"
                    value_31 = "Symbol.prototype." + value_30
                    value_28 = value_31
                value_32 = _Cell(value_28)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_32)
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

def fn_t2p_rt_core_ts_symbolValueOf_121540____fe28a629ff(state, local_t2p_l910_a5cac83124_0, local_t2p_l911_219720eed0_1):
    "Generated function: fn_t2p_rt_core_ts_symbolValueOf_121540____fe28a629ff"
    with state._heap.frame(state, (local_t2p_l910_a5cac83124_0, local_t2p_l911_219720eed0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l910_a5cac83124_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("valueOf")
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_symbolValue_121056____374a6f033b(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2 = False
def fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2(state, local_t2p_l934_aad8be63d6_0, local_t2p_l935_a115a2bb49_1, local_t2p_l936_06c9f58fca_2):
    "Generated function: fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2"
    global _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1252_bf62cd51e2 = True
    with state._heap.frame(state, (local_t2p_l934_aad8be63d6_0, local_t2p_l935_a115a2bb49_1, local_t2p_l936_06c9f58fca_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l934_aad8be63d6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    try:
                        value_7 = local_t2p_l934_aad8be63d6_0.get()
                        _roots.operands[0].append(value_7)
                        return value_7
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
                value_8 = local_t2p_l934_aad8be63d6_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("toPrimitive")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l937_05a72c8605_13 = value_13
                _roots.scopes[-1].append(local_t2p_l937_05a72c8605_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l937_05a72c8605_13
                value_16 = value_15.tag
                value_17 = value_16 != 0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l937_05a72c8605_13
                    value_20 = value_19.tag
                    value_21 = value_20 != 1
                    value_18 = value_21
                if value_18:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l937_05a72c8605_13
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_23)
                            value_25 = not (value_24)
                            if value_25:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l936_06c9f58fca_2.get()
                                    value_27 = local_t2p_l937_05a72c8605_13
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd(state, value_28)
                                    value_30 = value_26 + value_29
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    _roots.operands[0].append(value_32)
                                    return value_32
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_33 = local_t2p_l937_05a72c8605_13
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l934_aad8be63d6_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l935_a115a2bb49_1.get()
                                    value_38 = value_37
                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                    _stmt_stack[-1].append(value_39)
                                    state._heap.poll()
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _roots.keep(_Vector([value_40], 1))
                                    local_t2p_l938_4acf75f896_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l938_4acf75f896_41)
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_34, value_36, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l939_cbe7f05893_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l939_cbe7f05893_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l939_cbe7f05893_46
                            value_49 = value_48.tag
                            value_50 = value_49 != 7
                            if value_50:
                                try:
                                    value_51 = local_t2p_l939_cbe7f05893_46
                                    _roots.operands[0].append(value_51)
                                    return value_51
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
                            value_52 = local_t2p_l936_06c9f58fca_2.get()
                            value_53 = value_52 + "Cannot convert object to primitive value"
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_54)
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
                value_56 = local_t2p_l934_aad8be63d6_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l935_a115a2bb49_1.get()
                value_59 = value_58 == "string"
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l936_06c9f58fca_2.get()
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_ordinaryPrimitive_368779__d0d73a0c94(state, value_57, value_60, value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285 = False
def fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285(state, local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1):
    "Generated function: fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285"
    global _linked_fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285, unit_3d0c4d3b503e, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285 = True
    with state._heap.frame(state, (local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l989_7163d6439f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l990_71e5d6f3a1_8 = value_8
                _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l991_c63456b38a_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l991_c63456b38a_10)
                    value_13 = value_12
                local_t2p_l992_84ffb169fd_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l990_71e5d6f3a1_8
                value_16 = value_15.tag
                value_17 = value_16 == 7
                if value_17:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l990_71e5d6f3a1_8
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_19)
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l993_41c02d6681_20 = _roots.bind(_Cell(value_20))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l994_e408dcbc06_21 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_23 = local_t2p_l994_e408dcbc06_21
                                        value_24 = local_t2p_l993_41c02d6681_20.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = len(value_25.cells)
                                        value_27 = int(value_26) & ((1 << 64) - 1)
                                        value_28 = float(value_27)
                                        value_29 = value_23 < value_28
                                        value_30 = value_29
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_30:
                                        break
                                    try:
                                        def value_31():
                                            nonlocal local_t2p_l994_e408dcbc06_21
                                            with _roots.heap.statement_context:
                                                value_32 = local_t2p_l993_41c02d6681_20.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = local_t2p_l994_e408dcbc06_21
                                                value_35 = value_34
                                                if math.isnan(value_35):
                                                    value_35 = 0
                                                elif math.isinf(value_35):
                                                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                                else:
                                                    value_35 = int(value_35)
                                                value_36 = int(value_35) & ((1 << 64) - 1)
                                                if value_36 < 0 or value_36 >= len(value_33.cells):
                                                    raise PortableFault(1, None)
                                                value_37 = value_33.cells[value_36].get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = value_37.tag
                                                value_39 = value_38 == 6
                                                if value_39:
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l992_84ffb169fd_13.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        if value_40 is None:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.get()
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = local_t2p_l993_41c02d6681_20.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        if value_42 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_42.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = local_t2p_l994_e408dcbc06_21
                                                        value_45 = value_44
                                                        if math.isnan(value_45):
                                                            value_45 = 0
                                                        elif math.isinf(value_45):
                                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                        else:
                                                            value_45 = int(value_45)
                                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                                        if value_46 < 0 or value_46 >= len(value_43.cells):
                                                            raise PortableFault(1, None)
                                                        value_47 = value_43.cells[value_46].get()
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = value_41.capacity
                                                        try:
                                                            value_41.cells.append(_Cell(value_47))
                                                            value_49 = len(value_41.cells)
                                                            value_41.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                                            if value_41.capacity != value_48:
                                                                value_41.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_31()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_50():
                                            nonlocal local_t2p_l994_e408dcbc06_21
                                            try:
                                                value_51 = local_t2p_l994_e408dcbc06_21
                                                value_52 = value_51 + 1.0
                                                local_t2p_l994_e408dcbc06_21 = value_52
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_50()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l992_84ffb169fd_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_54)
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

_linked_fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a = False
def fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a(state, local_t2p_l1172_1d2f792765_0, local_t2p_l1173_1088a66643_1):
    "Generated function: fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a"
    global _linked_fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_524762336638, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintExponentiate_151506_96614a486a = True
    with state._heap.frame(state, (local_t2p_l1172_1d2f792765_0, local_t2p_l1173_1088a66643_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("Exponent must be positive")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_10)
                        _stmt_stack[-1].append(value_11)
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
                value_12 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_18 == 0.0
                if value_19:
                    try:
                        value_20 = "1"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_20,))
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
                value_22 = local_t2p_l1172_1d2f792765_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_28 == 0.0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintZero_149412____6372857ccf(state)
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
                value_31 = local_t2p_l1172_1d2f792765_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_37 == 1.0
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l1172_1d2f792765_0.get()
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = 0.0
                    if math.isnan(value_44):
                        value_44 = 0
                    elif math.isinf(value_44):
                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                    else:
                        value_44 = int(value_44)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    if value_45 < 0 or value_45 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_46 = value_43.cells[value_45].get()
                    value_47 = value_46 == 1.0
                    value_39 = value_47
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1172_1d2f792765_0.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                        value_51 = value_50
                        if value_50:
                            value_52 = local_t2p_l1173_1088a66643_1.get()
                            _stmt_stack[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                            _stmt_stack[-1].append(value_54)
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = 0.0
                            if math.isnan(value_56):
                                value_56 = 0
                            elif math.isinf(value_56):
                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                            else:
                                value_56 = int(value_56)
                            value_57 = int(value_56) & ((1 << 64) - 1)
                            if value_57 < 0 or value_57 >= len(value_55.cells):
                                raise PortableFault(1, None)
                            value_58 = value_55.cells[value_57].get()
                            if 2.0 == 0.0:
                                value_59 = float('nan')
                            else:
                                try:
                                    value_59 = math.fmod(value_58, 2.0)
                                except ValueError:
                                    value_59 = float('nan')
                            value_60 = value_59 == 0.0
                            value_51 = value_60
                        if value_51:
                            try:
                                value_61 = "1"
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_61,))
                                _roots.operands[0].append(value_62)
                                return value_62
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
                        value_63 = local_t2p_l1172_1d2f792765_0.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1172_1d2f792765_0.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_66, value_70)
                        _stmt_stack[-1].append(value_71)
                        _roots.operands[0].append(value_71)
                        return value_71
                    except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, value_75)
                value_77 = value_76 > 1.0
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
                        _stmt_stack[-1].append(value_78)
                        _roots.operands[0].append(value_78)
                        return value_78
                    except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = len(value_82.cells)
                value_84 = int(value_83) & ((1 << 64) - 1)
                value_85 = float(value_84)
                value_86 = value_85 == 1.0
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l1173_1088a66643_1.get()
                    _stmt_stack[-1].append(value_88)
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88.get()
                    _stmt_stack[-1].append(value_89)
                    value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                    _stmt_stack[-1].append(value_90)
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90.get()
                    _stmt_stack[-1].append(value_91)
                    value_92 = 0.0
                    if math.isnan(value_92):
                        value_92 = 0
                    elif math.isinf(value_92):
                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                    else:
                        value_92 = int(value_92)
                    value_93 = int(value_92) & ((1 << 64) - 1)
                    if value_93 < 0 or value_93 >= len(value_91.cells):
                        raise PortableFault(1, None)
                    value_94 = value_91.cells[value_93].get()
                    value_95 = value_94 == 1.0
                    value_87 = value_95
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l1172_1d2f792765_0.get()
                        _stmt_stack[-1].append(value_96)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l1172_1d2f792765_0.get()
                        _stmt_stack[-1].append(value_100)
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_99, value_103)
                        _stmt_stack[-1].append(value_104)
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
                value_105 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_105)
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148209____4002a2da9f.get()
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_108, value_112)
                value_114 = value_113 >= 0.0
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
                        _stmt_stack[-1].append(value_115)
                        _roots.operands[0].append(value_115)
                        return value_115
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_shiftAmount_150458____6bde58c3f6(state, value_119)
                local_t2p_l1174_300cd6e339_120 = value_120
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_122 = local_t2p_l1172_1d2f792765_0.get()
                _stmt_stack[-1].append(value_122)
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122.get()
                _stmt_stack[-1].append(value_123)
                value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                _stmt_stack[-1].append(value_124)
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _stmt_stack[-1].append(value_125)
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_128 == 1.0
                value_130 = value_129
                if value_129:
                    value_131 = local_t2p_l1172_1d2f792765_0.get()
                    _stmt_stack[-1].append(value_131)
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131.get()
                    _stmt_stack[-1].append(value_132)
                    value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                    _stmt_stack[-1].append(value_133)
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133.get()
                    _stmt_stack[-1].append(value_134)
                    value_135 = 0.0
                    if math.isnan(value_135):
                        value_135 = 0
                    elif math.isinf(value_135):
                        value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                    else:
                        value_135 = int(value_135)
                    value_136 = int(value_135) & ((1 << 64) - 1)
                    if value_136 < 0 or value_136 >= len(value_134.cells):
                        raise PortableFault(1, None)
                    value_137 = value_134.cells[value_136].get()
                    value_138 = value_137 == 2.0
                    value_130 = value_138
                if value_130:
                    try:
                        value_139 = local_t2p_l1174_300cd6e339_120
                        value_140 = local_t2p_l1174_300cd6e339_120
                        if 64.0 == 0.0:
                            value_141 = float('nan')
                        else:
                            try:
                                value_141 = math.fmod(value_140, 64.0)
                            except ValueError:
                                value_141 = float('nan')
                        value_142 = value_139 - value_141
                        if 64.0 == 0.0:
                            value_143 = float('nan') if value_142 == 0.0 or math.isnan(value_142) else math.copysign(float('inf'), value_142 * math.copysign(1.0, 64.0))
                        else:
                            value_143 = value_142 / 64.0
                        value_144 = 1.0 + value_143
                        local_t2p_l1175_28e549dce9_144 = value_144
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l1175_28e549dce9_144
                        value_147 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__7c4d909b0f.get()
                        value_148 = value_146 > value_147
                        if value_148:
                            _stmt_stack.append([])
                            try:
                                value_149 = unit_51fda80c043a.fn_t2p_rt_core_ts_bigintTooBig_149292____d0ba498a55(state)
                                _stmt_stack[-1].append(value_149)
                                _roots.operands[0].append(value_149)
                                return value_149
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_150 = local_t2p_l1172_1d2f792765_0.get()
                        _stmt_stack[-1].append(value_150)
                        if value_150 is None:
                            raise PortableFault(1, None)
                        value_151 = value_150.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                        value_153 = value_152
                        if value_152:
                            value_154 = local_t2p_l1174_300cd6e339_120
                            if 2.0 == 0.0:
                                value_155 = float('nan')
                            else:
                                try:
                                    value_155 = math.fmod(value_154, 2.0)
                                except ValueError:
                                    value_155 = float('nan')
                            value_156 = value_155 == 1.0
                            value_153 = value_156
                        value_157 = _Cell(value_153)
                        _stmt_stack[-1].append(value_157)
                        with _roots.heap.scope_context:
                            try:
                                value_158 = _Cell(1.0)
                                value_159 = _Vector([value_158], 1)
                                local_t2p_l1176_0132ea759c_159 = _roots.bind(_Cell(value_159))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l1176_0132ea759c_159)
                            value_162 = value_161
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = local_t2p_l1174_300cd6e339_120
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, value_163, value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_157, value_167)
                        _stmt_stack[-1].append(value_168)
                        _roots.operands[0].append(value_168)
                        return value_168
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            try:
                                value_169 = _Vector([], 0)
                                local_t2p_l1177_430b8f22ad_169 = _roots.bind(_Cell(value_169))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_171 = _roots.keep(local_t2p_l1177_430b8f22ad_169)
                            value_172 = value_171
                        value_173 = _roots.keep(unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_172))
                        local_t2p_l1178_c094519707_173 = _roots.bind(_Cell(value_173))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_175 = _roots.keep(local_t2p_l1178_c094519707_173)
                    value_176 = value_175
                local_t2p_l1179_e093c216ba_176 = _roots.bind(_Cell(value_176))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1180_69ee3a64e9_177 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_179 = local_t2p_l1172_1d2f792765_0.get()
                local_t2p_l1181_a60fc97425_179 = _roots.bind(_Cell(value_179))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_181 = local_t2p_l1174_300cd6e339_120
                if 2.0 == 0.0:
                    value_182 = float('nan')
                else:
                    try:
                        value_182 = math.fmod(value_181, 2.0)
                    except ValueError:
                        value_182 = float('nan')
                value_183 = value_182 == 1.0
                if value_183:
                    try:
                        value_184 = local_t2p_l1172_1d2f792765_0.get()
                        local_t2p_l1179_e093c216ba_176.value = value_184
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l1180_69ee3a64e9_177 = True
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
                value_185 = local_t2p_l1174_300cd6e339_120
                value_186 = local_t2p_l1174_300cd6e339_120
                if 2.0 == 0.0:
                    value_187 = float('nan')
                else:
                    try:
                        value_187 = math.fmod(value_186, 2.0)
                    except ValueError:
                        value_187 = float('nan')
                value_188 = value_185 - value_187
                if 2.0 == 0.0:
                    value_189 = float('nan') if value_188 == 0.0 or math.isnan(value_188) else math.copysign(float('inf'), value_188 * math.copysign(1.0, 2.0))
                else:
                    value_189 = value_188 / 2.0
                local_t2p_l1174_300cd6e339_120 = value_189
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_190 = local_t2p_l1174_300cd6e339_120
                        value_191 = value_190 != 0.0
                        value_192 = value_191
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_192:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_193 = local_t2p_l1181_a60fc97425_179.get()
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l1181_a60fc97425_179.get()
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_73e301235121.fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160(state, value_194, value_196)
                            _stmt_stack[-1].append(value_197)
                            local_t2p_l1181_a60fc97425_179.value = value_197
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_198 = local_t2p_l1174_300cd6e339_120
                            if 2.0 == 0.0:
                                value_199 = float('nan')
                            else:
                                try:
                                    value_199 = math.fmod(value_198, 2.0)
                                except ValueError:
                                    value_199 = float('nan')
                            value_200 = value_199 == 1.0
                            if value_200:
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l1180_69ee3a64e9_177
                                    value_202 = not (value_201)
                                    if value_202:
                                        def value_203():
                                            nonlocal local_t2p_l1174_300cd6e339_120, local_t2p_l1180_69ee3a64e9_177
                                            try:
                                                value_204 = local_t2p_l1181_a60fc97425_179.get()
                                                local_t2p_l1179_e093c216ba_176.value = value_204
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                local_t2p_l1180_69ee3a64e9_177 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_203()
                                    else:
                                        def value_205():
                                            nonlocal local_t2p_l1174_300cd6e339_120, local_t2p_l1180_69ee3a64e9_177
                                            with _roots.heap.statement_context:
                                                value_206 = local_t2p_l1179_e093c216ba_176.get()
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = _Cell(value_206)
                                                _stmt_stack[-1].append(value_207)
                                                value_208 = local_t2p_l1181_a60fc97425_179.get()
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = _Cell(value_208)
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = unit_73e301235121.fn_t2p_rt_core_ts_bigintMultiplySigned_1500_1282dff160(state, value_207, value_209)
                                                _stmt_stack[-1].append(value_210)
                                                local_t2p_l1179_e093c216ba_176.value = value_210
                                        value_205()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_211 = local_t2p_l1174_300cd6e339_120
                            value_212 = local_t2p_l1174_300cd6e339_120
                            if 2.0 == 0.0:
                                value_213 = float('nan')
                            else:
                                try:
                                    value_213 = math.fmod(value_212, 2.0)
                                except ValueError:
                                    value_213 = float('nan')
                            value_214 = value_211 - value_213
                            if 2.0 == 0.0:
                                value_215 = float('nan') if value_214 == 0.0 or math.isnan(value_214) else math.copysign(float('inf'), value_214 * math.copysign(1.0, 2.0))
                            else:
                                value_215 = value_214 / 2.0
                            local_t2p_l1174_300cd6e339_120 = value_215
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
                value_216 = local_t2p_l1179_e093c216ba_176.get()
                _stmt_stack[-1].append(value_216)
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216.get()
                _stmt_stack[-1].append(value_217)
                value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = local_t2p_l1179_e093c216ba_176.get()
                _stmt_stack[-1].append(value_220)
                if value_220 is None:
                    raise PortableFault(1, None)
                value_221 = value_220.get()
                _stmt_stack[-1].append(value_221)
                value_222 = (value_221._fields[1].get() if value_221._addressed & (1 << 1) else value_221._fields[1])
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_219, value_223)
                _stmt_stack[-1].append(value_224)
                _roots.operands[0].append(value_224)
                return value_224
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513 = False
def fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1, local_t2p_l1204_5d71d4aaad_2):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513"
    global _linked_fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513 = True
    with state._heap.frame(state, (local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1, local_t2p_l1204_5d71d4aaad_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1203_39f90e2dc3_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 8
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l1204_5d71d4aaad_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = value_8.tag
                    value_10 = value_9 == 8
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1202_1dbed34ea7_0.get()
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1203_39f90e2dc3_1.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13.tag != 8:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1204_5d71d4aaad_2.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16.tag != 8:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f(state, value_12, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("Cannot mix BigInt and other types, use explicit conversions")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_20)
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

_linked_fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5 = False
def fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, local_t2p_l1211_2004cbb1f3_0, local_t2p_l1212_1a9f128058_1):
    "Generated function: fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5"
    global _linked_fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5 = True
    with state._heap.frame(state, (local_t2p_l1211_2004cbb1f3_0, local_t2p_l1212_1a9f128058_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1211_2004cbb1f3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1212_1a9f128058_1.get()
                        value_7 = value_6 > 0.0
                        if value_7:
                            value_8 = "Add"
                        else:
                            value_8 = "Sub"
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1211_2004cbb1f3_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 8:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("1")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_bigintOperation_153175____cb8ddfd43f(state, value_9, value_12, value_13)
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
                value_15 = local_t2p_l1211_2004cbb1f3_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_16)
                value_18 = local_t2p_l1212_1a9f128058_1.get()
                value_19 = value_17 + value_18
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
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

_linked_fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624 = False
def fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624(state, local_t2p_l1335_3202cb875a_0, local_t2p_l1336_2c2947d66e_1):
    "Generated function: fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624"
    global _linked_fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624 = True
    with state._heap.frame(state, (local_t2p_l1335_3202cb875a_0, local_t2p_l1336_2c2947d66e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1335_3202cb875a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("startsWith")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1337_2c99b6794c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1337_2c99b6794c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1336_2c2947d66e_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("startsWith")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_rejectRegExp_163747____527e007933(state, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1336_2c2947d66e_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_162391____e2778af36f(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1338_7ba322e636_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1338_7ba322e636_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1336_2c2947d66e_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(1.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_24)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1337_2c99b6794c_6
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_163958____500368f993(state, value_26, value_27, value_33)
                local_t2p_l1339_d829d05837_34 = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l1337_2c99b6794c_6
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1338_7ba322e636_18
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1339_d829d05837_34
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_unitsMatchAt_164089____4f7625298d(state, value_37, value_39, value_41)
                value_43 = value_42
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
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

_linked_fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187 = False
def fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187(state, local_t2p_l1521_01997123cb_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187"
    global _linked_fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_asciiPrimary_179262____0a38e73187 = True
    with state._heap.frame(state, (local_t2p_l1521_01997123cb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1521_01997123cb_0.get()
                value_3 = value_2 >= 97.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l1521_01997123cb_0.get()
                    value_6 = value_5 <= 122.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l1521_01997123cb_0.get()
                        return value_7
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
                value_8 = local_t2p_l1521_01997123cb_0.get()
                value_9 = value_8 >= 65.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l1521_01997123cb_0.get()
                    value_12 = value_11 <= 90.0
                    value_10 = value_12
                if value_10:
                    try:
                        value_13 = local_t2p_l1521_01997123cb_0.get()
                        value_14 = value_13 + 32.0
                        return value_14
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
                try:
                    local_t2p_l1522_212f692a1a_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l1522_212f692a1a_14
                            value_17 = state.global_t2p_rt_core_ts_asciiCollation_179065____48800960f6.get()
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
                                value_24 = state.global_t2p_rt_core_ts_asciiCollation_179065____48800960f6.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l1522_212f692a1a_14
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
                                value_30 = local_t2p_l1521_01997123cb_0.get()
                                value_31 = value_29 == value_30
                                if value_31:
                                    try:
                                        value_32 = local_t2p_l1522_212f692a1a_14
                                        value_33 = value_32 + 1.0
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l1522_212f692a1a_14
                                value_35 = value_34 + 1.0
                                local_t2p_l1522_212f692a1a_14 = value_35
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
                return 0.0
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

_linked_fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407 = False
def fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407(state, local_t2p_l1654_2f434f69d8_0, local_t2p_l1655_2e621b3027_1):
    "Generated function: fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407"
    global _linked_fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayPush_194406____25d2f36407 = True
    with state._heap.frame(state, (local_t2p_l1654_2f434f69d8_0, local_t2p_l1655_2e621b3027_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1654_2f434f69d8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1656_22616d5f26_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1657_176301b59b_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l1657_176301b59b_6
                            value_9 = local_t2p_l1655_2e621b3027_1.get()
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
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l1654_2f434f69d8_0.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l1656_22616d5f26_5
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1655_2e621b3027_1.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1657_176301b59b_6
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
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSetIndex_56206____4b5269c18b(state, value_17, value_19, value_26)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = local_t2p_l1656_22616d5f26_5
                                value_29 = value_28 + 1.0
                                local_t2p_l1656_22616d5f26_5 = value_29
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
                                value_30 = local_t2p_l1657_176301b59b_6
                                value_31 = value_30 + 1.0
                                local_t2p_l1657_176301b59b_6 = value_31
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
                value_32 = local_t2p_l1654_2f434f69d8_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("length")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1656_22616d5f26_5
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
                _stmt_stack[-1].append(value_37)
                state._heap.poll()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_33, value_34, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l1656_22616d5f26_5
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                _stmt_stack[-1].append(value_42)
                state._heap.poll()
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be = False
def fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be(state, local_t2p_l1721_2091e83c55_0, local_t2p_l1722_6f7e1af8a8_1, local_t2p_l1723_8c3b309948_2, local_t2p_l1724_6f8d172757_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be"
    global _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be, unit_232313f05355, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be = True
    with state._heap.frame(state, (local_t2p_l1721_2091e83c55_0, local_t2p_l1722_6f7e1af8a8_1, local_t2p_l1723_8c3b309948_2, local_t2p_l1724_6f8d172757_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1722_6f7e1af8a8_1.get()
                value_6 = value_5 >= 9007199254740991.0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = local_t2p_l1724_6f8d172757_3.get()
                                local_t2p_l1725_8f6917fb6b_7 = value_7
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = local_t2p_l1725_8f6917fb6b_7
                            value_10 = value_9 == 0.0
                            if value_10:
                                value_11 = "0"
                            else:
                                value_12 = local_t2p_l1725_8f6917fb6b_7
                                value_13 = _roots.keep(_t2p_float_text(value_12, 64, "Decimal"))
                                value_11 = value_13
                            value_14 = _roots.keep(value_11)
                        value_15 = "Flattening " + value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l1722_6f7e1af8a8_1.get()
                                local_t2p_l1726_00abcf0e1f_16 = value_16
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = local_t2p_l1726_00abcf0e1f_16
                            value_19 = value_18 == 0.0
                            if value_19:
                                value_20 = "0"
                            else:
                                value_21 = local_t2p_l1726_00abcf0e1f_16
                                value_22 = _roots.keep(_t2p_float_text(value_21, 64, "Decimal"))
                                value_20 = value_22
                            value_23 = _roots.keep(value_20)
                        value_24 = value_23 + " is disallowed, as the total surpasses 2**53-1"
                        value_25 = " elements on an array-like of length " + value_24
                        value_26 = value_15 + value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l1722_6f7e1af8a8_1.get()
                        return value_29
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
                value_30 = local_t2p_l1721_2091e83c55_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l1722_6f7e1af8a8_1.get()
                        local_t2p_l1727_5c9ab8bba3_32 = value_32
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l1727_5c9ab8bba3_32
                    value_35 = value_34 == 0.0
                    if value_35:
                        value_36 = "0"
                    else:
                        value_37 = local_t2p_l1727_5c9ab8bba3_32
                        value_38 = _roots.keep(_t2p_float_text(value_37, 64, "Decimal"))
                        value_36 = value_38
                    value_39 = _roots.keep(value_36)
                value_40 = "" + value_39
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                _stmt_stack[-1].append(value_42)
                state._heap.poll()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1723_8c3b309948_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_31, value_43, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l1722_6f7e1af8a8_1.get()
                value_48 = value_47 + 1.0
                return value_48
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

_linked_fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157 = False
def fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157(state, local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157"
    global _linked_fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157 = True
    with state._heap.frame(state, (local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1784_efa9f9f464_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1786_18075c2c29_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1785_f7aec42a27_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1787_4c4167fdca_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1787_4c4167fdca_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1787_4c4167fdca_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1785_f7aec42a27_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1788_4e6c2848ab_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1788_4e6c2848ab_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1789_cf36b144ac_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l1789_cf36b144ac_19
                            value_22 = local_t2p_l1786_18075c2c29_5
                            value_23 = value_21 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l1784_efa9f9f464_0.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l1789_cf36b144ac_19
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_26, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l1790_450274f35e_29 = _roots.bind(_Cell(value_29))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l1787_4c4167fdca_10
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l1788_4e6c2848ab_18
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_35 = local_t2p_l1790_450274f35e_29.get()
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = _Cell(value_35)
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = local_t2p_l1789_cf36b144ac_19
                                            value_38 = value_37
                                            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
                                            _stmt_stack[-1].append(value_39)
                                            state._heap.poll()
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = local_t2p_l1784_efa9f9f464_0.get()
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _roots.keep(_Vector([value_36, value_40, value_42], 3))
                                            local_t2p_l1791_50f7ecbecc_43 = _roots.bind(_Cell(value_43))
                                        value_45 = _roots.keep(local_t2p_l1791_50f7ecbecc_43)
                                        value_46 = value_45
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_32, value_34, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                                    if value_50:
                                        def value_51():
                                            nonlocal local_t2p_l1786_18075c2c29_5, local_t2p_l1789_cf36b144ac_19
                                            with _roots.heap.statement_context:
                                                value_52 = local_t2p_l1790_450274f35e_29.get()
                                                _stmt_stack[-1].append(value_52)
                                                _roots.operands[0].append(value_52)
                                                return (value_52,)
                                        _forwarded = value_51()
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
                                value_53 = local_t2p_l1789_cf36b144ac_19
                                value_54 = value_53 + 1.0
                                local_t2p_l1789_cf36b144ac_19 = value_54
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
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_55)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507 = False
def fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507(state, local_t2p_l2019_15fb981a03_0, local_t2p_l2020_a4e788f130_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507"
    global _linked_fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_sortMergeAt_224767____dc3c271507 = True
    with state._heap.frame(state, (local_t2p_l2019_15fb981a03_0, local_t2p_l2020_a4e788f130_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2019_15fb981a03_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                local_t2p_l2021_6c11494aa6_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l2019_15fb981a03_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = local_t2p_l2020_a4e788f130_1.get()
                value_12 = value_11
                if math.isnan(value_12):
                    value_12 = 0
                elif math.isinf(value_12):
                    value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                else:
                    value_12 = int(value_12)
                value_13 = int(value_12) & ((1 << 64) - 1)
                if value_13 < 0 or value_13 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_14 = value_10.cells[value_13].get()
                local_t2p_l2022_abd7266ad3_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l2019_15fb981a03_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = local_t2p_l2020_a4e788f130_1.get()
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
                local_t2p_l2023_216a383f8e_23 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l2019_15fb981a03_0.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = local_t2p_l2020_a4e788f130_1.get()
                value_30 = value_29 + 1.0
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_33 = value_28.cells[value_32].get()
                local_t2p_l2024_1b5c157ef9_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = local_t2p_l2019_15fb981a03_0.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = local_t2p_l2020_a4e788f130_1.get()
                value_40 = value_39 + 1.0
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_43 = value_38.cells[value_42].get()
                local_t2p_l2025_8c86e5e9eb_43 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l2019_15fb981a03_0.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    value_46 = value_50
                except PortableFault as value_51:
                    value_45 = value_51
                    value_46 = None
                value_52 = local_t2p_l2020_a4e788f130_1.get()
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = local_t2p_l2023_216a383f8e_23
                value_56 = local_t2p_l2025_8c86e5e9eb_43
                value_57 = value_55 + value_56
                if value_45 is not None:
                    raise value_45
                if value_54 < 0 or value_54 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_46.cells[value_54].value = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l2020_a4e788f130_1.get()
                value_59 = local_t2p_l2021_6c11494aa6_5
                value_60 = value_59 - 3.0
                value_61 = value_58 == value_60
                if value_61:
                    try:
                        value_62 = None
                        try:
                            value_64 = local_t2p_l2019_15fb981a03_0.get()
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_63 = value_67
                        except PortableFault as value_68:
                            value_62 = value_68
                            value_63 = None
                        value_69 = local_t2p_l2020_a4e788f130_1.get()
                        value_70 = value_69 + 1.0
                        value_71 = value_70
                        if math.isnan(value_71):
                            value_71 = 0
                        elif math.isinf(value_71):
                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                        else:
                            value_71 = int(value_71)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        value_73 = local_t2p_l2019_15fb981a03_0.get()
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        value_77 = local_t2p_l2020_a4e788f130_1.get()
                        value_78 = value_77 + 2.0
                        value_79 = value_78
                        if math.isnan(value_79):
                            value_79 = 0
                        elif math.isinf(value_79):
                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                        else:
                            value_79 = int(value_79)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        if value_80 < 0 or value_80 >= len(value_76.cells):
                            raise PortableFault(1, None)
                        value_81 = value_76.cells[value_80].get()
                        if value_62 is not None:
                            raise value_62
                        if value_72 < 0 or value_72 >= len(value_63.cells):
                            raise PortableFault(1, None)
                        value_63.cells[value_72].value = value_81
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_82 = None
                        try:
                            value_84 = local_t2p_l2019_15fb981a03_0.get()
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_83 = value_87
                        except PortableFault as value_88:
                            value_82 = value_88
                            value_83 = None
                        value_89 = local_t2p_l2020_a4e788f130_1.get()
                        value_90 = value_89 + 1.0
                        value_91 = value_90
                        if math.isnan(value_91):
                            value_91 = 0
                        elif math.isinf(value_91):
                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                        else:
                            value_91 = int(value_91)
                        value_92 = int(value_91) & ((1 << 64) - 1)
                        value_93 = local_t2p_l2019_15fb981a03_0.get()
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        value_95 = (value_94._fields[4].get() if value_94._addressed & (1 << 4) else value_94._fields[4])
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        value_97 = local_t2p_l2020_a4e788f130_1.get()
                        value_98 = value_97 + 2.0
                        value_99 = value_98
                        if math.isnan(value_99):
                            value_99 = 0
                        elif math.isinf(value_99):
                            value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                        else:
                            value_99 = int(value_99)
                        value_100 = int(value_99) & ((1 << 64) - 1)
                        if value_100 < 0 or value_100 >= len(value_96.cells):
                            raise PortableFault(1, None)
                        value_101 = value_96.cells[value_100].get()
                        if value_82 is not None:
                            raise value_82
                        if value_92 < 0 or value_92 >= len(value_83.cells):
                            raise PortableFault(1, None)
                        value_83.cells[value_92].value = value_101
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_102 = None
                        try:
                            value_104 = local_t2p_l2019_15fb981a03_0.get()
                            if value_104 is None:
                                raise PortableFault(1, None)
                            value_105 = value_104.get()
                            value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            value_103 = value_107
                        except PortableFault as value_108:
                            value_102 = value_108
                            value_103 = None
                        value_109 = local_t2p_l2020_a4e788f130_1.get()
                        value_110 = value_109 + 1.0
                        value_111 = value_110
                        if math.isnan(value_111):
                            value_111 = 0
                        elif math.isinf(value_111):
                            value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                        else:
                            value_111 = int(value_111)
                        value_112 = int(value_111) & ((1 << 64) - 1)
                        value_113 = local_t2p_l2019_15fb981a03_0.get()
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        value_115 = (value_114._fields[5].get() if value_114._addressed & (1 << 5) else value_114._fields[5])
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        value_117 = local_t2p_l2020_a4e788f130_1.get()
                        value_118 = value_117 + 2.0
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
                        if value_102 is not None:
                            raise value_102
                        if value_112 < 0 or value_112 >= len(value_103.cells):
                            raise PortableFault(1, None)
                        value_103.cells[value_112].value = value_121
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
                value_122 = None
                try:
                    value_124 = local_t2p_l2019_15fb981a03_0.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    value_123 = value_125
                except PortableFault as value_126:
                    value_122 = value_126
                    value_123 = None
                value_127 = local_t2p_l2021_6c11494aa6_5
                value_128 = value_127 - 1.0
                if value_122 is not None:
                    raise value_122
                value_123._cell(6).value = value_128
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_131)
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131.get()
                _stmt_stack[-1].append(value_132)
                value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_135)
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135.get()
                _stmt_stack[-1].append(value_136)
                value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                _stmt_stack[-1].append(value_137)
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l2024_1b5c157ef9_33
                value_140 = value_139
                if math.isnan(value_140):
                    value_140 = 0
                elif math.isinf(value_140):
                    value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                else:
                    value_140 = int(value_140)
                value_141 = int(value_140) & ((1 << 64) - 1)
                if value_141 < 0 or value_141 >= len(value_138.cells):
                    raise PortableFault(1, None)
                value_142 = value_138.cells[value_141].get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l2022_abd7266ad3_14
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = local_t2p_l2023_216a383f8e_23
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(0.0)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortGallopRight_217896____7dbbdc9cec(state, value_130, value_134, value_143, value_145, value_147, value_148)
                local_t2p_l2026_c3ce8ca4e1_149 = value_149
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l2022_abd7266ad3_14
                value_152 = local_t2p_l2026_c3ce8ca4e1_149
                value_153 = value_151 + value_152
                local_t2p_l2022_abd7266ad3_14 = value_153
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_154 = local_t2p_l2023_216a383f8e_23
                value_155 = local_t2p_l2026_c3ce8ca4e1_149
                value_156 = value_154 - value_155
                local_t2p_l2023_216a383f8e_23 = value_156
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_157 = local_t2p_l2023_216a383f8e_23
                value_158 = value_157 == 0.0
                if value_158:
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
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_161)
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161.get()
                _stmt_stack[-1].append(value_162)
                value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_165)
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165.get()
                _stmt_stack[-1].append(value_166)
                value_167 = (value_166._fields[0].get() if value_166._addressed & (1 << 0) else value_166._fields[0])
                _stmt_stack[-1].append(value_167)
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167.get()
                _stmt_stack[-1].append(value_168)
                value_169 = local_t2p_l2022_abd7266ad3_14
                value_170 = local_t2p_l2023_216a383f8e_23
                value_171 = value_169 + value_170
                value_172 = value_171 - 1.0
                value_173 = value_172
                if math.isnan(value_173):
                    value_173 = 0
                elif math.isinf(value_173):
                    value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                else:
                    value_173 = int(value_173)
                value_174 = int(value_173) & ((1 << 64) - 1)
                if value_174 < 0 or value_174 >= len(value_168.cells):
                    raise PortableFault(1, None)
                value_175 = value_168.cells[value_174].get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l2024_1b5c157ef9_33
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l2025_8c86e5e9eb_43
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l2025_8c86e5e9eb_43
                value_182 = value_181 - 1.0
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_73e301235121.fn_t2p_rt_core_ts_sortGallopLeft_216719____dd1af1d468(state, value_160, value_164, value_176, value_178, value_180, value_183)
                local_t2p_l2025_8c86e5e9eb_43 = value_184
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_185 = local_t2p_l2025_8c86e5e9eb_43
                value_186 = value_185 == 0.0
                if value_186:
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
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l2023_216a383f8e_23
                value_188 = local_t2p_l2025_8c86e5e9eb_43
                value_189 = value_187 <= value_188
                if value_189:
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l2019_15fb981a03_0.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l2022_abd7266ad3_14
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l2023_216a383f8e_23
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l2024_1b5c157ef9_33
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = local_t2p_l2025_8c86e5e9eb_43
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_sortMergeLow_219212____bf51f08a74(state, value_191, value_193, value_195, value_197, value_199)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_201 = local_t2p_l2019_15fb981a03_0.get()
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = local_t2p_l2022_abd7266ad3_14
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l2023_216a383f8e_23
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l2024_1b5c157ef9_33
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = local_t2p_l2025_8c86e5e9eb_43
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortMergeHigh_222003____fd2e40dbf9(state, value_202, value_204, value_206, value_208, value_210)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031 = False
def fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031(state, local_t2p_l2078_8b5896a18e_0, local_t2p_l2079_8512047026_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031"
    global _linked_fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031 = True
    with state._heap.frame(state, (local_t2p_l2078_8b5896a18e_0, local_t2p_l2079_8512047026_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2079_8512047026_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2080_34b6c3a29c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2080_34b6c3a29c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2080_34b6c3a29c_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_sortRequireComparator_214_8beeed7849(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2078_8b5896a18e_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_16], 1))
                        local_t2p_l2081_91e746e817_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l2081_91e746e817_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_12, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2082_b133ec412f_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2082_b133ec412f_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l2082_b133ec412f_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_sortLength_227900____1cf1c9ae87(state, value_25)
                local_t2p_l2083_eb28528119_26 = value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2083_eb28528119_26
                value_29 = value_28 > 4294967295.0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_34)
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
                with _roots.heap.scope_context:
                    try:
                        value_36 = _Vector([], 0)
                        local_t2p_l2084_d8c24e59da_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l2084_d8c24e59da_36)
                    value_39 = value_38
                local_t2p_l2085_1636a98ccb_39 = _roots.bind(_Cell(value_39))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2086_1afdb1e639_40 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2087_7ab6240dc0_41 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_43 = local_t2p_l2087_7ab6240dc0_41
                            value_44 = local_t2p_l2083_eb28528119_26
                            value_45 = value_43 < value_44
                            value_46 = value_45
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_46:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l2082_b133ec412f_22
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_49 = local_t2p_l2087_7ab6240dc0_41
                                            local_t2p_l2088_c9c74dd12a_49 = value_49
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_51 = local_t2p_l2088_c9c74dd12a_49
                                        value_52 = value_51 == 0.0
                                        if value_52:
                                            value_53 = "0"
                                        else:
                                            value_54 = local_t2p_l2088_c9c74dd12a_49
                                            value_55 = _roots.keep(_t2p_float_text(value_54, 64, "Decimal"))
                                            value_53 = value_55
                                        value_56 = _roots.keep(value_53)
                                    value_57 = "" + value_56
                                    value_58 = value_57
                                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                    _stmt_stack[-1].append(value_59)
                                    state._heap.poll()
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l2089_45b0b1a2e8_61 = _roots.bind(_Cell(value_61))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_63 = local_t2p_l2089_45b0b1a2e8_61.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = value_63.tag
                                    value_65 = value_64 == 0
                                    if value_65:
                                        def value_66():
                                            nonlocal local_t2p_l2083_eb28528119_26, local_t2p_l2086_1afdb1e639_40, local_t2p_l2087_7ab6240dc0_41
                                            try:
                                                value_67 = local_t2p_l2086_1afdb1e639_40
                                                value_68 = value_67 + 1.0
                                                local_t2p_l2086_1afdb1e639_40 = value_68
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_66()
                                    else:
                                        def value_69():
                                            nonlocal local_t2p_l2083_eb28528119_26, local_t2p_l2086_1afdb1e639_40, local_t2p_l2087_7ab6240dc0_41
                                            with _roots.heap.statement_context:
                                                value_70 = local_t2p_l2085_1636a98ccb_39.get()
                                                _stmt_stack[-1].append(value_70)
                                                if value_70 is None:
                                                    raise PortableFault(1, None)
                                                value_71 = value_70.get()
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = local_t2p_l2089_45b0b1a2e8_61.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = value_71.capacity
                                                try:
                                                    value_71.cells.append(_Cell(value_72))
                                                    value_74 = len(value_71.cells)
                                                    value_71.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                                                    if value_71.capacity != value_73:
                                                        value_71.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_69()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_75 = local_t2p_l2087_7ab6240dc0_41
                                value_76 = value_75 + 1.0
                                local_t2p_l2087_7ab6240dc0_41 = value_76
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
                value_77 = local_t2p_l2085_1636a98ccb_39.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l2080_34b6c3a29c_6
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_sortWork_226462____064b98bed3(state, value_78, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2090_40d09093cb_81 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_83 = local_t2p_l2090_40d09093cb_81
                            value_84 = local_t2p_l2086_1afdb1e639_40
                            value_85 = value_83 < value_84
                            value_86 = value_85
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_86:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l2085_1636a98ccb_39.get()
                                _stmt_stack[-1].append(value_87)
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_89)
                                state._heap.poll()
                                value_90 = value_88.capacity
                                try:
                                    value_88.cells.append(_Cell(value_89))
                                    value_91 = len(value_88.cells)
                                    value_88.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                    if value_88.capacity != value_90:
                                        value_88.owner = object()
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
                                value_92 = local_t2p_l2090_40d09093cb_81
                                value_93 = value_92 + 1.0
                                local_t2p_l2090_40d09093cb_81 = value_93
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
                value_94 = local_t2p_l2085_1636a98ccb_39.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_75f9ded744(state, local_t2p_l2159_dafe2c5c42_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_75f9ded744"
    with state._heap.frame(state, (local_t2p_l2159_dafe2c5c42_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2159_dafe2c5c42_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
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
            try:
                value_5 = local_t2p_l2159_dafe2c5c42_0.get()
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                local_t2p_l2160_492c193f66_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2160_492c193f66_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2160_492c193f66_9
                value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, None)
                value_13 = value_12 == 0
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l2160_492c193f66_9
                    value_16 = _storage._read_tag_1ace6f09ebc9cd(value_15, None)
                    value_17 = value_16 == 1
                    value_14 = value_17
                value_18 = value_14
                if not value_14:
                    value_19 = local_t2p_l2160_492c193f66_9
                    value_20 = _storage._read_tag_1ace6f09ebc9cd(value_19, None)
                    value_21 = value_20 == 5
                    value_18 = value_21
                value_22 = value_18
                if not value_18:
                    value_23 = local_t2p_l2160_492c193f66_9
                    value_24 = _storage._read_tag_1ace6f09ebc9cd(value_23, None)
                    value_25 = value_24 == 4
                    value_22 = value_25
                value_26 = value_22
                if not value_22:
                    value_27 = local_t2p_l2160_492c193f66_9
                    value_28 = _storage._read_tag_1ace6f09ebc9cd(value_27, None)
                    value_29 = value_28 == 6
                    value_26 = value_29
                value_30 = value_26
                if not value_26:
                    value_31 = local_t2p_l2160_492c193f66_9
                    value_32 = _storage._read_tag_1ace6f09ebc9cd(value_31, None)
                    value_33 = value_32 == 7
                    value_30 = value_33
                value_34 = value_30
                if not value_30:
                    value_35 = local_t2p_l2160_492c193f66_9
                    value_36 = _storage._read_tag_1ace6f09ebc9cd(value_35, None)
                    value_37 = value_36 == 9
                    value_34 = value_37
                value_38 = value_34
                if not value_34:
                    value_39 = local_t2p_l2160_492c193f66_9
                    value_40 = _storage._read_tag_1ace6f09ebc9cd(value_39, None)
                    value_41 = value_40 == 10
                    value_38 = value_41
                value_42 = value_38
                if not value_38:
                    value_43 = local_t2p_l2160_492c193f66_9
                    value_44 = _storage._read_tag_1ace6f09ebc9cd(value_43, None)
                    value_45 = value_44 == 11
                    value_42 = value_45
                value_46 = value_42
                if not value_42:
                    value_47 = local_t2p_l2160_492c193f66_9
                    value_48 = _storage._read_tag_1ace6f09ebc9cd(value_47, None)
                    value_49 = value_48 == 8
                    value_46 = value_49
                return value_46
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

_linked_fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4 = False
def fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4(state, local_t2p_l2283_2dbf54724d_0, local_t2p_l2284_7efd6eda57_1, local_t2p_l2285_cb2d10ff71_2):
    "Generated function: fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4"
    global _linked_fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4, unit_232313f05355, unit_73e301235121, unit_a3f5c78ce292, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4 = True
    with state._heap.frame(state, (local_t2p_l2283_2dbf54724d_0, local_t2p_l2284_7efd6eda57_1, local_t2p_l2285_cb2d10ff71_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2283_2dbf54724d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("construct")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2286_8007a5bccd_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2286_8007a5bccd_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2286_8007a5bccd_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l2287_275f1999bb_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2287_275f1999bb_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l2286_8007a5bccd_7
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                local_t2p_l2288_a507475d5f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2288_a507475d5f_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2288_a507475d5f_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("construct")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2289_1cf227b0d9_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2289_1cf227b0d9_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2289_1cf227b0d9_20
                value_23 = value_22.tag
                value_24 = value_23 == 0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2287_275f1999bb_11
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l2284_7efd6eda57_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2285_cb2d10ff71_2.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d(state, value_26, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l2289_1cf227b0d9_20
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2288_a507475d5f_15
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2287_275f1999bb_11
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2284_7efd6eda57_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_proxyArgumentArray_250539_c3972141f3(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l2285_cb2d10ff71_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _roots.keep(_Vector([value_37, value_41, value_43], 3))
                        local_t2p_l2290_6d1b98ad54_44 = _roots.bind(_Cell(value_44))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l2290_6d1b98ad54_44)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_33, value_35, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l2291_f043f8c07b_49 = value_49
                _roots.scopes[-1].append(local_t2p_l2291_f043f8c07b_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l2291_f043f8c07b_49
                value_52 = value_51.tag
                value_53 = value_52 != 7
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l2291_f043f8c07b_49
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_55)
                        value_57 = "'construct' on proxy: trap returned non-object ('" + value_56
                        value_58 = value_57 + "')"
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l2291_f043f8c07b_49
                _roots.operands[0].append(value_61)
                return value_61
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

_linked_fn_t2p_rt_core_ts_createProxy_261669____eaa302862b = False
def fn_t2p_rt_core_ts_createProxy_261669____eaa302862b(state, local_t2p_l2390_aae3da418d_0):
    "Generated function: fn_t2p_rt_core_ts_createProxy_261669____eaa302862b"
    global _linked_fn_t2p_rt_core_ts_createProxy_261669____eaa302862b, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_createProxy_261669____eaa302862b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_createProxy_261669____eaa302862b = True
    with state._heap.frame(state, (local_t2p_l2390_aae3da418d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2390_aae3da418d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2391_aae9182ef0_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2391_aae9182ef0_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2390_aae3da418d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2392_573713d5e5_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2392_573713d5e5_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2391_aae9182ef0_5
                value_13 = value_12.tag
                value_14 = value_13 != 7
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l2392_573713d5e5_10
                    value_17 = value_16.tag
                    value_18 = value_17 != 7
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Cannot create proxy with a non-object as target or handler")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l2391_aae9182ef0_5
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_75f9ded744(state, value_22)
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: Proxy over this exotic target needs its native object profile")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_25)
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
                        value_27 = local_t2p_l2391_aae9182ef0_5
                        value_28 = local_t2p_l2392_573713d5e5_10
                        value_29 = local_t2p_l2391_aae9182ef0_5
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_30)
                        value_32 = local_t2p_l2391_aae9182ef0_5
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_33)
                        value_35 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9371____cfcf1aebdf(value_27, value_28, True, value_31, value_34))
                        local_t2p_l2393_83f2ec8e2a_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l2393_83f2ec8e2a_35)
                    value_38 = value_37
                local_t2p_l2394_09b31e8bbe_38 = value_38
                _roots.scopes[-1].append(local_t2p_l2394_09b31e8bbe_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_40)
                state._heap.poll()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2394_09b31e8bbe_38
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(1, [value_43])
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_41, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_47)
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

def fn_t2p_rt_core_ts_proxyCreateWithTarget_263_f2ac754fb7(state, local_t2p_l2404_3c43f612dd_0, local_t2p_l2405_4b627aeded_1):
    "Generated function: fn_t2p_rt_core_ts_proxyCreateWithTarget_263_f2ac754fb7"
    with state._heap.frame(state, (local_t2p_l2404_3c43f612dd_0, local_t2p_l2405_4b627aeded_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2405_4b627aeded_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_core_ts_createProxy_261669____eaa302862b(state, value_4)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5 = False
def fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272206____1f3c1161c5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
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
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arraySort_228116____8e1e257432(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arraySort_228116____8e1e257432, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arraySort_228116____8e1e257432), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2 = False
def fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274098____f4603df4e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toWellFormed")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_stringToWellFormed_181982_f804bf2748), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_iteratorSelf_275497____fa117605ec(state, local_t2p_l2425_df8ff3e925_0, local_t2p_l2426_d559016a14_1):
    "Generated function: fn_t2p_rt_core_ts_iteratorSelf_275497____fa117605ec"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l2425_df8ff3e925_0.get()
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2425_df8ff3e925_0, local_t2p_l2426_d559016a14_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee = False
def fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee(state, local_t2p_l2436_95b0ca7cbf_0, local_t2p_l2437_5a2191b9b0_1):
    "Generated function: fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee"
    global _linked_fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee = True
    with state._heap.frame(state, (local_t2p_l2436_95b0ca7cbf_0, local_t2p_l2437_5a2191b9b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2436_95b0ca7cbf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("array-values")
                _stmt_stack[-1].append(value_7)
                value_8 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_6, value_7, value_9)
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

_linked_fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf = False
def fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf(state, local_t2p_l2438_489e55d1fb_0, local_t2p_l2439_76ef112ef2_1):
    "Generated function: fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf"
    global _linked_fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf = True
    with state._heap.frame(state, (local_t2p_l2438_489e55d1fb_0, local_t2p_l2439_76ef112ef2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2438_489e55d1fb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("array-keys")
                _stmt_stack[-1].append(value_7)
                value_8 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_6, value_7, value_9)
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

_linked_fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff = False
def fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff(state, local_t2p_l2578_5d88f8a45d_0):
    "Generated function: fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff"
    global _linked_fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_collectionIteration_29607_7b344467ff = True
    with state._heap.frame(state, (local_t2p_l2578_5d88f8a45d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2578_5d88f8a45d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("iterator")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_3, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2579_b61526281f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2579_b61526281f_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2579_b61526281f_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2578_5d88f8a45d_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = value_13.tag
                        value_15 = value_14 == 3
                        value_16 = value_15
                        if not value_15:
                            value_17 = local_t2p_l2578_5d88f8a45d_0.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = value_17.tag
                            value_19 = value_18 == 2
                            value_16 = value_19
                        if value_16:
                            value_21 = local_t2p_l2578_5d88f8a45d_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_22)
                            value_24 = value_23 + " "
                            value_25 = local_t2p_l2578_5d88f8a45d_0.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_26)
                            value_28 = value_24 + value_27
                            value_20 = value_28
                        else:
                            value_29 = local_t2p_l2578_5d88f8a45d_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_30)
                            value_20 = value_31
                        local_t2p_l2580_19b44a1460_31 = value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l2580_19b44a1460_31
                        value_34 = value_33 + " is not iterable (cannot read property Symbol(Symbol.iterator))"
                        value_35 = "" + value_34
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_36)
                        _stmt_stack[-1].append(value_37)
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
                value_38 = local_t2p_l2578_5d88f8a45d_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l2579_b61526281f_7
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7(state, value_39, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8 = False
def fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8(state, local_t2p_l2703_35e1611b86_0, local_t2p_l2704_e3d5486f4a_1):
    "Generated function: fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8"
    global _linked_fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8 = True
    with state._heap.frame(state, (local_t2p_l2703_35e1611b86_0, local_t2p_l2704_e3d5486f4a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2703_35e1611b86_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("delete")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2704_e3d5486f4a_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_entriesDelete_303536____571028f83a(state, value_7, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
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

_linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_02b9d4ef23 = False
def fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_02b9d4ef23(state, local_t2p_l2853_07ca7b0b3b_0):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_02b9d4ef23"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_02b9d4ef23, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_02b9d4ef23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsPrimordialGetPrototypeO_02b9d4ef23 = True
    with state._heap.frame(state, (local_t2p_l2853_07ca7b0b3b_0,)) as _roots:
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
                        value_4 = local_t2p_l2853_07ca7b0b3b_0.get()
                        value_5 = _Cell(value_4)
                        value_6 = _Vector([value_5], 1)
                        local_t2p_l2854_057b14c808_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l2854_057b14c808_6)
                    value_9 = value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, value_3, value_10)
                _stmt_stack[-1].append(value_11)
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

_linked_fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe = False
def fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe(state, local_t2p_l3017_f952c3169c_0, local_t2p_l3018_a7e44a007d_1):
    "Generated function: fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe"
    global _linked_fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe = True
    with state._heap.frame(state, (local_t2p_l3017_f952c3169c_0, local_t2p_l3018_a7e44a007d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3018_a7e44a007d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131 = False
def fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131(state, local_t2p_l3080_6973538dc5_0):
    "Generated function: fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131"
    global _linked_fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131, unit_232313f05355, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_nullishKeyLabel_353019____3c1e2bc131 = True
    with state._heap.frame(state, (local_t2p_l3080_6973538dc5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3080_6973538dc5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = local_t2p_l3080_6973538dc5_0.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_6)
                                value_8 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(True, value_7))
                                local_t2p_l3081_1a27c7a923_8 = _roots.bind(_Cell(value_8))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l3081_1a27c7a923_8)
                            value_11 = value_10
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
            try:
                value_12 = local_t2p_l3080_6973538dc5_0.get()
                if value_12.tag != 7:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                value_16 = _storage._copy_1ace6f09ebc9cd(value_15, False)
                local_t2p_l3082_3eefb7a175_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3082_3eefb7a175_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3082_3eefb7a175_16
                value_19 = _storage._read_tag_1ace6f09ebc9cd(value_18, _roots.operands[-1])
                value_20 = value_19 == 12
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l3082_3eefb7a175_16
                    value_23 = _storage._read_tag_1ace6f09ebc9cd(value_22, _roots.operands[-1])
                    value_24 = value_23 == 32
                    value_25 = value_24
                    if value_24:
                        value_26 = local_t2p_l3080_6973538dc5_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26.tag != 7:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
                        value_30 = value_29 == "Error"
                        value_25 = value_30
                    value_21 = value_25
                if value_21:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l3080_6973538dc5_0.get()
                            _stmt_stack[-1].append(value_31)
                            if value_31.tag != 7:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("name")
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            local_t2p_l3083_336ea40e31_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l3083_336ea40e31_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l3080_6973538dc5_0.get()
                            _stmt_stack[-1].append(value_37)
                            if value_37.tag != 7:
                                raise PortableFault(1, None)
                            value_38 = value_37._read(0)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("message")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l3084_f685f97cf2_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l3084_f685f97cf2_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l3083_336ea40e31_35
                            value_44 = value_43.tag
                            value_45 = value_44 == 4
                            if value_45:
                                value_47 = local_t2p_l3083_336ea40e31_35
                                if value_47.tag != 4:
                                    raise PortableFault(1, None)
                                value_48 = value_47._read(0)
                                value_46 = value_48
                            else:
                                value_46 = ""
                            local_t2p_l3085_63f9d12ae0_48 = value_46
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l3084_f685f97cf2_41
                            value_51 = value_50.tag
                            value_52 = value_51 == 4
                            if value_52:
                                value_54 = local_t2p_l3084_f685f97cf2_41
                                if value_54.tag != 4:
                                    raise PortableFault(1, None)
                                value_55 = value_54._read(0)
                                value_53 = value_55
                            else:
                                value_53 = ""
                            local_t2p_l3086_892418af40_55 = value_53
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_57 = local_t2p_l3085_63f9d12ae0_48
                                    value_58 = value_57 == ""
                                    if value_58:
                                        value_60 = local_t2p_l3086_892418af40_55
                                        value_59 = value_60
                                    else:
                                        value_61 = local_t2p_l3086_892418af40_55
                                        value_62 = value_61 == ""
                                        if value_62:
                                            value_64 = local_t2p_l3085_63f9d12ae0_48
                                            value_63 = value_64
                                        else:
                                            value_65 = local_t2p_l3085_63f9d12ae0_48
                                            value_66 = value_65 + ": "
                                            value_67 = local_t2p_l3086_892418af40_55
                                            value_68 = value_66 + value_67
                                            value_63 = value_68
                                        value_59 = value_63
                                    value_69 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(True, value_59))
                                    local_t2p_l3087_7b0a48139a_69 = _roots.bind(_Cell(value_69))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_71 = _roots.keep(local_t2p_l3087_7b0a48139a_69)
                                value_72 = value_71
                            _roots.operands[0].append(value_72)
                            return value_72
                        except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l3080_6973538dc5_0.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_74)
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l3082_3eefb7a175_16
                    value_78 = _storage._read_tag_1ace6f09ebc9cd(value_77, _roots.operands[-1])
                    value_79 = value_78 != 1
                    value_76 = value_79
                if value_76:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l3080_6973538dc5_0.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            with _roots.heap.scope_context:
                                try:
                                    value_82 = _Vector([], 0)
                                    local_t2p_l3088_7b8e00f3dc_82 = _roots.bind(_Cell(value_82))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_84 = _roots.keep(local_t2p_l3088_7b8e00f3dc_82)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionToString_265606___42e6f5c07c(state, value_81, value_86)
                            _stmt_stack[-1].append(value_87)
                            local_t2p_l3089_6c67b09c7d_87 = value_87
                            _roots.scopes[-1].append(local_t2p_l3089_6c67b09c7d_87)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l3089_6c67b09c7d_87
                            value_90 = value_89.tag
                            value_91 = value_90 == 4
                            value_92 = value_91
                            if value_91:
                                value_93 = local_t2p_l3089_6c67b09c7d_87
                                if value_93.tag != 4:
                                    raise PortableFault(1, None)
                                value_94 = value_93._read(0)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_95)
                                value_97 = value_96 <= 128.0
                                value_92 = value_97
                            if value_92:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_98 = local_t2p_l3089_6c67b09c7d_87
                                            if value_98.tag != 4:
                                                raise PortableFault(1, None)
                                            value_99 = value_98._read(0)
                                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(True, value_99)
                                            local_t2p_l3090_17efc0000e_100 = _roots.bind(_Cell(value_100))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_102 = _roots.keep(local_t2p_l3090_17efc0000e_100)
                                        value_103 = value_102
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
                        _stmt_stack.append([])
                        try:
                            value_104 = _Cell("t2p: callable property diagnostics need the native long-source rendering profile")
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_104)
                            _stmt_stack[-1].append(value_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(False, "")
                                    local_t2p_l3091_0ba2c82943_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = _roots.keep(local_t2p_l3091_0ba2c82943_106)
                                value_109 = value_108
                            _roots.operands[0].append(value_109)
                            return value_109
                        except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l3080_6973538dc5_0.get()
                _stmt_stack[-1].append(value_110)
                if value_110.tag != 7:
                    raise PortableFault(1, None)
                value_111 = value_110._read(0)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("toString")
                _stmt_stack[-1].append(value_113)
                value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9(state, value_112, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_26_5508a25d4e.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_115, value_117)
                value_119 = not (value_118)
                if value_119:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(False, "")
                                local_t2p_l3092_494ca6ec88_120 = _roots.bind(_Cell(value_120))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_122 = _roots.keep(local_t2p_l3092_494ca6ec88_120)
                            value_123 = value_122
                        _roots.operands[0].append(value_123)
                        return value_123
                    except (_Return, _Thrown) as _stmt_error:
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
                value_124 = local_t2p_l3080_6973538dc5_0.get()
                _stmt_stack[-1].append(value_124)
                if value_124.tag != 7:
                    raise PortableFault(1, None)
                value_125 = value_124._read(0)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("constructor")
                _stmt_stack[-1].append(value_127)
                value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_diagnosticDataProperty_35_1711a763d9(state, value_126, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_232313f05355.fn_t2p_rt_core_ts_diagnosticFunctionName_41_84471abba9(state, value_129)
                local_t2p_l3093_cf4d473430_130 = value_130
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = local_t2p_l3093_cf4d473430_130
                value_133 = value_132 == ""
                if value_133:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(False, "")
                                local_t2p_l3094_66de9611a2_134 = _roots.bind(_Cell(value_134))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_136 = _roots.keep(local_t2p_l3094_66de9611a2_134)
                            value_137 = value_136
                        _roots.operands[0].append(value_137)
                        return value_137
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_138 = local_t2p_l3093_cf4d473430_130
                        value_139 = value_138 + ">"
                        value_140 = "#<" + value_139
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_352958____685cba1508(True, value_140)
                        local_t2p_l3095_86cc3503ae_141 = _roots.bind(_Cell(value_141))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_143 = _roots.keep(local_t2p_l3095_86cc3503ae_141)
                    value_144 = value_143
                _roots.operands[0].append(value_144)
                return value_144
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005 = False
def fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005"
    global _linked_fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Object")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(1.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectConstruct_359956____e7979f66ce(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectConstruct_359956____e7979f66ce, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectConstruct_359956____e7979f66ce), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l3157_c341b06b76_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l3157_c341b06b76_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3157_c341b06b76_12
                            value_15 = value_14.tag
                            value_16 = value_15 == 7
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l3157_c341b06b76_12
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("keys")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_objectKeys_341550____830695fa3e(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectKeys_341550____830695fa3e, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_objectKeys_341550____830695fa3e), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l3157_c341b06b76_12
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("getOwnPropertyNames")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_objectOwnNames_131740____0ef74503ab), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l3157_c341b06b76_12
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("getOwnPropertySymbols")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectOwnSymbols_131393___9134d8c285), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_35, value_36, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l3157_c341b06b76_12
                                    if value_41.tag != 7:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("values")
                                    _stmt_stack[-1].append(value_44)
                                    def value_45():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_objectValues_348032____7692216236(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_objectValues_348032____7692216236, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_objectValues_348032____7692216236), (state, ))
                                    value_46 = _roots.keep(value_45())
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_43, value_44, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l3157_c341b06b76_12
                                    if value_49.tag != 7:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(0)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("entries")
                                    _stmt_stack[-1].append(value_52)
                                    def value_53():
                                        def invoke(argument0, argument1):
                                            return unit_51fda80c043a.fn_t2p_rt_core_ts_objectEntries_348363____301538f54d(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_objectEntries_348363____301538f54d, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_objectEntries_348363____301538f54d), (state, ))
                                    value_54 = _roots.keep(value_53())
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_51, value_52, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l3157_c341b06b76_12
                                    if value_57.tag != 7:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("assign")
                                    _stmt_stack[-1].append(value_60)
                                    def value_61():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectAssign_349024____1d73dea181(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectAssign_349024____1d73dea181, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectAssign_349024____1d73dea181), (state, ))
                                    value_62 = _roots.keep(value_61())
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_59, value_60, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l3157_c341b06b76_12
                                    if value_65.tag != 7:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("is")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("is")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_static_fn_361001____40a286daee), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_69, value_70, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(True)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(True)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_67, value_68, value_75, value_76, value_77, value_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l3157_c341b06b76_12
                                    if value_80.tag != 7:
                                        raise PortableFault(1, None)
                                    value_81 = value_80._read(0)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("hasOwn")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("hasOwn")
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_85)
                                    def value_86():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectHasOwn_324928____f168afe5f0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_86()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectHasOwn_324928____f168afe5f0, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectHasOwn_324928____f168afe5f0), (state, ))
                                    value_87 = _roots.keep(value_86())
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_84, value_85, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(True)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_82, value_83, value_90, value_91, value_92, value_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l3157_c341b06b76_12
                                    if value_95.tag != 7:
                                        raise PortableFault(1, None)
                                    value_96 = value_95._read(0)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("fromEntries")
                                    _stmt_stack[-1].append(value_98)
                                    def value_99():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_99()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d), (state, ))
                                    value_100 = _roots.keep(value_99())
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_97, value_98, value_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l3157_c341b06b76_12
                                    if value_103.tag != 7:
                                        raise PortableFault(1, None)
                                    value_104 = value_103._read(0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("getPrototypeOf")
                                    _stmt_stack[-1].append(value_106)
                                    def value_107():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_107()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0), (state, ))
                                    value_108 = _roots.keep(value_107())
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_105, value_106, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l3157_c341b06b76_12
                                    if value_111.tag != 7:
                                        raise PortableFault(1, None)
                                    value_112 = value_111._read(0)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("setPrototypeOf")
                                    _stmt_stack[-1].append(value_114)
                                    def value_115():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_115()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412), (state, ))
                                    value_116 = _roots.keep(value_115())
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_113, value_114, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l3157_c341b06b76_12
                                    if value_119.tag != 7:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._read(0)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("getOwnPropertyDescriptor")
                                    _stmt_stack[-1].append(value_122)
                                    def value_123():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_123()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5), (state, ))
                                    value_124 = _roots.keep(value_123())
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_121, value_122, value_125)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l3157_c341b06b76_12
                                    if value_127.tag != 7:
                                        raise PortableFault(1, None)
                                    value_128 = value_127._read(0)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell("getOwnPropertyDescriptors")
                                    _stmt_stack[-1].append(value_130)
                                    def value_131():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_131()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_41e5c3fe30), (state, ))
                                    value_132 = _roots.keep(value_131())
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_129, value_130, value_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l3157_c341b06b76_12
                                    if value_135.tag != 7:
                                        raise PortableFault(1, None)
                                    value_136 = value_135._read(0)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell("defineProperty")
                                    _stmt_stack[-1].append(value_138)
                                    def value_139():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_139()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0), (state, ))
                                    value_140 = _roots.keep(value_139())
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_137, value_138, value_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_143 = local_t2p_l3157_c341b06b76_12
                                    if value_143.tag != 7:
                                        raise PortableFault(1, None)
                                    value_144 = value_143._read(0)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell("defineProperties")
                                    _stmt_stack[-1].append(value_146)
                                    def value_147():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_147()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperties_32_61c6b2627c), (state, ))
                                    value_148 = _roots.keep(value_147())
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_145, value_146, value_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l3157_c341b06b76_12
                                    if value_151.tag != 7:
                                        raise PortableFault(1, None)
                                    value_152 = value_151._read(0)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell("create")
                                    _stmt_stack[-1].append(value_154)
                                    def value_155():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_155()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectCreate_329267____5d2a991631), (state, ))
                                    value_156 = _roots.keep(value_155())
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_153, value_154, value_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l3157_c341b06b76_12
                                    if value_159.tag != 7:
                                        raise PortableFault(1, None)
                                    value_160 = value_159._read(0)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell("isExtensible")
                                    _stmt_stack[-1].append(value_162)
                                    def value_163():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_163()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectIsExtensible_342044_a176555d70), (state, ))
                                    value_164 = _roots.keep(value_163())
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_161, value_162, value_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l3157_c341b06b76_12
                                    if value_167.tag != 7:
                                        raise PortableFault(1, None)
                                    value_168 = value_167._read(0)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell("isFrozen")
                                    _stmt_stack[-1].append(value_170)
                                    def value_171():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_171()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectIsFrozen_346828____add16313d6), (state, ))
                                    value_172 = _roots.keep(value_171())
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_169, value_170, value_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l3157_c341b06b76_12
                                    if value_175.tag != 7:
                                        raise PortableFault(1, None)
                                    value_176 = value_175._read(0)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("isSealed")
                                    _stmt_stack[-1].append(value_178)
                                    def value_179():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_179()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectIsSealed_346957____f9ac6f2477), (state, ))
                                    value_180 = _roots.keep(value_179())
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_177, value_178, value_181)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_183 = local_t2p_l3157_c341b06b76_12
                                    if value_183.tag != 7:
                                        raise PortableFault(1, None)
                                    value_184 = value_183._read(0)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell("freeze")
                                    _stmt_stack[-1].append(value_186)
                                    def value_187():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_187()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911), (state, ))
                                    value_188 = _roots.keep(value_187())
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_185, value_186, value_189)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l3157_c341b06b76_12
                                    if value_191.tag != 7:
                                        raise PortableFault(1, None)
                                    value_192 = value_191._read(0)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell("seal")
                                    _stmt_stack[-1].append(value_194)
                                    def value_195():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_195()
                                        return _Function(fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectSeal_347299____b2c86011fe), (state, ))
                                    value_196 = _roots.keep(value_195())
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_193, value_194, value_197)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l3157_c341b06b76_12
                                    if value_199.tag != 7:
                                        raise PortableFault(1, None)
                                    value_200 = value_199._read(0)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell("preventExtensions")
                                    _stmt_stack[-1].append(value_202)
                                    def value_203():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_203()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_objectPreventExtensions_3_896c500d50), (state, ))
                                    value_204 = _roots.keep(value_203())
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_201, value_202, value_205)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_207 = local_t2p_l3157_c341b06b76_12
                                    if value_207.tag != 7:
                                        raise PortableFault(1, None)
                                    value_208 = value_207._read(0)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = value_211
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_212,))
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(False)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(False)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(False)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_209, value_210, value_214, value_215, value_216, value_217)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_219 = local_t2p_l3157_c341b06b76_12
                            value_220 = value_219.tag
                            value_221 = value_220 == 7
                            if value_221:
                                _stmt_stack.append([])
                                try:
                                    value_222 = local_t2p_l3157_c341b06b76_12
                                    if value_222.tag != 7:
                                        raise PortableFault(1, None)
                                    value_223 = value_222._read(0)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell("Object")
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_224, value_225)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_227 = local_t2p_l3157_c341b06b76_12
                            state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22.value = value_227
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
                value_228 = state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22.get()
                _roots.operands[0].append(value_228)
                return value_228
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

_linked_fn_t2p_rt_core_ts_jsSubtract_366606____685250664f = False
def fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, local_t2p_l3188_4fe2df96cb_0, local_t2p_l3189_a2b5e28346_1):
    "Generated function: fn_t2p_rt_core_ts_jsSubtract_366606____685250664f"
    global _linked_fn_t2p_rt_core_ts_jsSubtract_366606____685250664f, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSubtract_366606____685250664f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSubtract_366606____685250664f = True
    with state._heap.frame(state, (local_t2p_l3188_4fe2df96cb_0, local_t2p_l3189_a2b5e28346_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3188_4fe2df96cb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_73e301235121.fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, value_4)
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3189_a2b5e28346_1.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_73e301235121.fn_t2p_rt_core_ts_plainNumeric_366499____5f72599f62(state, value_9)
                    value_11 = not (value_10)
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Sub")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l3188_4fe2df96cb_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3189_a2b5e28346_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915(state, value_12, value_14, value_16)
                        _stmt_stack[-1].append(value_17)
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
                value_18 = local_t2p_l3188_4fe2df96cb_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_19)
                value_21 = local_t2p_l3189_a2b5e28346_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_22)
                value_24 = value_20 - value_23
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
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

_linked_fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed = False
def fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed(state, local_t2p_l3212_dd6f0d125a_0, local_t2p_l3213_eb12f73439_1, local_t2p_l3214_48984233a4_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed"
    global _linked_fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_isDecimalLiteral_369598___c63d8d73ed = True
    with state._heap.frame(state, (local_t2p_l3212_dd6f0d125a_0, local_t2p_l3213_eb12f73439_1, local_t2p_l3214_48984233a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l3213_eb12f73439_1.get()
                local_t2p_l3215_10d0d0a9c3_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3215_10d0d0a9c3_4
                value_7 = local_t2p_l3214_48984233a4_2.get()
                value_8 = value_6 < value_7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l3212_dd6f0d125a_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l3215_10d0d0a9c3_4
                    value_13 = value_12
                    if math.isnan(value_13):
                        value_13 = 0
                    elif math.isinf(value_13):
                        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                    else:
                        value_13 = int(value_13)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    if value_14 < 0 or value_14 >= len(value_11.cells):
                        raise PortableFault(1, None)
                    value_15 = value_11.cells[value_14].get()
                    value_16 = value_15 == 43.0
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l3212_dd6f0d125a_0.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3215_10d0d0a9c3_4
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
                        value_24 = value_23 == 45.0
                        value_17 = value_24
                    value_9 = value_17
                if value_9:
                    try:
                        value_25 = local_t2p_l3215_10d0d0a9c3_4
                        value_26 = value_25 + 1.0
                        local_t2p_l3215_10d0d0a9c3_4 = value_26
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
                value_27 = local_t2p_l3215_10d0d0a9c3_4
                local_t2p_l3216_bc47124302_27 = value_27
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
                        value_29 = local_t2p_l3215_10d0d0a9c3_4
                        value_30 = local_t2p_l3214_48984233a4_2.get()
                        value_31 = value_29 < value_30
                        value_32 = value_31
                        if value_31:
                            value_33 = local_t2p_l3212_dd6f0d125a_0.get()
                            _stmt_stack[-1].append(value_33)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l3215_10d0d0a9c3_4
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
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_isDigitUnit_370261____4263c2b255(state, value_39)
                            value_32 = value_40
                        value_41 = value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_41:
                        break
                    try:
                        try:
                            value_42 = local_t2p_l3215_10d0d0a9c3_4
                            value_43 = value_42 + 1.0
                            local_t2p_l3215_10d0d0a9c3_4 = value_43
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
                value_44 = local_t2p_l3215_10d0d0a9c3_4
                value_45 = local_t2p_l3216_bc47124302_27
                value_46 = value_44 > value_45
                local_t2p_l3217_77cf40e605_46 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3218_b80922c4e0_47 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l3215_10d0d0a9c3_4
                value_50 = local_t2p_l3214_48984233a4_2.get()
                value_51 = value_49 < value_50
                value_52 = value_51
                if value_51:
                    value_53 = local_t2p_l3212_dd6f0d125a_0.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l3215_10d0d0a9c3_4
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
                    value_59 = value_58 == 46.0
                    value_52 = value_59
                if value_52:
                    try:
                        value_60 = local_t2p_l3215_10d0d0a9c3_4
                        value_61 = value_60 + 1.0
                        local_t2p_l3215_10d0d0a9c3_4 = value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_62 = local_t2p_l3215_10d0d0a9c3_4
                        local_t2p_l3219_aebbd56fb5_62 = value_62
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
                                value_64 = local_t2p_l3215_10d0d0a9c3_4
                                value_65 = local_t2p_l3214_48984233a4_2.get()
                                value_66 = value_64 < value_65
                                value_67 = value_66
                                if value_66:
                                    value_68 = local_t2p_l3212_dd6f0d125a_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l3215_10d0d0a9c3_4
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
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_isDigitUnit_370261____4263c2b255(state, value_74)
                                    value_67 = value_75
                                value_76 = value_67
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_76:
                                break
                            try:
                                try:
                                    value_77 = local_t2p_l3215_10d0d0a9c3_4
                                    value_78 = value_77 + 1.0
                                    local_t2p_l3215_10d0d0a9c3_4 = value_78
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
                        value_79 = local_t2p_l3215_10d0d0a9c3_4
                        value_80 = local_t2p_l3219_aebbd56fb5_62
                        value_81 = value_79 > value_80
                        local_t2p_l3218_b80922c4e0_47 = value_81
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
                value_82 = local_t2p_l3217_77cf40e605_46
                value_83 = not (value_82)
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l3218_b80922c4e0_47
                    value_86 = not (value_85)
                    value_84 = value_86
                if value_84:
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
                value_87 = local_t2p_l3215_10d0d0a9c3_4
                value_88 = local_t2p_l3214_48984233a4_2.get()
                value_89 = value_87 < value_88
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l3212_dd6f0d125a_0.get()
                    _stmt_stack[-1].append(value_91)
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l3215_10d0d0a9c3_4
                    value_94 = value_93
                    if math.isnan(value_94):
                        value_94 = 0
                    elif math.isinf(value_94):
                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                    else:
                        value_94 = int(value_94)
                    value_95 = int(value_94) & ((1 << 64) - 1)
                    if value_95 < 0 or value_95 >= len(value_92.cells):
                        raise PortableFault(1, None)
                    value_96 = value_92.cells[value_95].get()
                    value_97 = value_96 == 101.0
                    value_98 = value_97
                    if not value_97:
                        value_99 = local_t2p_l3212_dd6f0d125a_0.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = local_t2p_l3215_10d0d0a9c3_4
                        value_102 = value_101
                        if math.isnan(value_102):
                            value_102 = 0
                        elif math.isinf(value_102):
                            value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                        else:
                            value_102 = int(value_102)
                        value_103 = int(value_102) & ((1 << 64) - 1)
                        if value_103 < 0 or value_103 >= len(value_100.cells):
                            raise PortableFault(1, None)
                        value_104 = value_100.cells[value_103].get()
                        value_105 = value_104 == 69.0
                        value_98 = value_105
                    value_90 = value_98
                if value_90:
                    try:
                        value_106 = local_t2p_l3215_10d0d0a9c3_4
                        value_107 = value_106 + 1.0
                        local_t2p_l3215_10d0d0a9c3_4 = value_107
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l3215_10d0d0a9c3_4
                        value_109 = local_t2p_l3214_48984233a4_2.get()
                        value_110 = value_108 < value_109
                        value_111 = value_110
                        if value_110:
                            value_112 = local_t2p_l3212_dd6f0d125a_0.get()
                            _stmt_stack[-1].append(value_112)
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l3215_10d0d0a9c3_4
                            value_115 = value_114
                            if math.isnan(value_115):
                                value_115 = 0
                            elif math.isinf(value_115):
                                value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                            else:
                                value_115 = int(value_115)
                            value_116 = int(value_115) & ((1 << 64) - 1)
                            if value_116 < 0 or value_116 >= len(value_113.cells):
                                raise PortableFault(1, None)
                            value_117 = value_113.cells[value_116].get()
                            value_118 = value_117 == 43.0
                            value_119 = value_118
                            if not value_118:
                                value_120 = local_t2p_l3212_dd6f0d125a_0.get()
                                _stmt_stack[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = local_t2p_l3215_10d0d0a9c3_4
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
                                value_126 = value_125 == 45.0
                                value_119 = value_126
                            value_111 = value_119
                        if value_111:
                            try:
                                value_127 = local_t2p_l3215_10d0d0a9c3_4
                                value_128 = value_127 + 1.0
                                local_t2p_l3215_10d0d0a9c3_4 = value_128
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
                        value_129 = local_t2p_l3215_10d0d0a9c3_4
                        local_t2p_l3220_2dd9b2a8c0_129 = value_129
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
                                value_131 = local_t2p_l3215_10d0d0a9c3_4
                                value_132 = local_t2p_l3214_48984233a4_2.get()
                                value_133 = value_131 < value_132
                                value_134 = value_133
                                if value_133:
                                    value_135 = local_t2p_l3212_dd6f0d125a_0.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = local_t2p_l3215_10d0d0a9c3_4
                                    value_138 = value_137
                                    if math.isnan(value_138):
                                        value_138 = 0
                                    elif math.isinf(value_138):
                                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                    else:
                                        value_138 = int(value_138)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    if value_139 < 0 or value_139 >= len(value_136.cells):
                                        raise PortableFault(1, None)
                                    value_140 = value_136.cells[value_139].get()
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_isDigitUnit_370261____4263c2b255(state, value_141)
                                    value_134 = value_142
                                value_143 = value_134
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_143:
                                break
                            try:
                                try:
                                    value_144 = local_t2p_l3215_10d0d0a9c3_4
                                    value_145 = value_144 + 1.0
                                    local_t2p_l3215_10d0d0a9c3_4 = value_145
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
                        value_146 = local_t2p_l3215_10d0d0a9c3_4
                        value_147 = local_t2p_l3220_2dd9b2a8c0_129
                        value_148 = value_146 == value_147
                        if value_148:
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
                value_149 = local_t2p_l3215_10d0d0a9c3_4
                value_150 = local_t2p_l3214_48984233a4_2.get()
                value_151 = value_149 == value_150
                return value_151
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

_linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_390242_fa4f953be7 = False
def fn_t2p_rt_core_ts_jsIsFiniteFunction_390242_fa4f953be7(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsFiniteFunction_390242_fa4f953be7"
    global _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_390242_fa4f953be7, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_390242_fa4f953be7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsIsFiniteFunction_390242_fa4f953be7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_isFiniteCache_15314____560dfe7454.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("isFinite")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_isFiniteCache_15314____560dfe7454.value = value_9
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_isFiniteCache_15314____560dfe7454.get()
                _roots.operands[0].append(value_10)
                return value_10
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

def fn_t2p_rt_core_ts_emptyRealmHostRun_401808__4721b1b99a(state, local_t2p_l3522_5f6410ea34_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmHostRun_401808__4721b1b99a"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3522_5f6410ea34_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c = False
def fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c(state, local_t2p_l3528_9cb06596b3_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c"
    global _linked_fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsRunHostSession_403073___cb8094cc6c = True
    with state._heap.frame(state, (local_t2p_l3528_9cb06596b3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l3528_9cb06596b3_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_5 = value_3.invoke(value_4)
                        return value_5
                    except (_Return, _Thrown) as _stmt_error:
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
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.invoke(False)
                        return value_9
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.get()
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.invoke(False)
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

_linked_fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8 = False
def fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405432____41fc15a7b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("at")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6 = False
def fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405989____185ca7bad6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_103579____3349e0a73e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Error.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_t2p_static_fn_69476____b6d1355a2f(state, local_t2p_l3545_d4b5320335_0, local_t2p_l3546_2874e08891_1, local_t2p_l3547_e330ba1c89_2, local_t2p_l3548_d73aa34c1f_3):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_69476____b6d1355a2f"
    with state._heap.frame(state, (local_t2p_l3545_d4b5320335_0, local_t2p_l3546_2874e08891_1, local_t2p_l3547_e330ba1c89_2, local_t2p_l3548_d73aa34c1f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3545_d4b5320335_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3546_2874e08891_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3547_e330ba1c89_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3548_d73aa34c1f_3.get()
                _stmt_stack[-1].append(value_8)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_9 = value_5.invoke(value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18 = False
def fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18(state):
    "Generated function: fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18"
    global _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_enumerationNumberPrototyp_767d3a0b18 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = 0.0
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
                _stmt_stack[-1].append(value_6)
                state._heap.poll()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(21, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_9)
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

_linked_fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d = False
def fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_269693_done___ini_fa2a267f7d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_269693____5ad222fe0d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d = False
def fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_270137_done___ini_0b8f6b6f1d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31 = False
def fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_271863_done___ini_2c911d4c31 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_271863____203ffb7e38(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6 = False
def fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_273202_done___ini_290488f2f6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596 = False
def fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273870_done___ini_3607da3596 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c = False
def fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274472_done___ini_7e2937d55c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274472____1d1991ab41(state)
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

def fn_t2p_rt_core_ts_realmJobCursor_401396___i_b52b5d7803(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_realmJobCursor_401396___i_b52b5d7803"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a = False
def fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_405267_done___ini_5654ec263a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_405267____adaa31a671(state)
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
