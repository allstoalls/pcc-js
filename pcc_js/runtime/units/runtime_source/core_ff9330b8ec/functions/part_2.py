# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _key_comparison
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628 = False
def fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628"
    global _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628 = True
    with state._heap.frame(state, (local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l834_20f6b72b5c_2.get()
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
                value_10 = local_t2p_l832_11000a4a39_0.get()
                if value_10.tag != 7:
                    raise PortableFault(1, None)
                value_11 = value_10._read(0)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                value_14 = _storage._copy_bd2038ed2e069f(value_13, False)
                local_t2p_l835_11a38ffe53_14 = value_14
                _roots.scopes[-1].append(local_t2p_l835_11a38ffe53_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l835_11a38ffe53_14
                value_17 = _storage._read_tag_bd2038ed2e069f(value_16, _roots.operands[-1])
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
                        local_t2p_l836_70b0063153_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l836_70b0063153_19)
                    value_22 = value_21
                local_t2p_l837_b176fe1916_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_24)
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = value_24._read(0)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("length")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l834_20f6b72b5c_2.get()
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
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_26, value_27, value_31, value_32, value_33, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_36)
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("name")
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l833_1647a4a6e9_1.get()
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
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_38, value_39, value_43, value_44, value_45, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_48)
                if value_48.tag != 7:
                    raise PortableFault(1, None)
                value_49 = value_48._read(0)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("length")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_50, value_51)
                local_t2p_l838_d87e7a1018_52 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_54)
                if value_54.tag != 7:
                    raise PortableFault(1, None)
                value_55 = value_54._read(0)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("name")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_56, value_57)
                local_t2p_l839_a396722b54_58 = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l837_b176fe1916_22.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l832_11000a4a39_0.get()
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
                value_67 = local_t2p_l838_d87e7a1018_52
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
                value_73 = local_t2p_l837_b176fe1916_22.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l832_11000a4a39_0.get()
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
                value_80 = local_t2p_l839_a396722b54_58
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
                    local_t2p_l840_306f836722_85 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_87 = local_t2p_l840_306f836722_85
                            value_88 = local_t2p_l832_11000a4a39_0.get()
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
                                    value_98 = local_t2p_l832_11000a4a39_0.get()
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
                                    value_103 = local_t2p_l840_306f836722_85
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
                                    local_t2p_l841_64d3f155f0_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_108 = local_t2p_l841_64d3f155f0_106.get()
                                    _stmt_stack[-1].append(value_108)
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _storage._copy_722c8d56560652(value_110, False)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell("length")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_112, value_113)
                                    value_115 = not (value_114)
                                    value_116 = value_115
                                    if value_115:
                                        value_117 = local_t2p_l841_64d3f155f0_106.get()
                                        _stmt_stack[-1].append(value_117)
                                        if value_117 is None:
                                            raise PortableFault(1, None)
                                        value_118 = value_117.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _storage._copy_722c8d56560652(value_119, False)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell("name")
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_121, value_122)
                                        value_124 = not (value_123)
                                        value_116 = value_124
                                    if value_116:
                                        def value_125():
                                            nonlocal local_t2p_l838_d87e7a1018_52, local_t2p_l839_a396722b54_58, local_t2p_l840_306f836722_85
                                            with _roots.heap.statement_context:
                                                value_126 = local_t2p_l837_b176fe1916_22.get()
                                                _stmt_stack[-1].append(value_126)
                                                if value_126 is None:
                                                    raise PortableFault(1, None)
                                                value_127 = value_126.get()
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = local_t2p_l841_64d3f155f0_106.get()
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = value_127.capacity
                                                try:
                                                    value_127.cells.append(_Cell(value_128))
                                                    value_130 = len(value_127.cells)
                                                    value_127.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                                                    if value_127.capacity != value_129:
                                                        value_127.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_125()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_131 = local_t2p_l840_306f836722_85
                                value_132 = value_131 + 1.0
                                local_t2p_l840_306f836722_85 = value_132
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
                value_133 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_133)
                if value_133.tag != 7:
                    raise PortableFault(1, None)
                value_134 = value_133._read(0)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l837_b176fe1916_22.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_135, value_137)
            except (_Return, _Thrown) as _stmt_error:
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
                value_139 = None
                try:
                    value_141 = local_t2p_l832_11000a4a39_0.get()
                    if value_141.tag != 7:
                        raise PortableFault(1, None)
                    value_142 = value_141._read(0)
                    if value_142 is None:
                        raise PortableFault(1, None)
                    value_143 = value_142.get()
                    value_140 = value_143
                except PortableFault as value_144:
                    value_139 = value_144
                    value_140 = None
                value_145 = local_t2p_l833_1647a4a6e9_1.get()
                value_146 = value_145
                value_147 = local_t2p_l835_11a38ffe53_14
                if value_147.tag != 4:
                    raise PortableFault(1, None)
                value_148 = value_147._read(1)
                value_149 = value_148
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(9, (value_146, value_149,))
                if value_139 is not None:
                    raise value_139
                value_140._cell(6).value = _storage._store_bd2038ed2e069f(value_140._cell(6).value, value_150)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b(state, local_t2p_l891_d1382abcb2_0, local_t2p_l892_9fa616feda_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b"
    with state._heap.frame(state, (local_t2p_l891_d1382abcb2_0, local_t2p_l892_9fa616feda_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l891_d1382abcb2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l892_9fa616feda_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 7
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l892_9fa616feda_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                        value_13 = value_12 == 1
                        value_10 = value_13
                    value_6 = value_10
                if value_6:
                    try:
                        value_14 = None
                        try:
                            value_16 = local_t2p_l891_d1382abcb2_0.get()
                            if value_16.tag != 7:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_15 = value_18
                        except PortableFault as value_19:
                            value_14 = value_19
                            value_15 = None
                        value_20 = local_t2p_l892_9fa616feda_1.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        if value_14 is not None:
                            raise value_14
                        value_15._cell(0).value = _storage._store_722c8d56560652(value_15._cell(0).value, value_21)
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

_linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676 = False
def fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessor_34615____f828626676"
    global _linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineAccessor_34615____f828626676 = True
    with state._heap.frame(state, (local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1018_14cb2ba68c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1019_ac9ed1027f_1.get()
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                state._heap.poll()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1020_1030a3f7bd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1021_4bcb4f8976_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1022_a0269abee9_4.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_defineAccessorKey_34804___b4972a9414(state, value_7, value_11, value_14, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0 = False
def fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, local_t2p_l1042_a61ab5391d_0, local_t2p_l1043_5ebca06a31_1, local_t2p_l1044_8a09be45bd_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0"
    global _linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0 = True
    with state._heap.frame(state, (local_t2p_l1042_a61ab5391d_0, local_t2p_l1043_5ebca06a31_1, local_t2p_l1044_8a09be45bd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1042_a61ab5391d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1043_5ebca06a31_1.get()
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1044_8a09be45bd_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_6, value_10, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d = False
def fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d(state, local_t2p_l1172_1d2f792765_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d"
    global _linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d = True
    with state._heap.frame(state, (local_t2p_l1172_1d2f792765_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1172_1d2f792765_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4)
                local_t2p_l1173_1088a66643_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1173_1088a66643_5
                value_8 = local_t2p_l1173_1088a66643_5
                value_9 = value_7 != value_8
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l1173_1088a66643_5
                    if 0.0 == 0.0:
                        value_12 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_12 = 1.0 / 0.0
                    value_13 = value_11 == value_12
                    value_10 = value_13
                value_14 = value_10
                if not value_10:
                    value_15 = local_t2p_l1173_1088a66643_5
                    value_16 = -(1.0)
                    if 0.0 == 0.0:
                        value_17 = float('nan') if value_16 == 0.0 or math.isnan(value_16) else math.copysign(float('inf'), value_16 * math.copysign(1.0, 0.0))
                    else:
                        value_17 = value_16 / 0.0
                    value_18 = value_15 == value_17
                    value_14 = value_18
                if value_14:
                    try:
                        return 0.0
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
                value_19 = local_t2p_l1173_1088a66643_5
                value_20 = local_t2p_l1173_1088a66643_5
                if 1.0 == 0.0:
                    value_21 = float('nan')
                else:
                    try:
                        value_21 = math.fmod(value_20, 1.0)
                    except ValueError:
                        value_21 = float('nan')
                value_22 = value_19 - value_21
                if 256.0 == 0.0:
                    value_23 = float('nan')
                else:
                    try:
                        value_23 = math.fmod(value_22, 256.0)
                    except ValueError:
                        value_23 = float('nan')
                local_t2p_l1174_300cd6e339_23 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1174_300cd6e339_23
                value_26 = value_25 < 0.0
                if value_26:
                    value_28 = local_t2p_l1174_300cd6e339_23
                    value_29 = value_28 + 256.0
                    value_27 = value_29
                else:
                    value_30 = local_t2p_l1174_300cd6e339_23
                    value_31 = value_30 == 0.0
                    if value_31:
                        value_32 = 0.0
                    else:
                        value_33 = local_t2p_l1174_300cd6e339_23
                        value_32 = value_33
                    value_27 = value_32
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9 = False
def fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9(state, local_t2p_l1256_db7b8302ba_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_65204__aa88b632b9 = True
    with state._heap.frame(state, (local_t2p_l1256_db7b8302ba_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1256_db7b8302ba_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1256_db7b8302ba_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_7)
                value_9 = value_8 + 1.0
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsArraySetLength_59556____a2bf1b8afb(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb = False
def fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb"
    global _linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb = True
    with state._heap.frame(state, (local_t2p_l1280_d765974cf1_0, local_t2p_l1281_1d37910f04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1280_d765974cf1_0.get()
                value_8 = value_7
                value_9 = local_t2p_l1281_1d37910f04_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(4, (value_8, value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = value_13
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_14,))
                _stmt_stack[-1].append(value_15)
                local_t2p_l1282_a3c76ab328_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1282_a3c76ab328_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1282_a3c76ab328_15
                if value_17.tag != 7:
                    raise PortableFault(1, None)
                value_18 = value_17._read(0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("name")
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1280_d765974cf1_0.get()
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_19, value_20, value_24, value_25, value_26, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l1282_a3c76ab328_15
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, local_t2p_l1381_01a430b33d_0):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4 = True
    with state._heap.frame(state, (local_t2p_l1381_01a430b33d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1381_01a430b33d_0.get()
                if value_2:
                    value_4 = state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d.get()
                    _stmt_stack[-1].append(value_4)
                    value_5 = _storage._copy_722c8d56560652(value_4, False)
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                else:
                    value_6 = state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._copy_722c8d56560652(value_6, False)
                    _stmt_stack[-1].append(value_7)
                    value_3 = value_7
                local_t2p_l1382_39d7107cdb_7 = value_3
                _roots.scopes[-1].append(local_t2p_l1382_39d7107cdb_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1382_39d7107cdb_7
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 != 0
                if value_11:
                    try:
                        value_12 = local_t2p_l1382_39d7107cdb_7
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
                value_14 = local_t2p_l1381_01a430b33d_0.get()
                if value_14:
                    value_15 = "AsyncGeneratorFunction"
                else:
                    value_15 = "GeneratorFunction"
                local_t2p_l1383_af411e62a2_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = value_23
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_24,))
                _stmt_stack[-1].append(value_25)
                local_t2p_l1384_fdd4fd397e_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1384_fdd4fd397e_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1383_af411e62a2_15
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_28, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = value_33
                _stmt_stack[-1].append(value_34)
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_34,))
                _stmt_stack[-1].append(value_35)
                local_t2p_l1385_7ba36f6e3a_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1385_7ba36f6e3a_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l1384_fdd4fd397e_25
                value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                value_39 = value_38 != 7
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l1385_7ba36f6e3a_35
                    value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                    value_43 = value_42 != 7
                    value_40 = value_43
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_44)
                        state._heap.poll()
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
                value_45 = local_t2p_l1385_7ba36f6e3a_35
                if value_45.tag != 7:
                    raise PortableFault(1, None)
                value_46 = value_45._read(0)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l1383_af411e62a2_15
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(1.0)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_47, value_49, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1385_7ba36f6e3a_35
                if value_52.tag != 7:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("prototype")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1384_fdd4fd397e_25
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_54, value_55, value_58, value_59, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1384_fdd4fd397e_25
                if value_63.tag != 7:
                    raise PortableFault(1, None)
                value_64 = value_63._read(0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("constructor")
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l1385_7ba36f6e3a_35
                value_68 = _storage._copy_722c8d56560652(value_67, False)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_65, value_66, value_69, value_70, value_71, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l1384_fdd4fd397e_25
                if value_74.tag != 7:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l1383_af411e62a2_15
                value_78 = value_77 + ".prototype"
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_76, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l1385_7ba36f6e3a_35
                if value_81.tag != 7:
                    raise PortableFault(1, None)
                value_82 = value_81._read(0)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l1383_af411e62a2_15
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_83, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l1381_01a430b33d_0.get()
                if value_87:
                    try:
                        value_88 = local_t2p_l1384_fdd4fd397e_25
                        value_89 = _storage._copy_722c8d56560652(value_88, False)
                        state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_asyncGeneratorFunctionPro_2a6c2fef2d.value, value_89)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    try:
                        value_90 = local_t2p_l1384_fdd4fd397e_25
                        value_91 = _storage._copy_722c8d56560652(value_90, False)
                        state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_generatorFunctionPrototyp_5c24217f41.value, value_91)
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
                value_92 = local_t2p_l1384_fdd4fd397e_25
                value_93 = _storage._copy_722c8d56560652(value_92, False)
                _roots.operands[0].append(value_93)
                return value_93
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

_linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6 = False
def fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6(state, local_t2p_l1414_bb53569d08_0, local_t2p_l1415_7f79b0c548_1, local_t2p_l1416_b1b9360b0e_2, local_t2p_l1417_99a0287a9e_3):
    "Generated function: fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6"
    global _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_5c1e7ab5f6 = True
    with state._heap.frame(state, (local_t2p_l1414_bb53569d08_0, local_t2p_l1415_7f79b0c548_1, local_t2p_l1416_b1b9360b0e_2, local_t2p_l1417_99a0287a9e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1414_bb53569d08_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1415_7f79b0c548_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1416_b1b9360b0e_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_6, value_8, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1418_902e7ed3e9_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1418_902e7ed3e9_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1418_902e7ed3e9_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1418_902e7ed3e9_14
                        if value_20.tag != 7:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1417_99a0287a9e_3.get()
                        _stmt_stack[-1].append(value_22)
                        if not isinstance(value_19, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_19.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
                        value_19.set_entry(value_21, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l1418_902e7ed3e9_14
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e = False
def fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e(state, local_t2p_l1452_e5cf3b933a_0):
    "Generated function: fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e"
    global _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_adaptClassConstruct_88283_dcc97fd15e = True
    with state._heap.frame(state, (local_t2p_l1452_e5cf3b933a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1452_e5cf3b933a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4(capture0):
                    def invoke(argument1, argument2, argument3):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_5 = capture0.get()
                        value_6 = value_5.clone() if value_5 is not None else None
                        value_7 = _Cell(value_6)
                        return value_4(value_7)
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_88351____013b16d2bf), (state, capture0,))
                value_8 = _roots.keep(value_4(value_3))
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

_linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4 = False
def fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, local_t2p_l1468_99361554e0_0, local_t2p_l1469_c888454b4f_1, local_t2p_l1470_f9526dd42e_2, local_t2p_l1471_c1b24d0379_3, local_t2p_l1472_3e9a4efca9_4):
    "Generated function: fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4"
    global _linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4 = True
    with state._heap.frame(state, (local_t2p_l1468_99361554e0_0, local_t2p_l1469_c888454b4f_1, local_t2p_l1470_f9526dd42e_2, local_t2p_l1471_c1b24d0379_3, local_t2p_l1472_3e9a4efca9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1468_99361554e0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1468_99361554e0_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1469_c888454b4f_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1470_f9526dd42e_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_15, value_17)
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
                value_19 = local_t2p_l1472_3e9a4efca9_4.get()
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: this noncallable source expression needs its original callsite diagnostic")
                        _stmt_stack[-1].append(value_21)
                        value_22 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l1471_c1b24d0379_3.get()
                value_24 = value_23 + " is not a function"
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

_linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45 = False
def fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45(state, local_t2p_l1480_981f205935_0, local_t2p_l1481_4fb054f1df_1, local_t2p_l1482_aa6db7a8dd_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45"
    global _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsGetSuperProperty_91866__f8ce33ac45 = True
    with state._heap.frame(state, (local_t2p_l1480_981f205935_0, local_t2p_l1481_4fb054f1df_1, local_t2p_l1482_aa6db7a8dd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1480_981f205935_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing class home object for super")
                        _stmt_stack[-1].append(value_7)
                        value_8 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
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
                value_9 = local_t2p_l1480_981f205935_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1483_6c868bb847_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1483_6c868bb847_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1483_6c868bb847_12
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 1
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1483_6c868bb847_12
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1481_4fb054f1df_1.get()
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l1483_6c868bb847_12
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1481_4fb054f1df_1.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1482_aa6db7a8dd_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8(state, value_25, value_27, value_30)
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

_linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665 = False
def fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, local_t2p_l1496_8947c97303_0, local_t2p_l1497_9cb091352b_1, local_t2p_l1498_b2674d39a4_2):
    "Generated function: fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665"
    global _linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665 = True
    with state._heap.frame(state, (local_t2p_l1496_8947c97303_0, local_t2p_l1497_9cb091352b_1, local_t2p_l1498_b2674d39a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1496_8947c97303_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_requireConstructBody_9305_ce9b454a20(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1496_8947c97303_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1496_8947c97303_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_15)
                        value_17 = value_16 + " is not a constructor"
                        value_18 = "" + value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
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
                value_21 = local_t2p_l1498_b2674d39a4_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1498_b2674d39a4_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_28)
                        value_30 = value_29 + " is not a constructor"
                        value_31 = "" + value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_32)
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
            with _roots.heap.statement_context:
                value_34 = local_t2p_l1496_8947c97303_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                value_36 = value_35 == 7
                if value_36:
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l1496_8947c97303_0.get()
                            if value_37.tag != 7:
                                raise PortableFault(1, None)
                            value_38 = value_37._read(0)
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                            value_41 = _storage._copy_bd2038ed2e069f(value_40, False)
                            local_t2p_l1499_42784488eb_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l1499_42784488eb_41.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _storage._read_tag_bd2038ed2e069f(value_43, _roots.operands[-1])
                            value_45 = value_44 == 1
                            if value_45:
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l1496_8947c97303_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1497_9cb091352b_1.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l1498_b2674d39a4_2.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613(state, value_48, value_50, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    _roots.operands[0].append(value_54)
                                    return value_54
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_55 = local_t2p_l1499_42784488eb_41.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _storage._read_tag_bd2038ed2e069f(value_55, _roots.operands[-1])
                            value_57 = value_56 == 6
                            if value_57:
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l1499_42784488eb_41.get()
                                    _stmt_stack[-1].append(value_58)
                                    if value_58.tag != 6:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l1499_42784488eb_41.get()
                                    _stmt_stack[-1].append(value_62)
                                    if value_62.tag != 6:
                                        raise PortableFault(1, None)
                                    value_63 = value_62._read(2)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l1497_9cb091352b_1.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9(state, value_64, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l1496_8947c97303_0.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l1498_b2674d39a4_2.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _storage._copy_722c8d56560652(value_72, False)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_71, value_74)
                                    if value_75:
                                        value_77 = local_t2p_l1499_42784488eb_41.get()
                                        _stmt_stack[-1].append(value_77)
                                        if value_77.tag != 6:
                                            raise PortableFault(1, None)
                                        value_78 = value_77._read(0)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                                        _stmt_stack[-1].append(value_79)
                                        value_76 = value_79
                                    else:
                                        value_80 = local_t2p_l1498_b2674d39a4_2.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _storage._copy_722c8d56560652(value_80, False)
                                        _stmt_stack[-1].append(value_81)
                                        value_76 = value_81
                                    value_82 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_61, value_68, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    _roots.operands[0].append(value_83)
                                    return value_83
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_84 = local_t2p_l1499_42784488eb_41.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _storage._read_tag_bd2038ed2e069f(value_84, _roots.operands[-1])
                            value_86 = value_85 == 8
                            if value_86:
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l1499_42784488eb_41.get()
                                    _stmt_stack[-1].append(value_87)
                                    if value_87.tag != 8:
                                        raise PortableFault(1, None)
                                    value_88 = value_87._read(0)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l1498_b2674d39a4_2.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _storage._copy_722c8d56560652(value_90, False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l1497_9cb091352b_1.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19(state, value_89, value_92, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    _roots.operands[0].append(value_95)
                                    return value_95
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_96 = local_t2p_l1499_42784488eb_41.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _storage._read_tag_bd2038ed2e069f(value_96, _roots.operands[-1])
                            value_98 = value_97 == 5
                            if value_98:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = local_t2p_l1498_b2674d39a4_2.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _storage._copy_722c8d56560652(value_99, False)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = value_102
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_103,))
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_101, value_105)
                                        _stmt_stack[-1].append(value_106)
                                        local_t2p_l1500_256fbf4309_106 = value_106
                                        _roots.scopes[-1].append(local_t2p_l1500_256fbf4309_106)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_108():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_109 = local_t2p_l1496_8947c97303_0.get()
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _storage._copy_722c8d56560652(value_109, False)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = local_t2p_l1499_42784488eb_41.get()
                                                    _stmt_stack[-1].append(value_111)
                                                    if value_111.tag != 5:
                                                        raise PortableFault(1, None)
                                                    value_112 = value_111._read(0)
                                                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_113)
                                                    state._heap.poll()
                                                    value_114 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(value_110, value_112, True, value_113))
                                                    local_t2p_l1501_29f929da22_114 = _roots.bind(_Cell(value_114))
                                                value_116 = _roots.keep(local_t2p_l1501_29f929da22_114)
                                                value_117 = value_116
                                            return value_117
                                        value_118 = _roots.keep(value_108())
                                        local_t2p_l1502_4282b984c5_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l1502_4282b984c5_118)
                                    _stmt_stack.append([])
                                    try:
                                        value_120 = local_t2p_l1502_4282b984c5_118
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l1499_42784488eb_41.get()
                                        _stmt_stack[-1].append(value_122)
                                        if value_122.tag != 5:
                                            raise PortableFault(1, None)
                                        value_123 = value_122._read(1)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l1498_b2674d39a4_2.get()
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = local_t2p_l1500_256fbf4309_106
                                        value_129 = _storage._copy_722c8d56560652(value_128, False)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = local_t2p_l1497_9cb091352b_1.get()
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = unit_232313f05355.fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a(state, value_121, value_124, value_127, value_130, value_132)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_134 = local_t2p_l1502_4282b984c5_118
                                        if value_134 is None:
                                            raise PortableFault(1, None)
                                        value_135 = value_134.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = (value_135._fields[3].get() if value_135._addressed & (1 << 3) else value_135._fields[3])
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _storage._read_tag_722c8d56560652(value_136, _roots.operands[-1])
                                        value_138 = value_137 == 7
                                        if value_138:
                                            value_140 = local_t2p_l1502_4282b984c5_118
                                            if value_140 is None:
                                                raise PortableFault(1, None)
                                            value_141 = value_140.get()
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = (value_141._fields[3].get() if value_141._addressed & (1 << 3) else value_141._fields[3])
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                                            _stmt_stack[-1].append(value_143)
                                            value_139 = value_143
                                        else:
                                            value_144 = local_t2p_l1500_256fbf4309_106
                                            value_145 = _storage._copy_722c8d56560652(value_144, False)
                                            _stmt_stack[-1].append(value_145)
                                            value_139 = value_145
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
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_146 = local_t2p_l1499_42784488eb_41.get()
                            _stmt_stack[-1].append(value_146)
                            value_147 = _storage._read_tag_bd2038ed2e069f(value_146, _roots.operands[-1])
                            value_148 = value_147 == 10
                            if value_148:
                                with _roots.heap.statement_context:
                                    value_149 = state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1.get()
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l1496_8947c97303_0.get()
                                    _stmt_stack[-1].append(value_150)
                                    if value_150.tag != 7:
                                        raise PortableFault(1, None)
                                    value_151 = value_150._read(0)
                                    _stmt_stack[-1].append(value_151)
                                    if not isinstance(value_149, _WeakMap):
                                        raise PortableFault(1, "t2p: invalid weak-table handle")
                                    value_149.check(state._heap, value_151, 1, "t2p: invalid weak-table handle")
                                    value_152 = id(value_151) in value_149.entries
                                    if value_152:
                                        def value_153():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_154 = state.global_t2p_rt_core_ts_nativeAllocators_83630____7cabd943c1.get()
                                                    _stmt_stack[-1].append(value_154)
                                                    value_155 = local_t2p_l1496_8947c97303_0.get()
                                                    _stmt_stack[-1].append(value_155)
                                                    if value_155.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_156 = value_155._read(0)
                                                    _stmt_stack[-1].append(value_156)
                                                    def value_157():
                                                        def invoke(argument0, argument1):
                                                            return unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422(state, _Cell(argument0), _Cell(argument1))
                                                        def clone():
                                                            return value_157()
                                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422), (state, ))
                                                    value_158 = _roots.keep(value_157())
                                                    if not isinstance(value_154, _WeakMap):
                                                        raise PortableFault(1, "t2p: invalid weak-table handle")
                                                    value_154.check(state._heap, value_156, 1, "t2p: invalid weak-table handle")
                                                    value_159 = _roots.keep(value_154.entries.get(id(value_156)))
                                                    if value_159 is None:
                                                        value_160 = value_158
                                                    else:
                                                        value_160 = value_159[1]
                                                    value_161 = _roots.keep(value_160)
                                                    local_t2p_l1503_c15165fe78_161 = value_161
                                                    _roots.scopes[-1].append(local_t2p_l1503_c15165fe78_161)
                                                with _roots.heap.statement_context:
                                                    value_163 = local_t2p_l1503_c15165fe78_161
                                                    value_164 = local_t2p_l1498_b2674d39a4_2.get()
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _storage._copy_722c8d56560652(value_164, False)
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = local_t2p_l1497_9cb091352b_1.get()
                                                    _stmt_stack[-1].append(value_166)
                                                    if value_163 is None:
                                                        raise PortableFault(1, None)
                                                    value_167 = value_163.invoke(value_165, value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    raise _Return(value_167)
                                        value_153()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_168 = local_t2p_l1496_8947c97303_0.get()
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _storage._copy_722c8d56560652(value_168, False)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _storage._copy_722c8d56560652(value_171, False)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_170, value_173)
                                    value_175 = value_174
                                    if value_174:
                                        value_176 = local_t2p_l1498_b2674d39a4_2.get()
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _storage._copy_722c8d56560652(value_176, False)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = local_t2p_l1496_8947c97303_0.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _storage._copy_722c8d56560652(value_179, False)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = _Cell(value_180)
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_178, value_181)
                                        value_175 = value_182
                                    if value_175:
                                        def value_183():
                                            _stmt_stack.append([])
                                            try:
                                                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_184)
                                                state._heap.poll()
                                                value_185 = _Cell(value_184)
                                                _stmt_stack[-1].append(value_185)
                                                value_186 = local_t2p_l1497_9cb091352b_1.get()
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = _Cell(value_186)
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_185, value_187)
                                                _stmt_stack[-1].append(value_188)
                                                _roots.operands[0].append(value_188)
                                                return (value_188,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_183()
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
                                    value_189 = local_t2p_l1498_b2674d39a4_2.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _storage._copy_722c8d56560652(value_189, False)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = local_t2p_l1497_9cb091352b_1.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = local_t2p_l1499_42784488eb_41.get()
                                    _stmt_stack[-1].append(value_194)
                                    if value_194.tag != 10:
                                        raise PortableFault(1, None)
                                    value_195 = value_194._read(2)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = local_t2p_l1496_8947c97303_0.get()
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _storage._copy_722c8d56560652(value_197, False)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_nativeConstructPrototype__1325fb1d21(state, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_constructWith_96715____ffd6ef6c78(state, value_191, value_193, value_196, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    _roots.operands[0].append(value_202)
                                    return value_202
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_203 = local_t2p_l1499_42784488eb_41.get()
                            _stmt_stack[-1].append(value_203)
                            value_204 = _storage._read_tag_bd2038ed2e069f(value_203, _roots.operands[-1])
                            value_205 = value_204 == 11
                            if value_205:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_206 = local_t2p_l1496_8947c97303_0.get()
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _storage._copy_722c8d56560652(value_206, False)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = _Cell(value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedParent_8718_1dfcd5c0c1(state, value_208)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_210 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8620_8b8f53a77c.get()
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = local_t2p_l1496_8947c97303_0.get()
                                        _stmt_stack[-1].append(value_211)
                                        if value_211.tag != 7:
                                            raise PortableFault(1, None)
                                        value_212 = value_211._read(0)
                                        _stmt_stack[-1].append(value_212)
                                        if not isinstance(value_210, _WeakMap):
                                            raise PortableFault(1, "t2p: invalid weak-table handle")
                                        value_210.check(state._heap, value_212, 1, "t2p: invalid weak-table handle")
                                        value_213 = id(value_212) in value_210.entries
                                        if value_213:
                                            def value_214():
                                                _stmt_stack.append([])
                                                try:
                                                    value_215 = local_t2p_l1498_b2674d39a4_2.get()
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _storage._copy_722c8d56560652(value_215, False)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireDerivedPrototype_8_4242a1dd95(state, value_217)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_214()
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
                                        value_219 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                                        value_220 = value_219
                                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_220,))
                                        local_t2p_l1504_5bcf5dec1c_221 = _roots.bind(_Cell(value_221))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_223 = local_t2p_l1496_8947c97303_0.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _storage._copy_722c8d56560652(value_223, False)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _storage._copy_722c8d56560652(value_225, False)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _storage._equal_722c8d56560652(value_224, value_226)
                                        value_228 = value_227
                                        if not value_227:
                                            value_229 = local_t2p_l1496_8947c97303_0.get()
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = _storage._copy_722c8d56560652(value_229, False)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.get()
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _storage._copy_722c8d56560652(value_231, False)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = _storage._equal_722c8d56560652(value_230, value_232)
                                            value_228 = value_233
                                        value_234 = value_228
                                        if not value_228:
                                            value_235 = local_t2p_l1496_8947c97303_0.get()
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _storage._copy_722c8d56560652(value_235, False)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.get()
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = _storage._copy_722c8d56560652(value_237, False)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _storage._equal_722c8d56560652(value_236, value_238)
                                            value_234 = value_239
                                        value_240 = value_234
                                        if not value_234:
                                            value_241 = local_t2p_l1496_8947c97303_0.get()
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _storage._copy_722c8d56560652(value_241, False)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.get()
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = _storage._copy_722c8d56560652(value_243, False)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _storage._equal_722c8d56560652(value_242, value_244)
                                            value_240 = value_245
                                        value_246 = value_240
                                        if not value_240:
                                            value_247 = local_t2p_l1496_8947c97303_0.get()
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = _storage._copy_722c8d56560652(value_247, False)
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.get()
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = _storage._copy_722c8d56560652(value_249, False)
                                            _stmt_stack[-1].append(value_250)
                                            value_251 = _storage._equal_722c8d56560652(value_248, value_250)
                                            value_246 = value_251
                                        value_252 = value_246
                                        if not value_246:
                                            value_253 = local_t2p_l1496_8947c97303_0.get()
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = _storage._copy_722c8d56560652(value_253, False)
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.get()
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = _storage._copy_722c8d56560652(value_255, False)
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = _storage._equal_722c8d56560652(value_254, value_256)
                                            value_252 = value_257
                                        value_258 = value_252
                                        if not value_252:
                                            value_259 = local_t2p_l1496_8947c97303_0.get()
                                            _stmt_stack[-1].append(value_259)
                                            value_260 = _storage._copy_722c8d56560652(value_259, False)
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4.get()
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = _storage._copy_722c8d56560652(value_261, False)
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = _storage._equal_722c8d56560652(value_260, value_262)
                                            value_258 = value_263
                                        if value_258:
                                            def value_264():
                                                _stmt_stack.append([])
                                                try:
                                                    value_265 = local_t2p_l1496_8947c97303_0.get()
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = _storage._copy_722c8d56560652(value_265, False)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = _Cell(value_266)
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = _Cell("prototype")
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_267, value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    local_t2p_l1504_5bcf5dec1c_221.value = _storage._store_722c8d56560652(local_t2p_l1504_5bcf5dec1c_221.value, value_269)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_264()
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
                                        value_270 = local_t2p_l1498_b2674d39a4_2.get()
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _storage._copy_722c8d56560652(value_270, False)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = _Cell(value_271)
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = local_t2p_l1504_5bcf5dec1c_221.get()
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _storage._copy_722c8d56560652(value_273, False)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _Cell(value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_constructReceiver_96477___213c9bc33b(state, value_272, value_275)
                                        _stmt_stack[-1].append(value_276)
                                        local_t2p_l1505_d5ef840ef8_276 = value_276
                                        _roots.scopes[-1].append(local_t2p_l1505_d5ef840ef8_276)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_278 = local_t2p_l1499_42784488eb_41.get()
                                        _stmt_stack[-1].append(value_278)
                                        if value_278.tag != 11:
                                            raise PortableFault(1, None)
                                        value_279 = value_278._read(1)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = local_t2p_l1505_d5ef840ef8_276
                                        value_281 = _storage._copy_722c8d56560652(value_280, False)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = local_t2p_l1497_9cb091352b_1.get()
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = local_t2p_l1498_b2674d39a4_2.get()
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = _storage._copy_722c8d56560652(value_283, False)
                                        _stmt_stack[-1].append(value_284)
                                        if value_279 is None:
                                            raise PortableFault(1, None)
                                        value_285 = value_279.invoke(value_281, value_282, value_284)
                                        _stmt_stack[-1].append(value_285)
                                        local_t2p_l1506_64be332e84_285 = value_285
                                        _roots.scopes[-1].append(local_t2p_l1506_64be332e84_285)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_287 = local_t2p_l1506_64be332e84_285
                                        value_288 = _storage._read_tag_722c8d56560652(value_287, _roots.operands[-1])
                                        value_289 = value_288 == 7
                                        if value_289:
                                            value_291 = local_t2p_l1506_64be332e84_285
                                            value_292 = _storage._copy_722c8d56560652(value_291, False)
                                            _stmt_stack[-1].append(value_292)
                                            value_290 = value_292
                                        else:
                                            value_293 = local_t2p_l1505_d5ef840ef8_276
                                            value_294 = _storage._copy_722c8d56560652(value_293, False)
                                            _stmt_stack[-1].append(value_294)
                                            value_290 = value_294
                                        _roots.operands[0].append(value_290)
                                        return value_290
                                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_295 = _Cell("t2p: missing constructor implementation")
                _stmt_stack[-1].append(value_295)
                value_296 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_295)
                _stmt_stack[-1].append(value_296)
                _roots.operands[0].append(value_296)
                return value_296
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a = False
def fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a(state, local_t2p_l1569_796877d639_0, local_t2p_l1570_7c3e50e5c3_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a"
    global _linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a = True
    with state._heap.frame(state, (local_t2p_l1569_796877d639_0, local_t2p_l1570_7c3e50e5c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1569_796877d639_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l1569_796877d639_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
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
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l1569_796877d639_0.get()
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_9 = value_12
                except PortableFault as value_13:
                    value_8 = value_13
                    value_9 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(12, ())
                if value_8 is not None:
                    raise value_8
                value_9._cell(6).value = _storage._store_bd2038ed2e069f(value_9._cell(6).value, value_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1570_7c3e50e5c3_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1571_b53a56d587_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1571_b53a56d587_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1571_b53a56d587_18
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 != 0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1569_796877d639_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23.tag != 7:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(0)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("message")
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1571_b53a56d587_18
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_25, value_26, value_33, value_34, value_35, value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l1570_7c3e50e5c3_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(1.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l1572_4daf635c62_41 = value_41
                _roots.scopes[-1].append(local_t2p_l1572_4daf635c62_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1572_4daf635c62_41
                value_44 = _storage._read_tag_722c8d56560652(value_43, _roots.operands[-1])
                value_45 = value_44 == 7
                value_46 = value_45
                if value_45:
                    value_47 = local_t2p_l1572_4daf635c62_41
                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell("cause")
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_49, value_50)
                    value_46 = value_51
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l1569_796877d639_0.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52.tag != 7:
                            raise PortableFault(1, None)
                        value_53 = value_52._read(0)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("cause")
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l1572_4daf635c62_41
                        value_57 = _storage._copy_722c8d56560652(value_56, False)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("cause")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(False)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(True)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_54, value_55, value_61, value_62, value_63, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1 = False
def fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1(state, local_t2p_l1581_2d87df055c_0, local_t2p_l1582_c8f5bd2fef_1):
    "Generated function: fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1"
    global _linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_captureFrames_106220____d7dfb63ac1 = True
    with state._heap.frame(state, (local_t2p_l1581_2d87df055c_0, local_t2p_l1582_c8f5bd2fef_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1583_a645ce4491_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1583_a645ce4491_3)
                    value_6 = value_5
                local_t2p_l1584_dc044e874b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1584_dc044e874b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1582_c8f5bd2fef_1.get()
                value_9 = value_8 >= 1.0
                value_10 = not (value_9)
                if value_10:
                    try:
                        value_11 = local_t2p_l1584_dc044e874b_6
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
            try:
                value_12 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 - 1.0
                local_t2p_l1585_321631bf4c_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1581_2d87df055c_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1585_321631bf4c_17
                                value_24 = value_23 >= 0.0
                                value_25 = value_24
                                if value_24:
                                    value_26 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l1585_321631bf4c_17
                                    value_29 = value_28
                                    if math.isnan(value_29):
                                        value_29 = 0
                                    elif math.isinf(value_29):
                                        value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                    else:
                                        value_29 = int(value_29)
                                    value_30 = int(value_29) & ((1 << 64) - 1)
                                    if value_30 < 0 or value_30 >= len(value_27.cells):
                                        raise PortableFault(1, None)
                                    value_31 = value_27.cells[value_30].get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1581_2d87df055c_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_35, value_38)
                                    value_40 = not (value_39)
                                    value_25 = value_40
                                value_41 = value_25
                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_42 = local_t2p_l1585_321631bf4c_17
                                    value_43 = value_42 - 1.0
                                    local_t2p_l1585_321631bf4c_17 = value_43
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
                        value_44 = local_t2p_l1585_321631bf4c_17
                        value_45 = value_44 - 1.0
                        local_t2p_l1585_321631bf4c_17 = value_45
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
                while True:
                    try:
                        value_46 = local_t2p_l1585_321631bf4c_17
                        value_47 = value_46 >= 0.0
                        value_48 = value_47
                        if value_47:
                            value_49 = local_t2p_l1584_dc044e874b_6
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = len(value_50.cells)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            value_53 = float(value_52)
                            value_54 = value_53 + 1.0
                            value_55 = local_t2p_l1582_c8f5bd2fef_1.get()
                            value_56 = value_54 <= value_55
                            value_48 = value_56
                        value_57 = value_48
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_57:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_58 = state.global_t2p_rt_core_ts_sourceCallFrames_105378___39d09d3b5f.get()
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                value_60 = local_t2p_l1585_321631bf4c_17
                                value_61 = value_60
                                if math.isnan(value_61):
                                    value_61 = 0
                                elif math.isinf(value_61):
                                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                else:
                                    value_61 = int(value_61)
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                if value_62 < 0 or value_62 >= len(value_59.cells):
                                    raise PortableFault(1, None)
                                value_63 = value_59.cells[value_62].get()
                                local_t2p_l1586_768e866e13_63 = value_63
                                _roots.scopes[-1].append(local_t2p_l1586_768e866e13_63)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l1584_dc044e874b_6
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65.get()
                                _stmt_stack[-1].append(value_66)
                                with _roots.heap.scope_context:
                                    try:
                                        value_67 = local_t2p_l1586_768e866e13_63
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                        value_70 = local_t2p_l1586_768e866e13_63
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_CapturedFrame_105318____311b205354(value_69, value_72)
                                        local_t2p_l1587_003c71ccc2_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_75 = _roots.keep(local_t2p_l1587_003c71ccc2_73)
                                    value_76 = value_75
                                value_77 = value_66.capacity
                                try:
                                    value_66.cells.append(_Cell(value_76))
                                    value_78 = len(value_66.cells)
                                    value_66.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                    if value_66.capacity != value_77:
                                        value_66.owner = object()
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
                                value_79 = local_t2p_l1585_321631bf4c_17
                                value_80 = value_79 - 1.0
                                local_t2p_l1585_321631bf4c_17 = value_80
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
                value_81 = local_t2p_l1584_dc044e874b_6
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

_linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10 = False
def fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state):
    "Generated function: fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10"
    global _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_ce16abd79699d0(value_1, _roots.operands[-1])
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
                        value_6 = value_5.invoke("RangeError")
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
                value_7 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("RangeError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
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

_linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3 = False
def fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3(state):
    "Generated function: fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3"
    global _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_ce16abd79699d0(value_1, _roots.operands[-1])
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
                        value_6 = value_5.invoke("ReferenceError")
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
                value_7 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("ReferenceError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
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

def fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, local_t2p_l1648_8c5590b543_0):
    "Generated function: fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe"
    with state._heap.frame(state, (local_t2p_l1648_8c5590b543_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1648_8c5590b543_0.get()
                raise PortableFault(1, value_2)
                return None
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66 = False
def fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66(state):
    "Generated function: fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66"
    global _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsSymbolGlobal_122939____db22e16a66 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_4)
                            value_5 = _Cell(0.0)
                            _stmt_stack[-1].append(value_5)
                            def value_6():
                                def invoke(argument0, argument1):
                                    return unit_de618a50001c.fn_t2p_rt_core_ts_symbolCall_120790____452e4679af(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_symbolCall_120790____452e4679af, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_symbolCall_120790____452e4679af), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                            _stmt_stack[-1].append(value_9)
                            local_t2p_l1702_81478edeba_9 = _roots.bind(_Cell(value_9))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_11 = local_t2p_l1702_81478edeba_9.get()
                            value_12 = _storage._copy_722c8d56560652(value_11, False)
                            state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3.value, value_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l1702_81478edeba_9.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                            value_15 = value_14 == 7
                            if value_15:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_16 = local_t2p_l1702_81478edeba_9.get()
                                        _stmt_stack[-1].append(value_16)
                                        if value_16.tag != 7:
                                            raise PortableFault(1, None)
                                        value_17 = value_16._read(0)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _Cell(value_17)
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell("for")
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = _Cell("for")
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_21)
                                        def value_22():
                                            def invoke(argument0, argument1):
                                                return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda(state, _Cell(argument0), _Cell(argument1))
                                            def clone():
                                                return value_22()
                                            return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_symbolFor_121021____4985c0deda), (state, ))
                                        value_23 = _roots.keep(value_22())
                                        value_24 = _Cell(value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_20, value_21, value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(False)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(True)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(True)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, value_19, value_26, value_27, value_28, value_29)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_31 = local_t2p_l1702_81478edeba_9.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31.tag != 7:
                                            raise PortableFault(1, None)
                                        value_32 = value_31._read(0)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell("keyFor")
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell("keyFor")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_36)
                                        def value_37():
                                            def invoke(argument0, argument1):
                                                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663(state, _Cell(argument0), _Cell(argument1))
                                            def clone():
                                                return value_37()
                                            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663), (state, ))
                                        value_38 = _roots.keep(value_37())
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_35, value_36, value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(False)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(True)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(True)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, value_34, value_41, value_42, value_43, value_44)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_46 = local_t2p_l1702_81478edeba_9.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_46.tag != 7:
                                            raise PortableFault(1, None)
                                        value_47 = value_46._read(0)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell("prototype")
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(False)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(False)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(False)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_48, value_49, value_53, value_54, value_55, value_56)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_58():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_59 = [_Cell(item) for item in ("asyncIterator", "hasInstance", "isConcatSpreadable", "iterator", "match", "matchAll", "replace", "search", "species", "split", "toPrimitive", "toStringTag", "unscopables", "dispose", "asyncDispose",)]
                                                    value_60 = _Vector(value_59, 15)
                                                    local_t2p_l1703_c1481a5fc4_60 = _roots.bind(_Cell(value_60))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_62 = _roots.keep(local_t2p_l1703_c1481a5fc4_60)
                                                value_63 = value_62
                                            return value_63
                                        value_64 = _roots.keep(value_58())
                                        local_t2p_l1704_1b585e45bc_64 = _roots.bind(_Cell(value_64))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_66():
                                            try:
                                                local_t2p_l1705_ce9486d568_66 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_68 = local_t2p_l1705_ce9486d568_66
                                                        value_69 = local_t2p_l1704_1b585e45bc_64.get()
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
                                                        with _roots.heap.statement_context:
                                                            value_76 = local_t2p_l1702_81478edeba_9.get()
                                                            _stmt_stack[-1].append(value_76)
                                                            if value_76.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_77 = value_76._read(0)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = _Cell(value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = local_t2p_l1704_1b585e45bc_64.get()
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = local_t2p_l1705_ce9486d568_66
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
                                                            value_85 = _Cell(value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = local_t2p_l1704_1b585e45bc_64.get()
                                                            _stmt_stack[-1].append(value_86)
                                                            if value_86 is None:
                                                                raise PortableFault(1, None)
                                                            value_87 = value_86.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = local_t2p_l1705_ce9486d568_66
                                                            value_89 = value_88
                                                            if math.isnan(value_89):
                                                                value_89 = 0
                                                            elif math.isinf(value_89):
                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                            else:
                                                                value_89 = int(value_89)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            if value_90 < 0 or value_90 >= len(value_87.cells):
                                                                raise PortableFault(1, None)
                                                            value_91 = value_87.cells[value_90].get()
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = _Cell(value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(False)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(False)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell(False)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_78, value_85, value_94, value_95, value_96, value_97)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_99 = local_t2p_l1705_ce9486d568_66
                                                            value_100 = value_99 + 1.0
                                                            local_t2p_l1705_ce9486d568_66 = value_100
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_66()
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = local_t2p_l1702_81478edeba_9.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_101.tag != 7:
                                            raise PortableFault(1, None)
                                        value_102 = value_101._read(0)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell("Symbol")
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_103, value_104)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_106 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("constructor")
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1702_81478edeba_9.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _storage._copy_722c8d56560652(value_109, False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(True)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_107, value_108, value_111, value_112, value_113, value_114)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_116 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("toString")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell("toString")
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(0.0)
                            _stmt_stack[-1].append(value_120)
                            def value_121():
                                def invoke(argument0, argument1):
                                    return unit_232313f05355.fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_121()
                                return _Function(unit_232313f05355.fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_symbolToString_122493____0d7c9c59eb), (state, ))
                            value_122 = _roots.keep(value_121())
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_119, value_120, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(False)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_117, value_118, value_125, value_126, value_127, value_128)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_130 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(0.0)
                            _stmt_stack[-1].append(value_134)
                            def value_135():
                                def invoke(argument0, argument1):
                                    return unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_135()
                                return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolValueOf_122268____65b9035d3b), (state, ))
                            value_136 = _roots.keep(value_135())
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_133, value_134, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(False)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(True)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(True)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_131, value_132, value_139, value_140, value_141, value_142)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_144 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("description")
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell("get description")
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(0.0)
                            _stmt_stack[-1].append(value_148)
                            def value_149():
                                def invoke(argument0, argument1):
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_149()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolDescription_122695__d847a2a1c7), (state, ))
                            value_150 = _roots.keep(value_149())
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_147, value_148, value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_154)
                            state._heap.poll()
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(False)
                            _stmt_stack[-1].append(value_156)
                            value_157 = fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_145, value_146, value_153, value_155, value_156)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_158 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell("toPrimitive")
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell("[Symbol.toPrimitive]")
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(1.0)
                            _stmt_stack[-1].append(value_164)
                            def value_165():
                                def invoke(argument0, argument1):
                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_165()
                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_symbolToPrimitive_122372__25714cfc56), (state, ))
                            value_166 = _roots.keep(value_165())
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_163, value_164, value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(False)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(False)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(True)
                            _stmt_stack[-1].append(value_172)
                            value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_159, value_162, value_169, value_170, value_171, value_172)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_174 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = "Symbol"
                            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                            _stmt_stack[-1].append(value_180)
                            state._heap.poll()
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(False)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(True)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_175, value_178, value_181, value_182, value_183, value_184)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_186 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell("Symbol.prototype")
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_187, value_188)
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_190 = state.global_t2p_rt_core_ts_symbolGlobalCache_116439__0266787ff3.get()
                value_191 = _storage._copy_722c8d56560652(value_190, False)
                _roots.operands[0].append(value_191)
                return value_191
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

_linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce = False
def fn_t2p_rt_core_ts_reflectGet_132981____65899318ce(state, local_t2p_l1786_18075c2c29_0, local_t2p_l1787_4c4167fdca_1):
    "Generated function: fn_t2p_rt_core_ts_reflectGet_132981____65899318ce"
    global _linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_reflectGet_132981____65899318ce = True
    with state._heap.frame(state, (local_t2p_l1786_18075c2c29_0, local_t2p_l1787_4c4167fdca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1787_4c4167fdca_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1788_4e6c2848ab_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1788_4e6c2848ab_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1788_4e6c2848ab_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.get called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
                value_13 = local_t2p_l1787_4c4167fdca_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1789_cf36b144ac_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1789_cf36b144ac_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1788_4e6c2848ab_6
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1789_cf36b144ac_18
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1787_4c4167fdca_1.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = value_30 < 3.0
                if value_31:
                    value_33 = local_t2p_l1788_4e6c2848ab_6
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_32 = value_34
                else:
                    value_35 = local_t2p_l1787_4c4167fdca_1.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = 2.0
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_39 = value_36.cells[value_38].get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_32 = value_40
                value_41 = _Cell(value_32)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_22, value_25, value_41)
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

def fn_t2p_rt_core_ts_jsToNumberChecked_133974__fc8aea5979(state, local_t2p_l1792_aca0c38372_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumberChecked_133974__fc8aea5979"
    with state._heap.frame(state, (local_t2p_l1792_aca0c38372_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1792_aca0c38372_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                if value_4:
                    try:
                        value_5 = local_t2p_l1792_aca0c38372_0.get()
                        if value_5.tag != 3:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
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
                value_7 = _Cell("t2p: a value the compiler types as number is not a number")
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_jsToBooleanChecked_134341_1f2854ac4d(state, local_t2p_l1794_f965f68674_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsToBooleanChecked_134341_1f2854ac4d"
    with state._heap.frame(state, (local_t2p_l1794_f965f68674_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1794_f965f68674_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 2
                if value_4:
                    try:
                        value_5 = local_t2p_l1794_f965f68674_0.get()
                        if value_5.tag != 2:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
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
                value_7 = _Cell("t2p: a value the compiler types as boolean is not a boolean")
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75 = False
def fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75(state, local_t2p_l1936_768769824c_0, local_t2p_l1937_6f7a999de9_1):
    "Generated function: fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75"
    global _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75, unit_524762336638, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintMultiplySigned_1507_a63322ff75 = True
    with state._heap.frame(state, (local_t2p_l1936_768769824c_0, local_t2p_l1937_6f7a999de9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1936_768769824c_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 == 0.0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l1937_6f7a999de9_1.get()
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
                    value_11 = value_19
                if value_11:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = _Vector([], 0)
                                        local_t2p_l1938_52ba017917_20 = _roots.bind(_Cell(value_20))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_22 = _roots.keep(local_t2p_l1938_52ba017917_20)
                                    value_23 = value_22
                                value_24 = _roots.keep(unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_23))
                                local_t2p_l1939_9246affe1b_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l1939_9246affe1b_24)
                            value_27 = value_26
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
                value_28 = local_t2p_l1936_768769824c_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_31)
                value_33 = local_t2p_l1937_6f7a999de9_1.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_36)
                value_38 = value_32 + value_37
                value_39 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577.get()
                value_40 = value_38 > value_39
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l1936_768769824c_0.get()
                        _roots.operands[0].append(value_42)
                        return value_42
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
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l1936_768769824c_0.get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        value_46 = local_t2p_l1937_6f7a999de9_1.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                        value_49 = value_45 != value_48
                        value_50 = local_t2p_l1936_768769824c_0.get()
                        _stmt_stack[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l1937_6f7a999de9_1.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc(state, value_53, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _roots.keep(unit_524762336638.Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(value_49, value_58))
                        local_t2p_l1940_2435d75da1_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l1940_2435d75da1_59)
                    value_62 = value_61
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

_linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a = False
def fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, local_t2p_l2026_c3ce8ca4e1_0):
    "Generated function: fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a"
    global _linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a = True
    with state._heap.frame(state, (local_t2p_l2026_c3ce8ca4e1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2026_c3ce8ca4e1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("string")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2027_7b6740b37e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2027_7b6740b37e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2027_7b6740b37e_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 5
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l2027_7b6740b37e_6
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 == 4
                    value_11 = value_14
                if value_11:
                    try:
                        value_15 = local_t2p_l2027_7b6740b37e_6
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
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
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2027_7b6740b37e_6
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                state._heap.poll()
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8 = False
def fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, local_t2p_l2051_e7ca4a2013_0, local_t2p_l2052_3fc2f58468_1):
    "Generated function: fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8"
    global _linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8 = True
    with state._heap.frame(state, (local_t2p_l2051_e7ca4a2013_0, local_t2p_l2052_3fc2f58468_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2051_e7ca4a2013_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2051_e7ca4a2013_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 5:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_8)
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
                        value_10 = local_t2p_l2051_e7ca4a2013_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l2052_3fc2f58468_1.get()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_12, value_14)
                        value_16 = value_15.encode('utf-16-le')
                        def value_17(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_18 = _roots.keep(value_17(value_16))
                        local_t2p_l2053_417bc2a860_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l2053_417bc2a860_18)
                    value_21 = value_20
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

def fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, local_t2p_l2068_5377bab668_0, local_t2p_l2069_8a3b829e20_1, local_t2p_l2070_dfad6d69bb_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c"
    with state._heap.frame(state, (local_t2p_l2068_5377bab668_0, local_t2p_l2069_8a3b829e20_1, local_t2p_l2070_dfad6d69bb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2068_5377bab668_0.get()
                value_5 = local_t2p_l2069_8a3b829e20_1.get()
                value_6 = value_4 < value_5
                if value_6:
                    try:
                        value_7 = local_t2p_l2069_8a3b829e20_1.get()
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
                value_8 = local_t2p_l2068_5377bab668_0.get()
                value_9 = local_t2p_l2070_dfad6d69bb_2.get()
                value_10 = value_8 > value_9
                if value_10:
                    try:
                        value_11 = local_t2p_l2070_dfad6d69bb_2.get()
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
            try:
                value_12 = local_t2p_l2068_5377bab668_0.get()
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

_linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e = False
def fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e(state, local_t2p_l2162_9f7c4d84a0_0, local_t2p_l2163_6d3055cabd_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e"
    global _linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringTrimEnd_171639____f49c1b1c1e = True
    with state._heap.frame(state, (local_t2p_l2162_9f7c4d84a0_0, local_t2p_l2163_6d3055cabd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2162_9f7c4d84a0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("trimEnd")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, value_5, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794 = False
def fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794(state, local_t2p_l2333_92c1e304d8_0, local_t2p_l2334_7c5c646add_1):
    "Generated function: fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794"
    global _linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794 = True
    with state._heap.frame(state, (local_t2p_l2333_92c1e304d8_0, local_t2p_l2334_7c5c646add_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2333_92c1e304d8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = False
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_6,))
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
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2333_92c1e304d8_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("isWellFormed")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = True
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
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

_linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2 = False
def fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2(state, local_t2p_l2335_208d976d6f_0, local_t2p_l2336_749f3353a0_1):
    "Generated function: fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2"
    global _linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringToWellFormed_183406_c8e9ecf4d2 = True
    with state._heap.frame(state, (local_t2p_l2335_208d976d6f_0, local_t2p_l2336_749f3353a0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2335_208d976d6f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2335_208d976d6f_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 5:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946(state, value_10)
                        value_12 = value_11
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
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
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2335_208d976d6f_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("toWellFormed")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_16, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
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

def fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff(state, local_t2p_l2742_38df97f94f_0, local_t2p_l2743_d8c6c99868_1, local_t2p_l2744_9172d369a0_2, local_t2p_l2745_c3a590ed24_3, local_t2p_l2746_7441c9b066_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortCopy_217905____0f88a9c9ff"
    with state._heap.frame(state, (local_t2p_l2742_38df97f94f_0, local_t2p_l2743_d8c6c99868_1, local_t2p_l2744_9172d369a0_2, local_t2p_l2745_c3a590ed24_3, local_t2p_l2746_7441c9b066_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2743_d8c6c99868_1.get()
                value_7 = local_t2p_l2745_c3a590ed24_3.get()
                value_8 = value_6 < value_7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        try:
                            value_9 = local_t2p_l2746_7441c9b066_4.get()
                            value_10 = value_9 - 1.0
                            local_t2p_l2747_90802e0a88_10 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_12 = local_t2p_l2747_90802e0a88_10
                                    value_13 = value_12 >= 0.0
                                    value_14 = value_13
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_14:
                                    break
                                try:
                                    try:
                                        value_15 = None
                                        try:
                                            value_17 = local_t2p_l2744_9172d369a0_2.get()
                                            if value_17 is None:
                                                raise PortableFault(1, None)
                                            value_18 = value_17.get()
                                            value_16 = value_18
                                        except PortableFault as value_19:
                                            value_15 = value_19
                                            value_16 = None
                                        value_20 = local_t2p_l2745_c3a590ed24_3.get()
                                        value_21 = local_t2p_l2747_90802e0a88_10
                                        value_22 = value_20 + value_21
                                        value_23 = value_22
                                        if math.isnan(value_23):
                                            value_23 = 0
                                        elif math.isinf(value_23):
                                            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                        else:
                                            value_23 = int(value_23)
                                        value_24 = int(value_23) & ((1 << 64) - 1)
                                        value_25 = local_t2p_l2742_38df97f94f_0.get()
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = local_t2p_l2743_d8c6c99868_1.get()
                                        value_28 = local_t2p_l2747_90802e0a88_10
                                        value_29 = value_27 + value_28
                                        value_30 = value_29
                                        if math.isnan(value_30):
                                            value_30 = 0
                                        elif math.isinf(value_30):
                                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                        else:
                                            value_30 = int(value_30)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        if value_31 < 0 or value_31 >= len(value_26.cells):
                                            raise PortableFault(1, None)
                                        value_32 = value_26.cells[value_31].get()
                                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                                        if value_15 is not None:
                                            raise value_15
                                        if value_24 < 0 or value_24 >= len(value_16.cells):
                                            raise PortableFault(1, None)
                                        value_16.cells[value_24].value = _storage._store_722c8d56560652(value_16.cells[value_24].value, value_33)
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
                                        value_34 = local_t2p_l2747_90802e0a88_10
                                        value_35 = value_34 - 1.0
                                        local_t2p_l2747_90802e0a88_10 = value_35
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
                else:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2748_e8f13c4662_35 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_37 = local_t2p_l2748_e8f13c4662_35
                                    value_38 = local_t2p_l2746_7441c9b066_4.get()
                                    value_39 = value_37 < value_38
                                    value_40 = value_39
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_40:
                                    break
                                try:
                                    try:
                                        value_41 = None
                                        try:
                                            value_43 = local_t2p_l2744_9172d369a0_2.get()
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            value_42 = value_44
                                        except PortableFault as value_45:
                                            value_41 = value_45
                                            value_42 = None
                                        value_46 = local_t2p_l2745_c3a590ed24_3.get()
                                        value_47 = local_t2p_l2748_e8f13c4662_35
                                        value_48 = value_46 + value_47
                                        value_49 = value_48
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        value_51 = local_t2p_l2742_38df97f94f_0.get()
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        value_53 = local_t2p_l2743_d8c6c99868_1.get()
                                        value_54 = local_t2p_l2748_e8f13c4662_35
                                        value_55 = value_53 + value_54
                                        value_56 = value_55
                                        if math.isnan(value_56):
                                            value_56 = 0
                                        elif math.isinf(value_56):
                                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                        else:
                                            value_56 = int(value_56)
                                        value_57 = int(value_56) & ((1 << 64) - 1)
                                        if value_57 < 0 or value_57 >= len(value_52.cells):
                                            raise PortableFault(1, None)
                                        value_58 = value_52.cells[value_57].get()
                                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                                        if value_41 is not None:
                                            raise value_41
                                        if value_50 < 0 or value_50 >= len(value_42.cells):
                                            raise PortableFault(1, None)
                                        value_42.cells[value_50].value = _storage._store_722c8d56560652(value_42.cells[value_50].value, value_59)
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
                                        value_60 = local_t2p_l2748_e8f13c4662_35
                                        value_61 = value_60 + 1.0
                                        local_t2p_l2748_e8f13c4662_35 = value_61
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3 = False
def fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, local_t2p_l2761_29827b4a27_0, local_t2p_l2762_59a0f9d829_1, local_t2p_l2763_b1d3a21de2_2, local_t2p_l2764_72bd61a0ff_3, local_t2p_l2765_0ccec465b3_4, local_t2p_l2766_626e1d221d_5) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3"
    global _linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3 = True
    with state._heap.frame(state, (local_t2p_l2761_29827b4a27_0, local_t2p_l2762_59a0f9d829_1, local_t2p_l2763_b1d3a21de2_2, local_t2p_l2764_72bd61a0ff_3, local_t2p_l2765_0ccec465b3_4, local_t2p_l2766_626e1d221d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l2767_ae24c9406f_6 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2768_93acb6b521_7 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2761_29827b4a27_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2763_b1d3a21de2_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2762_59a0f9d829_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2764_72bd61a0ff_3.get()
                value_17 = local_t2p_l2766_626e1d221d_5.get()
                value_18 = value_16 + value_17
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_21 = value_15.cells[value_20].get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_10, value_13, value_23)
                value_25 = value_24 < 0.0
                if value_25:
                    try:
                        value_26 = local_t2p_l2766_626e1d221d_5.get()
                        value_27 = value_26 + 1.0
                        local_t2p_l2769_022f3063b1_27 = value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_29 = local_t2p_l2768_93acb6b521_7
                                value_30 = local_t2p_l2769_022f3063b1_27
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
                                    value_33 = local_t2p_l2761_29827b4a27_0.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2763_b1d3a21de2_2.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = local_t2p_l2762_59a0f9d829_1.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l2764_72bd61a0ff_3.get()
                                    value_41 = local_t2p_l2766_626e1d221d_5.get()
                                    value_42 = value_40 + value_41
                                    value_43 = local_t2p_l2768_93acb6b521_7
                                    value_44 = value_42 - value_43
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_39.cells[value_46].get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_34, value_37, value_49)
                                    value_51 = value_50 >= 0.0
                                    if value_51:
                                        def value_52():
                                            nonlocal local_t2p_l2767_ae24c9406f_6, local_t2p_l2768_93acb6b521_7, local_t2p_l2769_022f3063b1_27
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_52()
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
                                    value_53 = local_t2p_l2768_93acb6b521_7
                                    local_t2p_l2767_ae24c9406f_6 = value_53
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_54 = local_t2p_l2768_93acb6b521_7
                                    value_55 = value_54 * 2.0
                                    value_56 = value_55 + 1.0
                                    local_t2p_l2768_93acb6b521_7 = value_56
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
                        value_57 = local_t2p_l2768_93acb6b521_7
                        value_58 = local_t2p_l2769_022f3063b1_27
                        value_59 = value_57 > value_58
                        if value_59:
                            try:
                                value_60 = local_t2p_l2769_022f3063b1_27
                                local_t2p_l2768_93acb6b521_7 = value_60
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
                        value_61 = local_t2p_l2767_ae24c9406f_6
                        local_t2p_l2770_a2500dc49a_61 = value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_63 = local_t2p_l2766_626e1d221d_5.get()
                        value_64 = local_t2p_l2768_93acb6b521_7
                        value_65 = value_63 - value_64
                        local_t2p_l2767_ae24c9406f_6 = value_65
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_66 = local_t2p_l2766_626e1d221d_5.get()
                        value_67 = local_t2p_l2770_a2500dc49a_61
                        value_68 = value_66 - value_67
                        local_t2p_l2768_93acb6b521_7 = value_68
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    try:
                        value_69 = local_t2p_l2765_0ccec465b3_4.get()
                        value_70 = local_t2p_l2766_626e1d221d_5.get()
                        value_71 = value_69 - value_70
                        local_t2p_l2771_750fd8f00f_71 = value_71
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_73 = local_t2p_l2768_93acb6b521_7
                                value_74 = local_t2p_l2771_750fd8f00f_71
                                value_75 = value_73 < value_74
                                value_76 = value_75
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_76:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l2761_29827b4a27_0.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l2763_b1d3a21de2_2.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l2762_59a0f9d829_1.get()
                                    _stmt_stack[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l2764_72bd61a0ff_3.get()
                                    value_85 = local_t2p_l2766_626e1d221d_5.get()
                                    value_86 = value_84 + value_85
                                    value_87 = local_t2p_l2768_93acb6b521_7
                                    value_88 = value_86 + value_87
                                    value_89 = value_88
                                    if math.isnan(value_89):
                                        value_89 = 0
                                    elif math.isinf(value_89):
                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                    else:
                                        value_89 = int(value_89)
                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                    if value_90 < 0 or value_90 >= len(value_83.cells):
                                        raise PortableFault(1, None)
                                    value_91 = value_83.cells[value_90].get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _storage._copy_722c8d56560652(value_91, False)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_78, value_81, value_93)
                                    value_95 = value_94 < 0.0
                                    if value_95:
                                        def value_96():
                                            nonlocal local_t2p_l2767_ae24c9406f_6, local_t2p_l2768_93acb6b521_7, local_t2p_l2771_750fd8f00f_71
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_96()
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
                                    value_97 = local_t2p_l2768_93acb6b521_7
                                    local_t2p_l2767_ae24c9406f_6 = value_97
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_98 = local_t2p_l2768_93acb6b521_7
                                    value_99 = value_98 * 2.0
                                    value_100 = value_99 + 1.0
                                    local_t2p_l2768_93acb6b521_7 = value_100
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
                        value_101 = local_t2p_l2768_93acb6b521_7
                        value_102 = local_t2p_l2771_750fd8f00f_71
                        value_103 = value_101 > value_102
                        if value_103:
                            try:
                                value_104 = local_t2p_l2771_750fd8f00f_71
                                local_t2p_l2768_93acb6b521_7 = value_104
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
                        value_105 = local_t2p_l2767_ae24c9406f_6
                        value_106 = local_t2p_l2766_626e1d221d_5.get()
                        value_107 = value_105 + value_106
                        local_t2p_l2767_ae24c9406f_6 = value_107
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_108 = local_t2p_l2768_93acb6b521_7
                        value_109 = local_t2p_l2766_626e1d221d_5.get()
                        value_110 = value_108 + value_109
                        local_t2p_l2768_93acb6b521_7 = value_110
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
                value_111 = local_t2p_l2767_ae24c9406f_6
                value_112 = value_111 + 1.0
                local_t2p_l2767_ae24c9406f_6 = value_112
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_113 = local_t2p_l2767_ae24c9406f_6
                        value_114 = local_t2p_l2768_93acb6b521_7
                        value_115 = value_113 < value_114
                        value_116 = value_115
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_116:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_117 = local_t2p_l2767_ae24c9406f_6
                            value_118 = local_t2p_l2768_93acb6b521_7
                            value_119 = local_t2p_l2767_ae24c9406f_6
                            value_120 = value_118 - value_119
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, value_121)
                            value_123 = value_117 + value_122
                            local_t2p_l2772_2f3dbbb2c9_123 = value_123
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_125 = local_t2p_l2761_29827b4a27_0.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l2763_b1d3a21de2_2.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = _storage._copy_722c8d56560652(value_127, False)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l2762_59a0f9d829_1.get()
                            _stmt_stack[-1].append(value_130)
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130.get()
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l2764_72bd61a0ff_3.get()
                            value_133 = local_t2p_l2772_2f3dbbb2c9_123
                            value_134 = value_132 + value_133
                            value_135 = value_134
                            if math.isnan(value_135):
                                value_135 = 0
                            elif math.isinf(value_135):
                                value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                            else:
                                value_135 = int(value_135)
                            value_136 = int(value_135) & ((1 << 64) - 1)
                            if value_136 < 0 or value_136 >= len(value_131.cells):
                                raise PortableFault(1, None)
                            value_137 = value_131.cells[value_136].get()
                            _stmt_stack[-1].append(value_137)
                            value_138 = _storage._copy_722c8d56560652(value_137, False)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_126, value_129, value_139)
                            value_141 = value_140 < 0.0
                            if value_141:
                                try:
                                    value_142 = local_t2p_l2772_2f3dbbb2c9_123
                                    local_t2p_l2768_93acb6b521_7 = value_142
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_143 = local_t2p_l2772_2f3dbbb2c9_123
                                    value_144 = value_143 + 1.0
                                    local_t2p_l2767_ae24c9406f_6 = value_144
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
                value_145 = local_t2p_l2768_93acb6b521_7
                return value_145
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

_linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5 = False
def fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5(state, local_t2p_l2999_1add79faf1_0, local_t2p_l3000_0369104f6f_1):
    "Generated function: fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5"
    global _linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_reflectDefine_246024____8c332be8e5 = True
    with state._heap.frame(state, (local_t2p_l2999_1add79faf1_0, local_t2p_l3000_0369104f6f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3000_0369104f6f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3001_4271ffbde1_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3001_4271ffbde1_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3001_4271ffbde1_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.defineProperty called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
                value_13 = local_t2p_l3000_0369104f6f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3002_91894a82a2_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3002_91894a82a2_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3001_4271ffbde1_6
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3002_91894a82a2_18
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3000_0369104f6f_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalDefine_241993____4aecc5f911(state, value_22, value_25, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9 = False
def fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9(state, local_t2p_l3023_338e3cc57d_0, local_t2p_l3024_1beeabeac6_1, local_t2p_l3025_5a66676681_2):
    "Generated function: fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9"
    global _linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9 = True
    with state._heap.frame(state, (local_t2p_l3023_338e3cc57d_0, local_t2p_l3024_1beeabeac6_1, local_t2p_l3025_5a66676681_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3023_338e3cc57d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("get")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3026_e39d08cf0f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3026_e39d08cf0f_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3026_e39d08cf0f_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                local_t2p_l3027_adbab67ac9_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3027_adbab67ac9_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3026_e39d08cf0f_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                local_t2p_l3028_59a09373aa_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3028_59a09373aa_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3028_59a09373aa_18
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("get")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l3029_6d57fe5591_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3029_6d57fe5591_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3029_6d57fe5591_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l3027_adbab67ac9_13
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l3024_1beeabeac6_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l3025_5a66676681_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_31, value_34, value_37)
                        _stmt_stack[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l3029_6d57fe5591_24
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3028_59a09373aa_18
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                with _roots.heap.scope_context:
                    try:
                        value_45 = local_t2p_l3027_adbab67ac9_13
                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                        value_47 = _Cell(value_46)
                        value_48 = local_t2p_l3024_1beeabeac6_1.get()
                        value_49 = _storage._copy_722c8d56560652(value_48, False)
                        value_50 = _Cell(value_49)
                        value_51 = local_t2p_l3025_5a66676681_2.get()
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        value_53 = _Cell(value_52)
                        value_54 = _Vector([value_47, value_50, value_53], 3)
                        local_t2p_l3030_d0d8ab9b7d_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l3030_d0d8ab9b7d_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_41, value_44, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l3031_e3ebc8b0f0_59 = value_59
                _roots.scopes[-1].append(local_t2p_l3031_e3ebc8b0f0_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_61)
                state._heap.poll()
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                with _roots.heap.scope_context:
                    try:
                        value_63 = local_t2p_l3027_adbab67ac9_13
                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                        value_65 = _Cell(value_64)
                        value_66 = local_t2p_l3024_1beeabeac6_1.get()
                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                        value_68 = _Cell(value_67)
                        value_69 = _Vector([value_65, value_68], 2)
                        local_t2p_l3032_3e7ef5a2b5_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l3032_3e7ef5a2b5_69)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_62, value_73)
                _stmt_stack[-1].append(value_74)
                local_t2p_l3033_914104506e_74 = value_74
                _roots.scopes[-1].append(local_t2p_l3033_914104506e_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l3033_914104506e_74
                value_77 = _storage._read_tag_722c8d56560652(value_76, _roots.operands[-1])
                value_78 = value_77 != 0
                value_79 = value_78
                if value_78:
                    value_80 = local_t2p_l3033_914104506e_74
                    value_81 = _storage._copy_722c8d56560652(value_80, False)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell("configurable")
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85)
                    value_87 = not (value_86)
                    value_79 = value_87
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l3033_914104506e_74
                        value_89 = _storage._copy_722c8d56560652(value_88, False)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell("value")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_90, value_91)
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l3033_914104506e_74
                            value_95 = _storage._copy_722c8d56560652(value_94, False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell("writable")
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99)
                            value_101 = not (value_100)
                            value_93 = value_101
                        value_102 = value_93
                        if value_93:
                            value_103 = local_t2p_l3031_e3ebc8b0f0_59
                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l3033_914104506e_74
                            value_107 = _storage._copy_722c8d56560652(value_106, False)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell("value")
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_105, value_111)
                            value_113 = not (value_112)
                            value_102 = value_113
                        if value_102:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l3024_1beeabeac6_1.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = _storage._copy_722c8d56560652(value_114, False)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_116)
                                value_118 = "'get' on proxy: property '" + value_117
                                value_119 = value_118 + "' is a read-only and non-configurable data property on the proxy target but the proxy did not return its actual value (expected '"
                                value_120 = local_t2p_l3033_914104506e_74
                                value_121 = _storage._copy_722c8d56560652(value_120, False)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("value")
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_122, value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_125)
                                value_127 = value_119 + value_126
                                value_128 = value_127 + "' but got '"
                                value_129 = local_t2p_l3031_e3ebc8b0f0_59
                                value_130 = _storage._copy_722c8d56560652(value_129, False)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_131)
                                value_133 = value_128 + value_132
                                value_134 = value_133 + "')"
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_135)
                                _stmt_stack[-1].append(value_136)
                                _roots.operands[0].append(value_136)
                                return value_136
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = local_t2p_l3033_914104506e_74
                        value_138 = _storage._copy_722c8d56560652(value_137, False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("get")
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_139, value_140)
                        value_142 = value_141
                        if value_141:
                            value_143 = local_t2p_l3033_914104506e_74
                            value_144 = _storage._copy_722c8d56560652(value_143, False)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("get")
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = value_147.tag
                            value_149 = value_148 == 0
                            value_142 = value_149
                        value_150 = value_142
                        if value_142:
                            value_151 = local_t2p_l3031_e3ebc8b0f0_59
                            value_152 = _storage._read_tag_722c8d56560652(value_151, _roots.operands[-1])
                            value_153 = value_152 != 0
                            value_150 = value_153
                        if value_150:
                            _stmt_stack.append([])
                            try:
                                value_154 = local_t2p_l3024_1beeabeac6_1.get()
                                _stmt_stack[-1].append(value_154)
                                value_155 = _storage._copy_722c8d56560652(value_154, False)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_156)
                                value_158 = "'get' on proxy: property '" + value_157
                                value_159 = value_158 + "' is a non-configurable accessor property on the proxy target and does not have a getter function, but the trap did not return 'undefined' (got '"
                                value_160 = local_t2p_l3031_e3ebc8b0f0_59
                                value_161 = _storage._copy_722c8d56560652(value_160, False)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_162)
                                value_164 = value_159 + value_163
                                value_165 = value_164 + "')"
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_166)
                                _stmt_stack[-1].append(value_167)
                                _roots.operands[0].append(value_167)
                                return value_167
                            except (_Return, _Thrown) as _stmt_error:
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
                value_168 = local_t2p_l3031_e3ebc8b0f0_59
                value_169 = _storage._copy_722c8d56560652(value_168, False)
                _roots.operands[0].append(value_169)
                return value_169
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

_linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503 = False
def fn_t2p_rt_core_ts_t2p_top_272077____7b73390503(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272077____7b73390503"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272077____7b73390503 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("bind")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("bind")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionBind_234003____8a6c097c6e), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915 = False
def fn_t2p_rt_core_ts_t2p_top_273250____abdc915915(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273250____abdc915915"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273250____abdc915915 = True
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
                value_3 = _Cell("findIndex")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_arrayFindIndex_205599____d4fa3ffe33), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787 = False
def fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787 = True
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
                value_3 = _Cell("findLastIndex")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0 = False
def fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273664____87acbffde0 = True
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
                value_3 = _Cell("concat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayConcat_212592____dfe9669213), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600 = False
def fn_t2p_rt_core_ts_t2p_top_273970____17b0621600(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273970____17b0621600"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273970____17b0621600 = True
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
                value_3 = _Cell("toSorted")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toSorted")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071 = False
def fn_t2p_rt_core_ts_t2p_top_274128____f462977071(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274128____f462977071"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274128____f462977071 = True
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
                value_3 = _Cell("charCodeAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringCharCodeAt_166747___0d88de0ca1), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717 = False
def fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_274185____b1cdf75717 = True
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
                value_3 = _Cell("codePointAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306 = False
def fn_t2p_rt_core_ts_t2p_top_275589____ea63834306(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275589____ea63834306"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275589____ea63834306 = True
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
                value_3 = _Cell("isWellFormed")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringIsWellFormed_183202_515ab38794), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66 = False
def fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275711____a53ecd5d66 = True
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
                value_3 = _Cell("toUpperCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringToUpperCase_191776__374d3d2831), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c = False
def fn_t2p_rt_core_ts_t2p_top_275971____da609a603c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275971____da609a603c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_275971____da609a603c = True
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
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c = False
def fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_276494____e6bb61227c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee = False
def fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee(state, local_t2p_l3257_9ebeba6641_0, local_t2p_l3258_b260416300_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_arrayIteratorNext_281801__81db41d9ee = True
    with state._heap.frame(state, (local_t2p_l3257_9ebeba6641_0, local_t2p_l3258_b260416300_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3257_9ebeba6641_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Array")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa = False
def fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa(state, local_t2p_l3329_6352c0c9cb_0, local_t2p_l3330_5e325d9e76_1):
    "Generated function: fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa"
    global _linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa, unit_51fda80c043a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa = True
    with state._heap.frame(state, (local_t2p_l3329_6352c0c9cb_0, local_t2p_l3330_5e325d9e76_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3330_5e325d9e76_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3331_e95f03ea3f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3331_e95f03ea3f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3331_e95f03ea3f_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l3331_e95f03ea3f_6
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 == 6
                    value_15 = value_14
                    if value_14:
                        value_16 = local_t2p_l3331_e95f03ea3f_6
                        if value_16.tag != 6:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_18)
                        value_15 = value_19
                    value_11 = value_15
                local_t2p_l3332_52e6bf1c59_19 = value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3332_52e6bf1c59_19
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("WeakRef: invalid target")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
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
                value_25 = local_t2p_l3329_6352c0c9cb_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 7
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = state.global_t2p_rt_core_ts_weakRefTargets_294036____7059116e4b.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3329_6352c0c9cb_0.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29.tag != 7:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3331_e95f03ea3f_6
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        if not isinstance(value_28, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_28.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
                        value_28.set_entry(value_30, value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45 = False
def fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45(state, local_t2p_l3409_a6a836600f_0, local_t2p_l3410_43978669da_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45"
    global _linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_weakSetCall_301878____192bcf6f45 = True
    with state._heap.frame(state, (local_t2p_l3409_a6a836600f_0, local_t2p_l3410_43978669da_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor WeakSet requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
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

_linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6 = False
def fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6(state, local_t2p_l3419_d000d2b686_0, local_t2p_l3420_a864d23461_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6"
    global _linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6 = True
    with state._heap.frame(state, (local_t2p_l3419_d000d2b686_0, local_t2p_l3420_a864d23461_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3419_d000d2b686_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3419_d000d2b686_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 7:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                        value_10 = value_9 == 0.0
                        if value_10:
                            try:
                                value_11 = state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53.get()
                                if 4294967295.0 == 0.0:
                                    value_12 = float('nan')
                                else:
                                    try:
                                        value_12 = math.fmod(value_11, 4294967295.0)
                                    except ValueError:
                                        value_12 = float('nan')
                                value_13 = value_12 + 1.0
                                state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53.value = value_13
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_14 = None
                                try:
                                    value_16 = local_t2p_l3419_d000d2b686_0.get()
                                    if value_16.tag != 7:
                                        raise PortableFault(1, None)
                                    value_17 = value_16._read(0)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_15 = value_18
                                except PortableFault as value_19:
                                    value_14 = value_19
                                    value_15 = None
                                value_20 = state.global_t2p_rt_core_ts_nextCollectionHash_303859_499d2aee53.get()
                                if value_14 is not None:
                                    raise value_14
                                value_15._cell(5).value = value_20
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
                        value_21 = local_t2p_l3419_d000d2b686_0.get()
                        if value_21.tag != 7:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                        return value_24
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
                value_25 = local_t2p_l3419_d000d2b686_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 3
                if value_27:
                    try:
                        value_28 = local_t2p_l3419_d000d2b686_0.get()
                        if value_28.tag != 3:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        local_t2p_l3421_74c0d8045e_29 = value_29
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l3421_74c0d8045e_29
                        value_32 = -(9007199254740992.0)
                        value_33 = value_31 > value_32
                        value_34 = value_33
                        if value_33:
                            value_35 = local_t2p_l3421_74c0d8045e_29
                            value_36 = value_35 < 9007199254740992.0
                            value_34 = value_36
                        value_37 = value_34
                        if value_34:
                            value_38 = local_t2p_l3421_74c0d8045e_29
                            if 1.0 == 0.0:
                                value_39 = float('nan')
                            else:
                                try:
                                    value_39 = math.fmod(value_38, 1.0)
                                except ValueError:
                                    value_39 = float('nan')
                            value_40 = value_39 == 0.0
                            value_37 = value_40
                        if value_37:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l3421_74c0d8045e_29
                                value_42 = value_41 < 0.0
                                if value_42:
                                    value_44 = local_t2p_l3421_74c0d8045e_29
                                    value_45 = -(value_44)
                                    value_43 = value_45
                                else:
                                    value_46 = local_t2p_l3421_74c0d8045e_29
                                    value_43 = value_46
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
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l3419_d000d2b686_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                value_49 = value_48 == 8
                if value_49:
                    try:
                        value_50 = local_t2p_l3419_d000d2b686_0.get()
                        if value_50.tag != 8:
                            raise PortableFault(1, None)
                        value_51 = value_50._read(0)
                        value_52 = len(value_51)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        value_54 = float(value_53)
                        return value_54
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
                value_55 = local_t2p_l3419_d000d2b686_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._read_tag_722c8d56560652(value_55, _roots.operands[-1])
                value_57 = value_56 == 5
                if value_57:
                    try:
                        value_58 = local_t2p_l3419_d000d2b686_0.get()
                        if value_58.tag != 5:
                            raise PortableFault(1, None)
                        value_59 = value_58._read(0)
                        value_60 = len(value_59)
                        value_61 = int(value_60) & ((1 << 64) - 1)
                        value_62 = float(value_61)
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
                value_63 = local_t2p_l3419_d000d2b686_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l3420_a864d23461_1.get()
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, value_65, value_67)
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

_linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898 = False
def fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, local_t2p_l3422_775086789b_0, local_t2p_l3423_845dd0b560_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898"
    global _linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898 = True
    with state._heap.frame(state, (local_t2p_l3422_775086789b_0, local_t2p_l3423_845dd0b560_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _key_comparison.entry_index(local_t2p_l3422_775086789b_0, local_t2p_l3423_845dd0b560_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3422_775086789b_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                local_t2p_l3424_d24daca6a5_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3424_d24daca6a5_9
                value_12 = value_11 < 8.0
                if value_12:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l3425_330ce8f53c_12 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_14 = local_t2p_l3425_330ce8f53c_12
                                    value_15 = local_t2p_l3424_d24daca6a5_9
                                    value_16 = value_14 < value_15
                                    value_17 = value_16
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_17:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l3422_775086789b_0.get()
                                        _stmt_stack[-1].append(value_18)
                                        if value_18 is None:
                                            raise PortableFault(1, None)
                                        value_19 = value_18.get()
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                                        _stmt_stack[-1].append(value_20)
                                        if value_20 is None:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.get()
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = local_t2p_l3425_330ce8f53c_12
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
                                        value_26 = value_25
                                        if value_25:
                                            value_27 = local_t2p_l3422_775086789b_0.get()
                                            _stmt_stack[-1].append(value_27)
                                            if value_27 is None:
                                                raise PortableFault(1, None)
                                            value_28 = value_27.get()
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                            _stmt_stack[-1].append(value_29)
                                            if value_29 is None:
                                                raise PortableFault(1, None)
                                            value_30 = value_29.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = local_t2p_l3425_330ce8f53c_12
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
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _storage._copy_722c8d56560652(value_34, False)
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = _Cell(value_35)
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = local_t2p_l3423_845dd0b560_1.get()
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = _Cell(value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, value_36, value_39)
                                            value_26 = value_40
                                        if value_26:
                                            def value_41():
                                                nonlocal local_t2p_l3424_d24daca6a5_9, local_t2p_l3425_330ce8f53c_12
                                                with _roots.heap.statement_context:
                                                    value_42 = local_t2p_l3425_330ce8f53c_12
                                                    return (value_42,)
                                            _forwarded = value_41()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_43 = local_t2p_l3425_330ce8f53c_12
                                        value_44 = value_43 + 1.0
                                        local_t2p_l3425_330ce8f53c_12 = value_44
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
                        value_45 = -(1.0)
                        return value_45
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
                value_46 = local_t2p_l3422_775086789b_0.get()
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                value_49 = _storage._copy_f50207fca4beaf(value_48, False)
                local_t2p_l3426_51c0f60b32_49 = _roots.bind(_Cell(value_49))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_51 = local_t2p_l3426_51c0f60b32_49.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._read_tag_f50207fca4beaf(value_51, _roots.operands[-1])
                value_53 = value_52 == 0
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l3424_d24daca6a5_9
                    value_56 = local_t2p_l3426_51c0f60b32_49.get()
                    _stmt_stack[-1].append(value_56)
                    if value_56.tag != 1:
                        raise PortableFault(1, None)
                    value_57 = value_56._read(0)
                    _stmt_stack[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = len(value_58.cells)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    value_61 = float(value_60)
                    value_62 = value_61 * 2.0
                    value_63 = value_55 > value_62
                    value_54 = value_63
                if value_54:
                    with _roots.heap.scope_context:
                        try:
                            local_t2p_l3427_fa9da9f98b_63 = 16.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_65 = local_t2p_l3427_fa9da9f98b_63
                                    value_66 = local_t2p_l3424_d24daca6a5_9
                                    value_67 = value_65 < value_66
                                    value_68 = value_67
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_68:
                                    break
                                try:
                                    try:
                                        value_69 = local_t2p_l3427_fa9da9f98b_63
                                        value_70 = value_69 * 2.0
                                        local_t2p_l3427_fa9da9f98b_63 = value_70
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
                            with _roots.heap.scope_context:
                                try:
                                    value_71 = _Vector([], 0)
                                    local_t2p_l3428_2a1a751935_71 = _roots.bind(_Cell(value_71))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = _roots.keep(local_t2p_l3428_2a1a751935_71)
                                value_74 = value_73
                            local_t2p_l3429_63710d4066_74 = _roots.bind(_Cell(value_74))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3430_8832e9f036_75 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_77 = local_t2p_l3430_8832e9f036_75
                                        value_78 = local_t2p_l3427_fa9da9f98b_63
                                        value_79 = value_77 < value_78
                                        value_80 = value_79
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_80:
                                        break
                                    try:
                                        def value_81():
                                            nonlocal local_t2p_l3424_d24daca6a5_9, local_t2p_l3427_fa9da9f98b_63, local_t2p_l3430_8832e9f036_75
                                            with _roots.heap.statement_context:
                                                value_82 = local_t2p_l3429_63710d4066_74.get()
                                                _stmt_stack[-1].append(value_82)
                                                if value_82 is None:
                                                    raise PortableFault(1, None)
                                                value_83 = value_82.get()
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = -(1.0)
                                                value_85 = value_83.capacity
                                                try:
                                                    value_83.cells.append(_Cell(value_84))
                                                    value_86 = len(value_83.cells)
                                                    value_83.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                                                    if value_83.capacity != value_85:
                                                        value_83.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_81()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_87():
                                            nonlocal local_t2p_l3424_d24daca6a5_9, local_t2p_l3427_fa9da9f98b_63, local_t2p_l3430_8832e9f036_75
                                            try:
                                                value_88 = local_t2p_l3430_8832e9f036_75
                                                value_89 = value_88 + 1.0
                                                local_t2p_l3430_8832e9f036_75 = value_89
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_87()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l3429_63710d4066_74.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = value_90
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = _Vector([], 0)
                                    local_t2p_l3431_7efa26e397_92 = _roots.bind(_Cell(value_92))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = _roots.keep(local_t2p_l3431_7efa26e397_92)
                                value_95 = value_94
                            value_96 = value_95
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_EntryIndex_14231____67a20cb5cd(1, (value_91, value_96,))
                            _stmt_stack[-1].append(value_97)
                            local_t2p_l3426_51c0f60b32_49.value = _storage._store_f50207fca4beaf(local_t2p_l3426_51c0f60b32_49.value, value_97)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_98 = None
                            try:
                                value_100 = local_t2p_l3422_775086789b_0.get()
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                value_99 = value_101
                            except PortableFault as value_102:
                                value_98 = value_102
                                value_99 = None
                            value_103 = local_t2p_l3426_51c0f60b32_49.get()
                            value_104 = _storage._copy_f50207fca4beaf(value_103, False)
                            if value_98 is not None:
                                raise value_98
                            value_99._cell(4).value = _storage._store_f50207fca4beaf(value_99._cell(4).value, value_104)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_105 = local_t2p_l3426_51c0f60b32_49.get()
                if value_105.tag != 1:
                    raise PortableFault(1, None)
                value_106 = value_105._read(0)
                local_t2p_l3432_b567047241_106 = value_106
                _roots.scopes[-1].append(local_t2p_l3432_b567047241_106)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_108 = local_t2p_l3426_51c0f60b32_49.get()
                if value_108.tag != 1:
                    raise PortableFault(1, None)
                value_109 = value_108._read(1)
                local_t2p_l3433_3dfeed0be0_109 = value_109
                _roots.scopes[-1].append(local_t2p_l3433_3dfeed0be0_109)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_111 = local_t2p_l3432_b567047241_106
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                value_113 = len(value_112.cells)
                value_114 = int(value_113) & ((1 << 64) - 1)
                value_115 = float(value_114)
                local_t2p_l3434_2dadb68442_115 = value_115
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_117 = local_t2p_l3433_3dfeed0be0_109
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117.get()
                    value_119 = len(value_118.cells)
                    value_120 = int(value_119) & ((1 << 64) - 1)
                    value_121 = float(value_120)
                    local_t2p_l3435_16ace346fe_121 = value_121
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_123 = local_t2p_l3435_16ace346fe_121
                            value_124 = local_t2p_l3424_d24daca6a5_9
                            value_125 = value_123 < value_124
                            value_126 = value_125
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_126:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l3422_775086789b_0.get()
                                _stmt_stack[-1].append(value_127)
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                _stmt_stack[-1].append(value_128)
                                value_129 = (value_128._fields[2].get() if value_128._addressed & (1 << 2) else value_128._fields[2])
                                _stmt_stack[-1].append(value_129)
                                if value_129 is None:
                                    raise PortableFault(1, None)
                                value_130 = value_129.get()
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l3435_16ace346fe_121
                                value_132 = value_131
                                if math.isnan(value_132):
                                    value_132 = 0
                                elif math.isinf(value_132):
                                    value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                else:
                                    value_132 = int(value_132)
                                value_133 = int(value_132) & ((1 << 64) - 1)
                                if value_133 < 0 or value_133 >= len(value_130.cells):
                                    raise PortableFault(1, None)
                                value_134 = value_130.cells[value_133].get()
                                if value_134:
                                    with _roots.heap.statement_context:
                                        value_135 = local_t2p_l3422_775086789b_0.get()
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
                                        value_139 = local_t2p_l3435_16ace346fe_121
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
                                        value_143 = _storage._copy_722c8d56560652(value_142, False)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l3434_2dadb68442_115
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6(state, value_144, value_146)
                                        value_148 = local_t2p_l3434_2dadb68442_115
                                        if value_148 == 0.0:
                                            value_149 = float('nan')
                                        else:
                                            try:
                                                value_149 = math.fmod(value_147, value_148)
                                            except ValueError:
                                                value_149 = float('nan')
                                        local_t2p_l3436_7659c0dd3a_149 = value_149
                                    with _roots.heap.statement_context:
                                        value_151 = local_t2p_l3433_3dfeed0be0_109
                                        if value_151 is None:
                                            raise PortableFault(1, None)
                                        value_152 = value_151.get()
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = local_t2p_l3432_b567047241_106
                                        if value_153 is None:
                                            raise PortableFault(1, None)
                                        value_154 = value_153.get()
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = local_t2p_l3436_7659c0dd3a_149
                                        value_156 = value_155
                                        if math.isnan(value_156):
                                            value_156 = 0
                                        elif math.isinf(value_156):
                                            value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                        else:
                                            value_156 = int(value_156)
                                        value_157 = int(value_156) & ((1 << 64) - 1)
                                        if value_157 < 0 or value_157 >= len(value_154.cells):
                                            raise PortableFault(1, None)
                                        value_158 = value_154.cells[value_157].get()
                                        value_159 = value_152.capacity
                                        try:
                                            value_152.cells.append(_Cell(value_158))
                                            value_160 = len(value_152.cells)
                                            value_152.capacity = value_159 if value_160 <= value_159 else max(value_160, max(1, value_159 * 2))
                                            if value_152.capacity != value_159:
                                                value_152.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_161 = None
                                        try:
                                            value_163 = local_t2p_l3432_b567047241_106
                                            if value_163 is None:
                                                raise PortableFault(1, None)
                                            value_164 = value_163.get()
                                            value_162 = value_164
                                        except PortableFault as value_165:
                                            value_161 = value_165
                                            value_162 = None
                                        value_166 = local_t2p_l3436_7659c0dd3a_149
                                        value_167 = value_166
                                        if math.isnan(value_167):
                                            value_167 = 0
                                        elif math.isinf(value_167):
                                            value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                                        else:
                                            value_167 = int(value_167)
                                        value_168 = int(value_167) & ((1 << 64) - 1)
                                        value_169 = local_t2p_l3435_16ace346fe_121
                                        if value_161 is not None:
                                            raise value_161
                                        if value_168 < 0 or value_168 >= len(value_162.cells):
                                            raise PortableFault(1, None)
                                        value_162.cells[value_168].value = value_169
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_170 = local_t2p_l3433_3dfeed0be0_109
                                        if value_170 is None:
                                            raise PortableFault(1, None)
                                        value_171 = value_170.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = -(1.0)
                                        value_173 = value_171.capacity
                                        try:
                                            value_171.cells.append(_Cell(value_172))
                                            value_174 = len(value_171.cells)
                                            value_171.capacity = value_173 if value_174 <= value_173 else max(value_174, max(1, value_173 * 2))
                                            if value_171.capacity != value_173:
                                                value_171.owner = object()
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
                                value_175 = local_t2p_l3435_16ace346fe_121
                                value_176 = value_175 + 1.0
                                local_t2p_l3435_16ace346fe_121 = value_176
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
                value_177 = local_t2p_l3423_845dd0b560_1.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _storage._copy_722c8d56560652(value_177, False)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = local_t2p_l3434_2dadb68442_115
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = fn_t2p_rt_core_ts_entryHash_304121____4b06298fb6(state, value_179, value_181)
                value_183 = local_t2p_l3434_2dadb68442_115
                if value_183 == 0.0:
                    value_184 = float('nan')
                else:
                    try:
                        value_184 = math.fmod(value_182, value_183)
                    except ValueError:
                        value_184 = float('nan')
                local_t2p_l3437_6e9effaa11_184 = value_184
            except (_Return, _Thrown) as _stmt_error:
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
                value_186 = local_t2p_l3432_b567047241_106
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186.get()
                value_188 = local_t2p_l3437_6e9effaa11_184
                value_189 = value_188
                if math.isnan(value_189):
                    value_189 = 0
                elif math.isinf(value_189):
                    value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                else:
                    value_189 = int(value_189)
                value_190 = int(value_189) & ((1 << 64) - 1)
                if value_190 < 0 or value_190 >= len(value_187.cells):
                    raise PortableFault(1, None)
                value_191 = value_187.cells[value_190].get()
                local_t2p_l3438_7e72767801_191 = value_191
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_193 = local_t2p_l3438_7e72767801_191
                        value_194 = value_193 >= 0.0
                        value_195 = value_194
                        if value_194:
                            value_196 = local_t2p_l3422_775086789b_0.get()
                            if value_196 is None:
                                raise PortableFault(1, None)
                            value_197 = value_196.get()
                            value_198 = (value_197._fields[2].get() if value_197._addressed & (1 << 2) else value_197._fields[2])
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            value_200 = local_t2p_l3438_7e72767801_191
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
                            value_204 = not (value_203)
                            value_195 = value_204
                        value_205 = value_195
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_205:
                        break
                    try:
                        try:
                            value_206 = local_t2p_l3433_3dfeed0be0_109
                            if value_206 is None:
                                raise PortableFault(1, None)
                            value_207 = value_206.get()
                            value_208 = local_t2p_l3438_7e72767801_191
                            value_209 = value_208
                            if math.isnan(value_209):
                                value_209 = 0
                            elif math.isinf(value_209):
                                value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                            else:
                                value_209 = int(value_209)
                            value_210 = int(value_209) & ((1 << 64) - 1)
                            if value_210 < 0 or value_210 >= len(value_207.cells):
                                raise PortableFault(1, None)
                            value_211 = value_207.cells[value_210].get()
                            local_t2p_l3438_7e72767801_191 = value_211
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
                value_212 = None
                try:
                    value_214 = local_t2p_l3432_b567047241_106
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214.get()
                    value_213 = value_215
                except PortableFault as value_216:
                    value_212 = value_216
                    value_213 = None
                value_217 = local_t2p_l3437_6e9effaa11_184
                value_218 = value_217
                if math.isnan(value_218):
                    value_218 = 0
                elif math.isinf(value_218):
                    value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
                else:
                    value_218 = int(value_218)
                value_219 = int(value_218) & ((1 << 64) - 1)
                value_220 = local_t2p_l3438_7e72767801_191
                if value_212 is not None:
                    raise value_212
                if value_219 < 0 or value_219 >= len(value_213.cells):
                    raise PortableFault(1, None)
                value_213.cells[value_219].value = value_220
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_221 = local_t2p_l3438_7e72767801_191
                        value_222 = value_221 >= 0.0
                        value_223 = value_222
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_223:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_224 = local_t2p_l3422_775086789b_0.get()
                            _stmt_stack[-1].append(value_224)
                            if value_224 is None:
                                raise PortableFault(1, None)
                            value_225 = value_224.get()
                            _stmt_stack[-1].append(value_225)
                            value_226 = (value_225._fields[2].get() if value_225._addressed & (1 << 2) else value_225._fields[2])
                            _stmt_stack[-1].append(value_226)
                            if value_226 is None:
                                raise PortableFault(1, None)
                            value_227 = value_226.get()
                            _stmt_stack[-1].append(value_227)
                            value_228 = local_t2p_l3438_7e72767801_191
                            value_229 = value_228
                            if math.isnan(value_229):
                                value_229 = 0
                            elif math.isinf(value_229):
                                value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                            else:
                                value_229 = int(value_229)
                            value_230 = int(value_229) & ((1 << 64) - 1)
                            if value_230 < 0 or value_230 >= len(value_227.cells):
                                raise PortableFault(1, None)
                            value_231 = value_227.cells[value_230].get()
                            value_232 = value_231
                            if value_231:
                                value_233 = local_t2p_l3422_775086789b_0.get()
                                _stmt_stack[-1].append(value_233)
                                if value_233 is None:
                                    raise PortableFault(1, None)
                                value_234 = value_233.get()
                                _stmt_stack[-1].append(value_234)
                                value_235 = (value_234._fields[0].get() if value_234._addressed & (1 << 0) else value_234._fields[0])
                                _stmt_stack[-1].append(value_235)
                                if value_235 is None:
                                    raise PortableFault(1, None)
                                value_236 = value_235.get()
                                _stmt_stack[-1].append(value_236)
                                value_237 = local_t2p_l3438_7e72767801_191
                                value_238 = value_237
                                if math.isnan(value_238):
                                    value_238 = 0
                                elif math.isinf(value_238):
                                    value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                                else:
                                    value_238 = int(value_238)
                                value_239 = int(value_238) & ((1 << 64) - 1)
                                if value_239 < 0 or value_239 >= len(value_236.cells):
                                    raise PortableFault(1, None)
                                value_240 = value_236.cells[value_239].get()
                                _stmt_stack[-1].append(value_240)
                                value_241 = _storage._copy_722c8d56560652(value_240, False)
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                value_243 = local_t2p_l3423_845dd0b560_1.get()
                                _stmt_stack[-1].append(value_243)
                                value_244 = _storage._copy_722c8d56560652(value_243, False)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSameValueZero_138191____f12b4ce178(state, value_242, value_245)
                                value_232 = value_246
                            if value_232:
                                try:
                                    value_247 = local_t2p_l3438_7e72767801_191
                                    return value_247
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
                            value_248 = local_t2p_l3433_3dfeed0be0_109
                            if value_248 is None:
                                raise PortableFault(1, None)
                            value_249 = value_248.get()
                            value_250 = local_t2p_l3438_7e72767801_191
                            value_251 = value_250
                            if math.isnan(value_251):
                                value_251 = 0
                            elif math.isinf(value_251):
                                value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                            else:
                                value_251 = int(value_251)
                            value_252 = int(value_251) & ((1 << 64) - 1)
                            if value_252 < 0 or value_252 >= len(value_249.cells):
                                raise PortableFault(1, None)
                            value_253 = value_249.cells[value_252].get()
                            local_t2p_l3438_7e72767801_191 = value_253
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
                value_254 = -(1.0)
                return value_254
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

_linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca = False
def fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, local_t2p_l3446_624f51f0cd_0, local_t2p_l3447_fb377e4c0a_1, local_t2p_l3448_6dc95846fa_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca"
    global _linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca = True
    with state._heap.frame(state, (local_t2p_l3446_624f51f0cd_0, local_t2p_l3447_fb377e4c0a_1, local_t2p_l3448_6dc95846fa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3446_624f51f0cd_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3447_fb377e4c0a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_5, value_8)
                local_t2p_l3449_c758abe69d_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3449_c758abe69d_9
                value_12 = value_11 >= 0.0
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l3446_624f51f0cd_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_14 = value_18
                        except PortableFault as value_19:
                            value_13 = value_19
                            value_14 = None
                        value_20 = local_t2p_l3449_c758abe69d_9
                        value_21 = value_20
                        if math.isnan(value_21):
                            value_21 = 0
                        elif math.isinf(value_21):
                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                        else:
                            value_21 = int(value_21)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        value_23 = local_t2p_l3448_6dc95846fa_2.get()
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        if value_13 is not None:
                            raise value_13
                        if value_22 < 0 or value_22 >= len(value_14.cells):
                            raise PortableFault(1, None)
                        value_14.cells[value_22].value = _storage._store_722c8d56560652(value_14.cells[value_22].value, value_24)
                    finally:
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
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l3446_624f51f0cd_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3447_fb377e4c0a_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5(state, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_32))
                    value_34 = len(value_28.cells)
                    value_28.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                    if value_28.capacity != value_33:
                        value_28.owner = object()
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
                value_35 = local_t2p_l3446_624f51f0cd_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3448_6dc95846fa_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = value_38.capacity
                try:
                    value_38.cells.append(_Cell(value_40))
                    value_42 = len(value_38.cells)
                    value_38.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                    if value_38.capacity != value_41:
                        value_38.owner = object()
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
                value_43 = local_t2p_l3446_624f51f0cd_0.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = value_46.capacity
                try:
                    value_46.cells.append(_Cell(True))
                    value_48 = len(value_46.cells)
                    value_46.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                    if value_46.capacity != value_47:
                        value_46.owner = object()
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
                value_49 = None
                try:
                    value_51 = local_t2p_l3446_624f51f0cd_0.get()
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l3446_624f51f0cd_0.get()
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                value_57 = value_56 + 1.0
                if value_49 is not None:
                    raise value_49
                value_50._cell(3).value = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74 = False
def fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74(state, local_t2p_l3468_40c44088df_0, local_t2p_l3469_9b2211ab75_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameDelete_2f9448dd74 = True
    with state._heap.frame(state, (local_t2p_l3468_40c44088df_0, local_t2p_l3469_9b2211ab75_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3468_40c44088df_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3468_40c44088df_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l3469_9b2211ab75_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, value_10, value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c = False
def fn_t2p_rt_core_ts_mapSet_310069____49b31b456c(state, local_t2p_l3480_6338e68385_0, local_t2p_l3481_3b3fd71662_1):
    "Generated function: fn_t2p_rt_core_ts_mapSet_310069____49b31b456c"
    global _linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_mapSet_310069____49b31b456c = True
    with state._heap.frame(state, (local_t2p_l3480_6338e68385_0, local_t2p_l3481_3b3fd71662_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3480_6338e68385_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("set")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3481_3b3fd71662_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3481_3b3fd71662_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_8, value_13, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l3480_6338e68385_0.get()
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _roots.operands[0].append(value_21)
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

_linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676 = False
def fn_t2p_rt_core_ts_mapValues_311468____a350ade676(state, local_t2p_l3499_8388715c64_0, local_t2p_l3500_b6a3384e51_1):
    "Generated function: fn_t2p_rt_core_ts_mapValues_311468____a350ade676"
    global _linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676, unit_4d89f1d7a209, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapValues_311468____a350ade676 = True
    with state._heap.frame(state, (local_t2p_l3499_8388715c64_0, local_t2p_l3500_b6a3384e51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3499_8388715c64_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("values")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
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
                value_8 = local_t2p_l3499_8388715c64_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("map-values")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2768_5dbad4a4b1.get()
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

_linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c = False
def fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c(state):
    "Generated function: fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c"
    global _linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsMapClass_313033____60d4aea09c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Map")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mapConstruct_309401____9fb0db6424), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, value_4, value_7, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l3523_aace615779_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l3523_aace615779_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l3523_aace615779_10
                            value_13 = _storage._copy_722c8d56560652(value_12, False)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("prototype")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l3524_05413d4bbe_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l3524_05413d4bbe_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l3524_05413d4bbe_16
                            value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                            value_20 = value_19 == 7
                            if value_20:
                                try:
                                    value_21 = None
                                    try:
                                        value_23 = local_t2p_l3524_05413d4bbe_16
                                        if value_23.tag != 7:
                                            raise PortableFault(1, None)
                                        value_24 = value_23._read(0)
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_22 = value_25
                                    except PortableFault as value_26:
                                        value_21 = value_26
                                        value_22 = None
                                    if value_21 is not None:
                                        raise value_21
                                    value_22._cell(8).value = "Map"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l3524_05413d4bbe_16
                                    if value_27.tag != 7:
                                        raise PortableFault(1, None)
                                    value_28 = value_27._read(0)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("get")
                                    _stmt_stack[-1].append(value_30)
                                    def value_31():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapGet_309866____156d056575(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_31()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapGet_309866____156d056575, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapGet_309866____156d056575), (state, ))
                                    value_32 = _roots.keep(value_31())
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_29, value_30, value_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l3524_05413d4bbe_16
                                    if value_35.tag != 7:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("set")
                                    _stmt_stack[-1].append(value_38)
                                    def value_39():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_mapSet_310069____49b31b456c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_39()
                                        return _Function(fn_t2p_rt_core_ts_mapSet_310069____49b31b456c, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mapSet_310069____49b31b456c), (state, ))
                                    value_40 = _roots.keep(value_39())
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_37, value_38, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l3524_05413d4bbe_16
                                    if value_43.tag != 7:
                                        raise PortableFault(1, None)
                                    value_44 = value_43._read(0)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("has")
                                    _stmt_stack[-1].append(value_46)
                                    def value_47():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_47()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091), (state, ))
                                    value_48 = _roots.keep(value_47())
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_45, value_46, value_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l3524_05413d4bbe_16
                                    if value_51.tag != 7:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("delete")
                                    _stmt_stack[-1].append(value_54)
                                    def value_55():
                                        def invoke(argument0, argument1):
                                            return unit_232313f05355.fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_55()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_mapDelete_310365____6f30f956b9), (state, ))
                                    value_56 = _roots.keep(value_55())
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_53, value_54, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l3524_05413d4bbe_16
                                    if value_59.tag != 7:
                                        raise PortableFault(1, None)
                                    value_60 = value_59._read(0)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("clear")
                                    _stmt_stack[-1].append(value_62)
                                    def value_63():
                                        def invoke(argument0, argument1):
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClear_310522____291681afe0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_63()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClear_310522____291681afe0, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClear_310522____291681afe0), (state, ))
                                    value_64 = _roots.keep(value_63())
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_61, value_62, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l3524_05413d4bbe_16
                                    if value_67.tag != 7:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("forEach")
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_mapForEach_310782____a131563907(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mapForEach_310782____a131563907, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mapForEach_310782____a131563907), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_69, value_70, value_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l3524_05413d4bbe_16
                                    if value_75.tag != 7:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("keys")
                                    _stmt_stack[-1].append(value_78)
                                    def value_79():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_79()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapKeys_311316____5740f8e06f), (state, ))
                                    value_80 = _roots.keep(value_79())
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_77, value_78, value_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l3524_05413d4bbe_16
                                    if value_83.tag != 7:
                                        raise PortableFault(1, None)
                                    value_84 = value_83._read(0)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("values")
                                    _stmt_stack[-1].append(value_86)
                                    def value_87():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_mapValues_311468____a350ade676(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_87()
                                        return _Function(fn_t2p_rt_core_ts_mapValues_311468____a350ade676, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mapValues_311468____a350ade676), (state, ))
                                    value_88 = _roots.keep(value_87())
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_85, value_86, value_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l3524_05413d4bbe_16
                                    if value_91.tag != 7:
                                        raise PortableFault(1, None)
                                    value_92 = value_91._read(0)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("entries")
                                    _stmt_stack[-1].append(value_94)
                                    def value_95():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapEntries_311626____858903f545(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_95()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapEntries_311626____858903f545, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_mapEntries_311626____858903f545), (state, ))
                                    value_96 = _roots.keep(value_95())
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_93, value_94, value_97)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l3524_05413d4bbe_16
                                    if value_99.tag != 7:
                                        raise PortableFault(1, None)
                                    value_100 = value_99._read(0)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("size")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("get size")
                                    _stmt_stack[-1].append(value_103)
                                    def value_104():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_104()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3), (state, ))
                                    value_105 = _roots.keep(value_104())
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_103, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(False)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_101, value_102, value_108, value_110, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l3524_05413d4bbe_16
                                    if value_113.tag != 7:
                                        raise PortableFault(1, None)
                                    value_114 = value_113._read(0)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell("iterator")
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l3524_05413d4bbe_16
                                    value_120 = _storage._copy_722c8d56560652(value_119, False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("entries")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(True)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(True)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_115, value_118, value_124, value_125, value_126, value_127)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_129 = local_t2p_l3524_05413d4bbe_16
                                    if value_129.tag != 7:
                                        raise PortableFault(1, None)
                                    value_130 = value_129._read(0)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("Map.prototype")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_131, value_132)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_134 = local_t2p_l3523_aace615779_10
                            value_135 = _storage._read_tag_722c8d56560652(value_134, _roots.operands[-1])
                            value_136 = value_135 == 7
                            if value_136:
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l3523_aace615779_10
                                    if value_137.tag != 7:
                                        raise PortableFault(1, None)
                                    value_138 = value_137._read(0)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("Map")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_139, value_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l3523_aace615779_10
                                    value_143 = _storage._copy_722c8d56560652(value_142, False)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_b4e6ccf717(state, value_144)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_146 = local_t2p_l3523_aace615779_10
                            value_147 = _storage._copy_722c8d56560652(value_146, False)
                            state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.value, value_147)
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
                value_148 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23.get()
                value_149 = _storage._copy_722c8d56560652(value_148, False)
                _roots.operands[0].append(value_149)
                return value_149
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

_linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac = False
def fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, local_t2p_l3568_9929d6fc6f_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac"
    global _linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac = True
    with state._heap.frame(state, (local_t2p_l3568_9929d6fc6f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3568_9929d6fc6f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l3568_9929d6fc6f_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l3569_ec4e60a7e1_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l3569_ec4e60a7e1_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l3569_ec4e60a7e1_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 28
                            if value_13:
                                with _roots.heap.scope_context:
                                    try:
                                        value_14 = local_t2p_l3569_ec4e60a7e1_9
                                        if value_14.tag != 28:
                                            raise PortableFault(1, None)
                                        value_15 = value_14._read(0)
                                        local_t2p_l3570_2af2e6821a_15 = _roots.bind(_Cell(value_15))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_17 = local_t2p_l3570_2af2e6821a_15.get()
                                                if value_17 is None:
                                                    raise PortableFault(1, None)
                                                value_18 = value_17.get()
                                                value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                                                value_20 = local_t2p_l3570_2af2e6821a_15.get()
                                                if value_20 is None:
                                                    raise PortableFault(1, None)
                                                value_21 = value_20.get()
                                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                                if value_22 is None:
                                                    raise PortableFault(1, None)
                                                value_23 = value_22.get()
                                                value_24 = len(value_23.cells)
                                                value_25 = int(value_24) & ((1 << 64) - 1)
                                                value_26 = float(value_25)
                                                value_27 = value_19 < value_26
                                                value_28 = value_27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_28:
                                                break
                                            try:
                                                def value_29():
                                                    try:
                                                        value_30 = local_t2p_l3570_2af2e6821a_15.get()
                                                        if value_30 is None:
                                                            raise PortableFault(1, None)
                                                        value_31 = value_30.get()
                                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                                        if value_32 is None:
                                                            raise PortableFault(1, None)
                                                        value_33 = value_32.get()
                                                        value_34 = local_t2p_l3570_2af2e6821a_15.get()
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_35 = value_34.get()
                                                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                                        value_37 = value_36
                                                        if math.isnan(value_37):
                                                            value_37 = 0
                                                        elif math.isinf(value_37):
                                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                                        else:
                                                            value_37 = int(value_37)
                                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                                        if value_38 < 0 or value_38 >= len(value_33.cells):
                                                            raise PortableFault(1, None)
                                                        value_39 = value_33.cells[value_38].get()
                                                        local_t2p_l3571_8576c99ce4_39 = value_39
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_41 = None
                                                        try:
                                                            value_43 = local_t2p_l3570_2af2e6821a_15.get()
                                                            if value_43 is None:
                                                                raise PortableFault(1, None)
                                                            value_44 = value_43.get()
                                                            value_42 = value_44
                                                        except PortableFault as value_45:
                                                            value_41 = value_45
                                                            value_42 = None
                                                        value_46 = local_t2p_l3570_2af2e6821a_15.get()
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                                        value_49 = value_48 + 1.0
                                                        if value_41 is not None:
                                                            raise value_41
                                                        value_42._cell(2).value = value_49
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l3570_2af2e6821a_15.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        if value_50 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_50.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = _Cell(value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = local_t2p_l3571_8576c99ce4_39
                                                        value_56 = _Cell(value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_enumerationPresent_319166_dab7364ea7(state, value_54, value_56)
                                                        if value_57:
                                                            with _roots.heap.statement_context:
                                                                value_58 = None
                                                                try:
                                                                    value_60 = local_t2p_l3570_2af2e6821a_15.get()
                                                                    _stmt_stack[-1].append(value_60)
                                                                    if value_60 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_61 = value_60.get()
                                                                    _stmt_stack[-1].append(value_61)
                                                                    value_59 = value_61
                                                                except PortableFault as value_62:
                                                                    value_58 = value_62
                                                                    value_59 = None
                                                                value_63 = local_t2p_l3571_8576c99ce4_39
                                                                value_64 = value_63
                                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                                _stmt_stack[-1].append(value_65)
                                                                state._heap.poll()
                                                                if value_58 is not None:
                                                                    raise value_58
                                                                value_59._cell(3).value = _storage._store_722c8d56560652(value_59._cell(3).value, value_65)
                                                            with _roots.heap.statement_context:
                                                                raise _Return(True)
                                                        else:
                                                            pass
                                                value_29()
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
                                        value_66 = None
                                        try:
                                            value_68 = local_t2p_l3570_2af2e6821a_15.get()
                                            _stmt_stack[-1].append(value_68)
                                            if value_68 is None:
                                                raise PortableFault(1, None)
                                            value_69 = value_68.get()
                                            _stmt_stack[-1].append(value_69)
                                            value_67 = value_69
                                        except PortableFault as value_70:
                                            value_66 = value_70
                                            value_67 = None
                                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_71)
                                        state._heap.poll()
                                        if value_66 is not None:
                                            raise value_66
                                        value_67._cell(3).value = _storage._store_722c8d56560652(value_67._cell(3).value, value_71)
                                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_72 = _Cell("t2p: invalid private for-in state")
                _stmt_stack[-1].append(value_72)
                value_73 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_72)
                _stmt_stack[-1].append(value_73)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b = False
def fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b(state, local_t2p_l3742_3b1f60c196_0, local_t2p_l3743_f95a2ebc6f_1, local_t2p_l3744_d36a152cdc_2):
    "Generated function: fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b"
    global _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__970d1ea81b = True
    with state._heap.frame(state, (local_t2p_l3742_3b1f60c196_0, local_t2p_l3743_f95a2ebc6f_1, local_t2p_l3744_d36a152cdc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3742_3b1f60c196_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                    value_10 = value_9 != 7
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: missing normalized property definition")
                        _stmt_stack[-1].append(value_11)
                        value_12 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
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
                value_13 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("enumerable")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_15, value_16)
                local_t2p_l3745_742bdf7deb_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3745_742bdf7deb_17
                if value_19:
                    value_21 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26)
                    value_20 = value_27
                else:
                    value_20 = False
                local_t2p_l3746_72f22738e9_27 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("configurable")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_31, value_32)
                local_t2p_l3747_6cc147f393_33 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l3747_6cc147f393_33
                if value_35:
                    value_37 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell("configurable")
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42)
                    value_36 = value_43
                else:
                    value_36 = False
                local_t2p_l3748_2ca975e932_43 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_722c8d56560652(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("value")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_47, value_48)
                local_t2p_l3749_ddf729d1cf_49 = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l3749_ddf729d1cf_49
                if value_51:
                    value_53 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_53)
                    value_54 = _storage._copy_722c8d56560652(value_53, False)
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = _Cell("value")
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_52 = value_57
                else:
                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_58)
                    value_52 = value_58
                local_t2p_l3750_ca245db5a2_58 = value_52
                _roots.scopes[-1].append(local_t2p_l3750_ca245db5a2_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("writable")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_62, value_63)
                local_t2p_l3751_d7472ef9a3_64 = value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l3751_d7472ef9a3_64
                if value_66:
                    value_68 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _storage._copy_722c8d56560652(value_68, False)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell("writable")
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73)
                    value_67 = value_74
                else:
                    value_67 = False
                local_t2p_l3752_44b396f017_74 = value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _storage._copy_722c8d56560652(value_76, False)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("get")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_78, value_79)
                local_t2p_l3753_73125dc865_80 = value_80
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l3753_73125dc865_80
                if value_82:
                    value_84 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_84)
                    value_85 = _storage._copy_722c8d56560652(value_84, False)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell("get")
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_83 = value_88
                else:
                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_89)
                    value_83 = value_89
                local_t2p_l3754_1cc061d93d_89 = value_83
                _roots.scopes[-1].append(local_t2p_l3754_1cc061d93d_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l3753_73125dc865_80
                value_92 = value_91
                if value_91:
                    value_93 = local_t2p_l3754_1cc061d93d_89
                    value_94 = _storage._read_tag_722c8d56560652(value_93, _roots.operands[-1])
                    value_95 = value_94 != 0
                    value_92 = value_95
                value_96 = value_92
                if value_92:
                    value_97 = local_t2p_l3754_1cc061d93d_89
                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                    _stmt_stack[-1].append(value_98)
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_99)
                    value_101 = not (value_100)
                    value_96 = value_101
                if value_96:
                    _stmt_stack.append([])
                    try:
                        value_102 = _Cell("Getter must be a function")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_102)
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
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _storage._copy_722c8d56560652(value_104, False)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("set")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_106, value_107)
                local_t2p_l3755_eeeb5850e9_108 = value_108
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l3755_eeeb5850e9_108
                if value_110:
                    value_112 = local_t2p_l3744_d36a152cdc_2.get()
                    _stmt_stack[-1].append(value_112)
                    value_113 = _storage._copy_722c8d56560652(value_112, False)
                    _stmt_stack[-1].append(value_113)
                    value_114 = _Cell(value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = _Cell("set")
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_111 = value_116
                else:
                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_117)
                    value_111 = value_117
                local_t2p_l3756_84c7eec08c_117 = value_111
                _roots.scopes[-1].append(local_t2p_l3756_84c7eec08c_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l3755_eeeb5850e9_108
                value_120 = value_119
                if value_119:
                    value_121 = local_t2p_l3756_84c7eec08c_117
                    value_122 = _storage._read_tag_722c8d56560652(value_121, _roots.operands[-1])
                    value_123 = value_122 != 0
                    value_120 = value_123
                value_124 = value_120
                if value_120:
                    value_125 = local_t2p_l3756_84c7eec08c_117
                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                    _stmt_stack[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_127)
                    value_129 = not (value_128)
                    value_124 = value_129
                if value_124:
                    _stmt_stack.append([])
                    try:
                        value_130 = _Cell("Setter must be a function")
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_130)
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
            try:
                value_132 = local_t2p_l3753_73125dc865_80
                value_133 = value_132
                if not value_132:
                    value_134 = local_t2p_l3755_eeeb5850e9_108
                    value_133 = value_134
                local_t2p_l3757_2a1483c944_134 = value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_136 = local_t2p_l3749_ddf729d1cf_49
                value_137 = value_136
                if not value_136:
                    value_138 = local_t2p_l3751_d7472ef9a3_64
                    value_137 = value_138
                local_t2p_l3758_ab56c9a8a7_138 = value_137
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l3757_2a1483c944_134
                value_141 = value_140
                if value_140:
                    value_142 = local_t2p_l3758_ab56c9a8a7_138
                    value_141 = value_142
                if value_141:
                    _stmt_stack.append([])
                    try:
                        value_143 = _Cell("Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>")
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_143)
                        _stmt_stack[-1].append(value_144)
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
                value_145 = local_t2p_l3742_3b1f60c196_0.get()
                if value_145.tag != 7:
                    raise PortableFault(1, None)
                value_146 = value_145._read(0)
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146.get()
                value_148 = (value_147._fields[6].get() if value_147._addressed & (1 << 6) else value_147._fields[6])
                value_149 = _storage._copy_bd2038ed2e069f(value_148, False)
                local_t2p_l3759_f5007a57a2_149 = value_149
                _roots.scopes[-1].append(local_t2p_l3759_f5007a57a2_149)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l3759_f5007a57a2_149
                value_152 = _storage._read_tag_bd2038ed2e069f(value_151, _roots.operands[-1])
                value_153 = value_152 == 1
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l3742_3b1f60c196_0.get()
                        _stmt_stack[-1].append(value_154)
                        value_155 = _storage._copy_722c8d56560652(value_154, False)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = _storage._copy_722c8d56560652(value_157, False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l3744_d36a152cdc_2.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _storage._copy_722c8d56560652(value_160, False)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(True)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, value_156, value_159, value_162, value_163)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_165 = local_t2p_l3742_3b1f60c196_0.get()
                        value_166 = _storage._copy_722c8d56560652(value_165, False)
                        _roots.operands[0].append(value_166)
                        return value_166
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
                value_167 = local_t2p_l3759_f5007a57a2_149
                value_168 = _storage._read_tag_bd2038ed2e069f(value_167, _roots.operands[-1])
                value_169 = value_168 == 36
                value_170 = value_169
                if value_169:
                    value_171 = local_t2p_l3743_f95a2ebc6f_1.get()
                    _stmt_stack[-1].append(value_171)
                    value_172 = _storage._read_tag_722c8d56560652(value_171, _roots.operands[-1])
                    value_173 = value_172 == 4
                    value_170 = value_173
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l3757_2a1483c944_134
                        value_175 = value_174
                        if not value_174:
                            value_176 = local_t2p_l3749_ddf729d1cf_49
                            value_177 = not (value_176)
                            value_175 = value_177
                        if value_175:
                            _stmt_stack.append([])
                            try:
                                value_178 = _Cell("t2p: Window named-property descriptor needs its document protocol")
                                _stmt_stack[-1].append(value_178)
                                value_179 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_178)
                                _stmt_stack[-1].append(value_179)
                                _roots.operands[0].append(value_179)
                                return value_179
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_180 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_180)
                        if value_180.tag != 4:
                            raise PortableFault(1, None)
                        value_181 = value_180._read(0)
                        value_182 = "Failed to set a named property '" + value_181
                        value_183 = value_182 + "' on 'WindowProperties': Named property setter is not supported."
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_184)
                        _stmt_stack[-1].append(value_185)
                        _roots.operands[0].append(value_185)
                        return value_185
                    except (_Return, _Thrown) as _stmt_error:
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
                value_186 = local_t2p_l3759_f5007a57a2_149
                value_187 = _storage._read_tag_bd2038ed2e069f(value_186, _roots.operands[-1])
                value_188 = value_187 == 16
                if value_188:
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l3759_f5007a57a2_149
                        if value_189.tag != 16:
                            raise PortableFault(1, None)
                        value_190 = value_189._read(4)
                        _stmt_stack[-1].append(value_190)
                        value_191 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_191)
                        value_192 = _storage._copy_722c8d56560652(value_191, False)
                        _stmt_stack[-1].append(value_192)
                        value_193 = local_t2p_l3750_ca245db5a2_58
                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                        _stmt_stack[-1].append(value_194)
                        value_195 = local_t2p_l3749_ddf729d1cf_49
                        value_196 = value_195
                        if value_195:
                            value_197 = local_t2p_l3752_44b396f017_74
                            value_196 = value_197
                        value_198 = value_196
                        if value_196:
                            value_199 = local_t2p_l3746_72f22738e9_27
                            value_198 = value_199
                        value_200 = value_198
                        if value_198:
                            value_201 = local_t2p_l3748_2ca975e932_43
                            value_200 = value_201
                        value_202 = local_t2p_l3757_2a1483c944_134
                        if value_190 is None:
                            raise PortableFault(1, None)
                        value_203 = value_190.invoke(value_192, value_194, value_200, value_202)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_204 = local_t2p_l3742_3b1f60c196_0.get()
                        value_205 = _storage._copy_722c8d56560652(value_204, False)
                        _roots.operands[0].append(value_205)
                        return value_205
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
                value_206 = local_t2p_l3759_f5007a57a2_149
                value_207 = _storage._read_tag_bd2038ed2e069f(value_206, _roots.operands[-1])
                value_208 = value_207 == 33
                value_209 = value_208
                if value_208:
                    value_210 = local_t2p_l3759_f5007a57a2_149
                    if value_210.tag != 33:
                        raise PortableFault(1, None)
                    value_211 = value_210._read(0)
                    _stmt_stack[-1].append(value_211)
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = local_t2p_l3743_f95a2ebc6f_1.get()
                    _stmt_stack[-1].append(value_213)
                    value_214 = _storage._copy_722c8d56560652(value_213, False)
                    _stmt_stack[-1].append(value_214)
                    value_215 = _Cell(value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_212, value_215)
                    value_217 = -(2.0)
                    value_218 = value_216 != value_217
                    value_209 = value_218
                if value_209:
                    _stmt_stack.append([])
                    try:
                        value_219 = _Cell("t2p: defining a byte view element is not translated yet")
                        _stmt_stack[-1].append(value_219)
                        value_220 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_219)
                        _stmt_stack[-1].append(value_220)
                        _roots.operands[0].append(value_220)
                        return value_220
                    except (_Return, _Thrown) as _stmt_error:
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
                value_221 = local_t2p_l3759_f5007a57a2_149
                value_222 = _storage._read_tag_bd2038ed2e069f(value_221, _roots.operands[-1])
                value_223 = value_222 == 30
                value_224 = value_223
                if value_223:
                    value_225 = local_t2p_l3743_f95a2ebc6f_1.get()
                    _stmt_stack[-1].append(value_225)
                    value_226 = _storage._read_tag_722c8d56560652(value_225, _roots.operands[-1])
                    value_227 = value_226 == 4
                    value_224 = value_227
                if value_224:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_228 = local_t2p_l3759_f5007a57a2_149
                            if value_228.tag != 30:
                                raise PortableFault(1, None)
                            value_229 = value_228._read(1)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l3743_f95a2ebc6f_1.get()
                            _stmt_stack[-1].append(value_231)
                            if value_231.tag != 4:
                                raise PortableFault(1, None)
                            value_232 = value_231._read(0)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_230, value_233)
                            local_t2p_l3760_4c1e7364e8_234 = value_234
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_236 = local_t2p_l3760_4c1e7364e8_234
                            value_237 = value_236 < 0.0
                            if value_237:
                                _stmt_stack.append([])
                                try:
                                    value_238 = local_t2p_l3743_f95a2ebc6f_1.get()
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _storage._copy_722c8d56560652(value_238, False)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_240)
                                    value_242 = value_241 + ""
                                    value_243 = "Cannot redefine property: " + value_242
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_244)
                                    _stmt_stack[-1].append(value_245)
                                    _roots.operands[0].append(value_245)
                                    return value_245
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_246 = local_t2p_l3759_f5007a57a2_149
                            if value_246.tag != 30:
                                raise PortableFault(1, None)
                            value_247 = value_246._read(0)
                            _stmt_stack[-1].append(value_247)
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247.get()
                            _stmt_stack[-1].append(value_248)
                            value_249 = local_t2p_l3760_4c1e7364e8_234
                            value_250 = value_249
                            if math.isnan(value_250):
                                value_250 = 0
                            elif math.isinf(value_250):
                                value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                            else:
                                value_250 = int(value_250)
                            value_251 = int(value_250) & ((1 << 64) - 1)
                            if value_251 < 0 or value_251 >= len(value_248.cells):
                                raise PortableFault(1, None)
                            value_252 = value_248.cells[value_251].get()
                            _stmt_stack[-1].append(value_252)
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(True)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_253, value_254)
                            _stmt_stack[-1].append(value_255)
                            local_t2p_l3761_411e1eb87f_255 = value_255
                            _roots.scopes[-1].append(local_t2p_l3761_411e1eb87f_255)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_257 = local_t2p_l3747_6cc147f393_33
                            value_258 = value_257
                            if value_257:
                                value_259 = local_t2p_l3748_2ca975e932_43
                                value_258 = value_259
                            value_260 = value_258
                            if not value_258:
                                value_261 = local_t2p_l3745_742bdf7deb_17
                                value_262 = value_261
                                if value_261:
                                    value_263 = local_t2p_l3746_72f22738e9_27
                                    value_264 = not (value_263)
                                    value_262 = value_264
                                value_260 = value_262
                            value_265 = value_260
                            if not value_260:
                                value_266 = local_t2p_l3757_2a1483c944_134
                                value_265 = value_266
                            value_267 = value_265
                            if not value_265:
                                value_268 = local_t2p_l3751_d7472ef9a3_64
                                value_269 = value_268
                                if value_268:
                                    value_270 = local_t2p_l3752_44b396f017_74
                                    value_271 = not (value_270)
                                    value_269 = value_271
                                value_267 = value_269
                            value_272 = value_267
                            if not value_267:
                                value_273 = local_t2p_l3749_ddf729d1cf_49
                                value_274 = value_273
                                if value_273:
                                    value_275 = local_t2p_l3761_411e1eb87f_255
                                    value_276 = _storage._copy_722c8d56560652(value_275, False)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = local_t2p_l3750_ca245db5a2_58
                                    value_279 = _storage._copy_722c8d56560652(value_278, False)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = _Cell(value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_277, value_280)
                                    value_282 = not (value_281)
                                    value_274 = value_282
                                value_272 = value_274
                            if value_272:
                                _stmt_stack.append([])
                                try:
                                    value_283 = local_t2p_l3743_f95a2ebc6f_1.get()
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _storage._copy_722c8d56560652(value_283, False)
                                    _stmt_stack[-1].append(value_284)
                                    value_285 = _Cell(value_284)
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_285)
                                    value_287 = value_286 + ""
                                    value_288 = "Cannot redefine property: " + value_287
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_289)
                                    _stmt_stack[-1].append(value_290)
                                    _roots.operands[0].append(value_290)
                                    return value_290
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_291 = local_t2p_l3742_3b1f60c196_0.get()
                            value_292 = _storage._copy_722c8d56560652(value_291, False)
                            _roots.operands[0].append(value_292)
                            return value_292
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
                value_293 = local_t2p_l3759_f5007a57a2_149
                value_294 = _storage._read_tag_bd2038ed2e069f(value_293, _roots.operands[-1])
                value_295 = value_294 == 3
                value_296 = value_295
                if value_295:
                    value_297 = local_t2p_l3743_f95a2ebc6f_1.get()
                    _stmt_stack[-1].append(value_297)
                    value_298 = _storage._copy_722c8d56560652(value_297, False)
                    _stmt_stack[-1].append(value_298)
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    value_300 = _Cell("length")
                    _stmt_stack[-1].append(value_300)
                    value_301 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_299, value_300)
                    value_296 = value_301
                if value_296:
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l3742_3b1f60c196_0.get()
                        _stmt_stack[-1].append(value_302)
                        value_303 = _storage._copy_722c8d56560652(value_302, False)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = local_t2p_l3749_ddf729d1cf_49
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = local_t2p_l3750_ca245db5a2_58
                        value_308 = _storage._copy_722c8d56560652(value_307, False)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = local_t2p_l3751_d7472ef9a3_64
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = local_t2p_l3752_44b396f017_74
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = local_t2p_l3746_72f22738e9_27
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = local_t2p_l3748_2ca975e932_43
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = local_t2p_l3757_2a1483c944_134
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_arrayDefineLength_60487___0047baf4be(state, value_304, value_306, value_309, value_311, value_313, value_315, value_317, value_319)
                        _stmt_stack[-1].append(value_320)
                        _roots.operands[0].append(value_320)
                        return value_320
                    except (_Return, _Thrown) as _stmt_error:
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
                value_321 = local_t2p_l3759_f5007a57a2_149
                value_322 = _storage._read_tag_bd2038ed2e069f(value_321, _roots.operands[-1])
                value_323 = value_322 == 3
                value_324 = value_323
                if value_323:
                    value_325 = local_t2p_l3743_f95a2ebc6f_1.get()
                    _stmt_stack[-1].append(value_325)
                    value_326 = _storage._read_tag_722c8d56560652(value_325, _roots.operands[-1])
                    value_327 = value_326 == 4
                    value_324 = value_327
                if value_324:
                    value_329 = local_t2p_l3743_f95a2ebc6f_1.get()
                    _stmt_stack[-1].append(value_329)
                    if value_329.tag != 4:
                        raise PortableFault(1, None)
                    value_330 = value_329._read(0)
                    value_331 = _Cell(value_330)
                    _stmt_stack[-1].append(value_331)
                    value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_331)
                    value_328 = value_332
                else:
                    value_333 = -(1.0)
                    value_328 = value_333
                local_t2p_l3762_ab3a624ebd_333 = value_328
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_335 = local_t2p_l3759_f5007a57a2_149
                value_336 = _storage._read_tag_bd2038ed2e069f(value_335, _roots.operands[-1])
                value_337 = value_336 == 3
                value_338 = value_337
                if value_337:
                    value_339 = local_t2p_l3762_ab3a624ebd_333
                    value_340 = local_t2p_l3759_f5007a57a2_149
                    if value_340.tag != 3:
                        raise PortableFault(1, None)
                    value_341 = value_340._read(2)
                    _stmt_stack[-1].append(value_341)
                    if value_341 is None:
                        raise PortableFault(1, None)
                    value_342 = value_341.get()
                    _stmt_stack[-1].append(value_342)
                    value_343 = (value_342._fields[0].get() if value_342._addressed & (1 << 0) else value_342._fields[0])
                    value_344 = value_339 >= value_343
                    value_338 = value_344
                value_345 = value_338
                if value_338:
                    value_346 = local_t2p_l3759_f5007a57a2_149
                    if value_346.tag != 3:
                        raise PortableFault(1, None)
                    value_347 = value_346._read(2)
                    _stmt_stack[-1].append(value_347)
                    if value_347 is None:
                        raise PortableFault(1, None)
                    value_348 = value_347.get()
                    _stmt_stack[-1].append(value_348)
                    value_349 = (value_348._fields[4].get() if value_348._addressed & (1 << 4) else value_348._fields[4])
                    value_350 = not (value_349)
                    value_345 = value_350
                if value_345:
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_351)
                        value_352 = _storage._copy_722c8d56560652(value_351, False)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell(value_352)
                        _stmt_stack[-1].append(value_353)
                        value_354 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_353)
                        value_355 = value_354 + ", object is not extensible"
                        value_356 = "Cannot define property " + value_355
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_357)
                        _stmt_stack[-1].append(value_358)
                        _roots.operands[0].append(value_358)
                        return value_358
                    except (_Return, _Thrown) as _stmt_error:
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
                value_359 = local_t2p_l3759_f5007a57a2_149
                value_360 = _storage._read_tag_bd2038ed2e069f(value_359, None)
                value_361 = value_360 == 3
                value_362 = value_361
                if value_361:
                    value_363 = local_t2p_l3762_ab3a624ebd_333
                    value_364 = value_363 >= 0.0
                    value_362 = value_364
                value_365 = value_362
                if value_362:
                    value_366 = local_t2p_l3762_ab3a624ebd_333
                    value_367 = local_t2p_l3759_f5007a57a2_149
                    if value_367.tag != 3:
                        raise PortableFault(1, None)
                    value_368 = value_367._read(0)
                    if value_368 is None:
                        raise PortableFault(1, None)
                    value_369 = value_368.get()
                    value_370 = len(value_369.cells)
                    value_371 = int(value_370) & ((1 << 64) - 1)
                    value_372 = float(value_371)
                    value_373 = value_366 < value_372
                    value_365 = value_373
                value_374 = value_365
                if value_365:
                    value_375 = local_t2p_l3759_f5007a57a2_149
                    if value_375.tag != 3:
                        raise PortableFault(1, None)
                    value_376 = value_375._read(1)
                    if value_376 is None:
                        raise PortableFault(1, None)
                    value_377 = value_376.get()
                    value_378 = local_t2p_l3762_ab3a624ebd_333
                    value_379 = value_378
                    if math.isnan(value_379):
                        value_379 = 0
                    elif math.isinf(value_379):
                        value_379 = ((1 << 64) - 1) if value_379 > 0 else 0
                    else:
                        value_379 = int(value_379)
                    value_380 = int(value_379) & ((1 << 64) - 1)
                    if value_380 < 0 or value_380 >= len(value_377.cells):
                        raise PortableFault(1, None)
                    value_381 = value_377.cells[value_380].get()
                    value_374 = value_381
                local_t2p_l3763_1a13a39a73_381 = value_374
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_383 = local_t2p_l3742_3b1f60c196_0.get()
                _stmt_stack[-1].append(value_383)
                if value_383.tag != 7:
                    raise PortableFault(1, None)
                value_384 = value_383._read(0)
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = local_t2p_l3743_f95a2ebc6f_1.get()
                _stmt_stack[-1].append(value_386)
                value_387 = _storage._copy_722c8d56560652(value_386, False)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_385, value_388)
                local_t2p_l3764_7c9ce907e3_389 = value_389
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_391 = local_t2p_l3763_1a13a39a73_381
                value_392 = not (value_391)
                value_393 = value_392
                if value_392:
                    value_394 = local_t2p_l3764_7c9ce907e3_389
                    value_395 = value_394 < 0.0
                    value_393 = value_395
                value_396 = value_393
                if value_393:
                    value_397 = local_t2p_l3742_3b1f60c196_0.get()
                    _stmt_stack[-1].append(value_397)
                    if value_397.tag != 7:
                        raise PortableFault(1, None)
                    value_398 = value_397._read(0)
                    _stmt_stack[-1].append(value_398)
                    if value_398 is None:
                        raise PortableFault(1, None)
                    value_399 = value_398.get()
                    _stmt_stack[-1].append(value_399)
                    value_400 = (value_399._fields[9].get() if value_399._addressed & (1 << 9) else value_399._fields[9])
                    value_401 = not (value_400)
                    value_396 = value_401
                if value_396:
                    _stmt_stack.append([])
                    try:
                        value_402 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_402)
                        value_403 = _storage._copy_722c8d56560652(value_402, False)
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_404)
                        value_406 = value_405 + ", object is not extensible"
                        value_407 = "Cannot define property " + value_406
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_408)
                        _stmt_stack[-1].append(value_409)
                        _roots.operands[0].append(value_409)
                        return value_409
                    except (_Return, _Thrown) as _stmt_error:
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
                value_410 = local_t2p_l3759_f5007a57a2_149
                value_411 = _storage._read_tag_bd2038ed2e069f(value_410, _roots.operands[-1])
                value_412 = value_411 == 3
                value_413 = value_412
                if value_412:
                    value_414 = local_t2p_l3763_1a13a39a73_381
                    value_413 = value_414
                if value_413:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_416 = local_t2p_l3743_f95a2ebc6f_1.get()
                            _stmt_stack[-1].append(value_416)
                            value_417 = _storage._copy_722c8d56560652(value_416, False)
                            _stmt_stack[-1].append(value_417)
                            value_418 = local_t2p_l3759_f5007a57a2_149
                            if value_418.tag != 3:
                                raise PortableFault(1, None)
                            value_419 = value_418._read(0)
                            _stmt_stack[-1].append(value_419)
                            if value_419 is None:
                                raise PortableFault(1, None)
                            value_420 = value_419.get()
                            _stmt_stack[-1].append(value_420)
                            value_421 = local_t2p_l3762_ab3a624ebd_333
                            value_422 = value_421
                            if math.isnan(value_422):
                                value_422 = 0
                            elif math.isinf(value_422):
                                value_422 = ((1 << 64) - 1) if value_422 > 0 else 0
                            else:
                                value_422 = int(value_422)
                            value_423 = int(value_422) & ((1 << 64) - 1)
                            if value_423 < 0 or value_423 >= len(value_420.cells):
                                raise PortableFault(1, None)
                            value_424 = value_420.cells[value_423].get()
                            _stmt_stack[-1].append(value_424)
                            value_425 = _storage._copy_722c8d56560652(value_424, False)
                            _stmt_stack[-1].append(value_425)
                            value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_426)
                            state._heap.poll()
                            value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_427)
                            state._heap.poll()
                            value_428 = local_t2p_l3759_f5007a57a2_149
                            if value_428.tag != 3:
                                raise PortableFault(1, None)
                            value_429 = value_428._read(2)
                            _stmt_stack[-1].append(value_429)
                            if value_429 is None:
                                raise PortableFault(1, None)
                            value_430 = value_429.get()
                            _stmt_stack[-1].append(value_430)
                            value_431 = (value_430._fields[2].get() if value_430._addressed & (1 << 2) else value_430._fields[2])
                            value_432 = not (value_431)
                            value_433 = local_t2p_l3759_f5007a57a2_149
                            if value_433.tag != 3:
                                raise PortableFault(1, None)
                            value_434 = value_433._read(2)
                            _stmt_stack[-1].append(value_434)
                            if value_434 is None:
                                raise PortableFault(1, None)
                            value_435 = value_434.get()
                            _stmt_stack[-1].append(value_435)
                            value_436 = (value_435._fields[3].get() if value_435._addressed & (1 << 3) else value_435._fields[3])
                            value_437 = not (value_436)
                            value_438 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_417, value_425, value_426, value_427, False, True, value_432, value_437, ""))
                            local_t2p_l3765_b28ac7dcf4_438 = _roots.bind(_Cell(value_438))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_440 = _roots.keep(local_t2p_l3765_b28ac7dcf4_438)
                        value_441 = value_440
                    value_415 = value_441
                else:
                    value_442 = local_t2p_l3764_7c9ce907e3_389
                    value_443 = value_442 >= 0.0
                    if value_443:
                        value_445 = local_t2p_l3742_3b1f60c196_0.get()
                        _stmt_stack[-1].append(value_445)
                        if value_445.tag != 7:
                            raise PortableFault(1, None)
                        value_446 = value_445._read(0)
                        _stmt_stack[-1].append(value_446)
                        if value_446 is None:
                            raise PortableFault(1, None)
                        value_447 = value_446.get()
                        _stmt_stack[-1].append(value_447)
                        value_448 = (value_447._fields[3].get() if value_447._addressed & (1 << 3) else value_447._fields[3])
                        _stmt_stack[-1].append(value_448)
                        if value_448 is None:
                            raise PortableFault(1, None)
                        value_449 = value_448.get()
                        _stmt_stack[-1].append(value_449)
                        value_450 = local_t2p_l3764_7c9ce907e3_389
                        value_451 = value_450
                        if math.isnan(value_451):
                            value_451 = 0
                        elif math.isinf(value_451):
                            value_451 = ((1 << 64) - 1) if value_451 > 0 else 0
                        else:
                            value_451 = int(value_451)
                        value_452 = int(value_451) & ((1 << 64) - 1)
                        if value_452 < 0 or value_452 >= len(value_449.cells):
                            raise PortableFault(1, None)
                        value_453 = value_449.cells[value_452].get()
                        _stmt_stack[-1].append(value_453)
                        value_444 = value_453
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_454 = local_t2p_l3743_f95a2ebc6f_1.get()
                                value_455 = _storage._copy_722c8d56560652(value_454, False)
                                value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_455, value_456, value_457, value_458, False, False, False, False, "")
                                local_t2p_l3766_2c9d3d8f82_459 = _roots.bind(_Cell(value_459))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_461 = _roots.keep(local_t2p_l3766_2c9d3d8f82_459)
                            value_462 = value_461
                        value_444 = value_462
                    value_415 = value_444
                local_t2p_l3767_b7d83a01b8_462 = value_415
                _roots.scopes[-1].append(local_t2p_l3767_b7d83a01b8_462)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_464 = local_t2p_l3767_b7d83a01b8_462
                if value_464 is None:
                    raise PortableFault(1, None)
                value_465 = value_464.get()
                _stmt_stack[-1].append(value_465)
                value_466 = (value_465._fields[4].get() if value_465._addressed & (1 << 4) else value_465._fields[4])
                value_467 = value_466
                if not value_466:
                    value_468 = local_t2p_l3767_b7d83a01b8_462
                    if value_468 is None:
                        raise PortableFault(1, None)
                    value_469 = value_468.get()
                    _stmt_stack[-1].append(value_469)
                    value_470 = (value_469._fields[8].get() if value_469._addressed & (1 << 8) else value_469._fields[8])
                    value_471 = value_470 != ""
                    value_467 = value_471
                if value_467:
                    value_473 = local_t2p_l3767_b7d83a01b8_462
                    if value_473 is None:
                        raise PortableFault(1, None)
                    value_474 = value_473.get()
                    _stmt_stack[-1].append(value_474)
                    value_475 = (value_474._fields[1].get() if value_474._addressed & (1 << 1) else value_474._fields[1])
                    _stmt_stack[-1].append(value_475)
                    value_476 = _storage._copy_722c8d56560652(value_475, False)
                    _stmt_stack[-1].append(value_476)
                    value_472 = value_476
                else:
                    value_477 = local_t2p_l3742_3b1f60c196_0.get()
                    _stmt_stack[-1].append(value_477)
                    if value_477.tag != 7:
                        raise PortableFault(1, None)
                    value_478 = value_477._read(0)
                    _stmt_stack[-1].append(value_478)
                    value_479 = _Cell(value_478)
                    _stmt_stack[-1].append(value_479)
                    value_480 = local_t2p_l3767_b7d83a01b8_462
                    value_481 = _Cell(value_480)
                    _stmt_stack[-1].append(value_481)
                    value_482 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_479, value_481)
                    _stmt_stack[-1].append(value_482)
                    value_472 = value_482
                local_t2p_l3768_6715e27a3d_482 = value_472
                _roots.scopes[-1].append(local_t2p_l3768_6715e27a3d_482)
            except (_Return, _Thrown) as _stmt_error:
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
                value_484 = local_t2p_l3757_2a1483c944_134
                value_485 = value_484
                if not value_484:
                    value_486 = local_t2p_l3758_ab56c9a8a7_138
                    value_487 = not (value_486)
                    value_488 = value_487
                    if value_487:
                        value_489 = local_t2p_l3767_b7d83a01b8_462
                        if value_489 is None:
                            raise PortableFault(1, None)
                        value_490 = value_489.get()
                        value_491 = (value_490._fields[4].get() if value_490._addressed & (1 << 4) else value_490._fields[4])
                        value_488 = value_491
                    value_485 = value_488
                local_t2p_l3769_6b22329368_491 = value_485
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3770_548f13b218_492 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_494 = local_t2p_l3763_1a13a39a73_381
                value_495 = value_494
                if not value_494:
                    value_496 = local_t2p_l3764_7c9ce907e3_389
                    value_497 = value_496 >= 0.0
                    value_495 = value_497
                value_498 = value_495
                if value_495:
                    value_499 = local_t2p_l3767_b7d83a01b8_462
                    if value_499 is None:
                        raise PortableFault(1, None)
                    value_500 = value_499.get()
                    _stmt_stack[-1].append(value_500)
                    value_501 = (value_500._fields[7].get() if value_500._addressed & (1 << 7) else value_500._fields[7])
                    value_502 = not (value_501)
                    value_498 = value_502
                if value_498:
                    _stmt_stack.append([])
                    try:
                        value_503 = local_t2p_l3767_b7d83a01b8_462
                        if value_503 is None:
                            raise PortableFault(1, None)
                        value_504 = value_503.get()
                        _stmt_stack[-1].append(value_504)
                        value_505 = (value_504._fields[8].get() if value_504._addressed & (1 << 8) else value_504._fields[8])
                        value_506 = value_505 != ""
                        value_507 = value_506
                        if value_506:
                            value_508 = local_t2p_l3767_b7d83a01b8_462
                            if value_508 is None:
                                raise PortableFault(1, None)
                            value_509 = value_508.get()
                            _stmt_stack[-1].append(value_509)
                            value_510 = (value_509._fields[4].get() if value_509._addressed & (1 << 4) else value_509._fields[4])
                            value_511 = value_510
                            if value_510:
                                value_512 = local_t2p_l3753_73125dc865_80
                                value_513 = value_512
                                if not value_512:
                                    value_514 = local_t2p_l3755_eeeb5850e9_108
                                    value_513 = value_514
                                value_511 = value_513
                            value_515 = value_511
                            if not value_511:
                                value_516 = local_t2p_l3767_b7d83a01b8_462
                                if value_516 is None:
                                    raise PortableFault(1, None)
                                value_517 = value_516.get()
                                _stmt_stack[-1].append(value_517)
                                value_518 = (value_517._fields[4].get() if value_517._addressed & (1 << 4) else value_517._fields[4])
                                value_519 = not (value_518)
                                value_520 = value_519
                                if value_519:
                                    value_521 = local_t2p_l3767_b7d83a01b8_462
                                    if value_521 is None:
                                        raise PortableFault(1, None)
                                    value_522 = value_521.get()
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = (value_522._fields[6].get() if value_522._addressed & (1 << 6) else value_522._fields[6])
                                    value_524 = not (value_523)
                                    value_520 = value_524
                                value_525 = value_520
                                if value_520:
                                    value_526 = local_t2p_l3749_ddf729d1cf_49
                                    value_525 = value_526
                                value_515 = value_525
                            value_507 = value_515
                        if value_507:
                            _stmt_stack.append([])
                            try:
                                value_527 = local_t2p_l3767_b7d83a01b8_462
                                if value_527 is None:
                                    raise PortableFault(1, None)
                                value_528 = value_527.get()
                                _stmt_stack[-1].append(value_528)
                                value_529 = (value_528._fields[8].get() if value_528._addressed & (1 << 8) else value_528._fields[8])
                                value_530 = value_529 + " needs its original readonly descriptor value"
                                value_531 = "t2p: " + value_530
                                value_532 = _Cell(value_531)
                                _stmt_stack[-1].append(value_532)
                                value_533 = fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_532)
                                _stmt_stack[-1].append(value_533)
                                _roots.operands[0].append(value_533)
                                return value_533
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_534 = local_t2p_l3747_6cc147f393_33
                        value_535 = value_534
                        if value_534:
                            value_536 = local_t2p_l3748_2ca975e932_43
                            value_535 = value_536
                        value_537 = value_535
                        if not value_535:
                            value_538 = local_t2p_l3745_742bdf7deb_17
                            value_539 = value_538
                            if value_538:
                                value_540 = local_t2p_l3746_72f22738e9_27
                                value_541 = local_t2p_l3767_b7d83a01b8_462
                                if value_541 is None:
                                    raise PortableFault(1, None)
                                value_542 = value_541.get()
                                _stmt_stack[-1].append(value_542)
                                value_543 = (value_542._fields[5].get() if value_542._addressed & (1 << 5) else value_542._fields[5])
                                value_544 = value_540 != value_543
                                value_539 = value_544
                            value_537 = value_539
                        value_545 = value_537
                        if not value_537:
                            value_546 = local_t2p_l3769_6b22329368_491
                            value_547 = local_t2p_l3767_b7d83a01b8_462
                            if value_547 is None:
                                raise PortableFault(1, None)
                            value_548 = value_547.get()
                            _stmt_stack[-1].append(value_548)
                            value_549 = (value_548._fields[4].get() if value_548._addressed & (1 << 4) else value_548._fields[4])
                            value_550 = value_546 != value_549
                            value_545 = value_550
                        if value_545:
                            try:
                                local_t2p_l3770_548f13b218_492 = False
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
                        value_551 = local_t2p_l3767_b7d83a01b8_462
                        if value_551 is None:
                            raise PortableFault(1, None)
                        value_552 = value_551.get()
                        _stmt_stack[-1].append(value_552)
                        value_553 = (value_552._fields[4].get() if value_552._addressed & (1 << 4) else value_552._fields[4])
                        if value_553:
                            _stmt_stack.append([])
                            try:
                                value_554 = local_t2p_l3753_73125dc865_80
                                value_555 = value_554
                                if value_554:
                                    value_556 = local_t2p_l3754_1cc061d93d_89
                                    value_557 = _storage._copy_722c8d56560652(value_556, False)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = _Cell(value_557)
                                    _stmt_stack[-1].append(value_558)
                                    value_559 = local_t2p_l3767_b7d83a01b8_462
                                    if value_559 is None:
                                        raise PortableFault(1, None)
                                    value_560 = value_559.get()
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = (value_560._fields[2].get() if value_560._addressed & (1 << 2) else value_560._fields[2])
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = _storage._copy_722c8d56560652(value_561, False)
                                    _stmt_stack[-1].append(value_562)
                                    value_563 = _Cell(value_562)
                                    _stmt_stack[-1].append(value_563)
                                    value_564 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_558, value_563)
                                    value_565 = not (value_564)
                                    value_555 = value_565
                                value_566 = value_555
                                if not value_555:
                                    value_567 = local_t2p_l3755_eeeb5850e9_108
                                    value_568 = value_567
                                    if value_567:
                                        value_569 = local_t2p_l3756_84c7eec08c_117
                                        value_570 = _storage._copy_722c8d56560652(value_569, False)
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = _Cell(value_570)
                                        _stmt_stack[-1].append(value_571)
                                        value_572 = local_t2p_l3767_b7d83a01b8_462
                                        if value_572 is None:
                                            raise PortableFault(1, None)
                                        value_573 = value_572.get()
                                        _stmt_stack[-1].append(value_573)
                                        value_574 = (value_573._fields[3].get() if value_573._addressed & (1 << 3) else value_573._fields[3])
                                        _stmt_stack[-1].append(value_574)
                                        value_575 = _storage._copy_722c8d56560652(value_574, False)
                                        _stmt_stack[-1].append(value_575)
                                        value_576 = _Cell(value_575)
                                        _stmt_stack[-1].append(value_576)
                                        value_577 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_571, value_576)
                                        value_578 = not (value_577)
                                        value_568 = value_578
                                    value_566 = value_568
                                if value_566:
                                    try:
                                        local_t2p_l3770_548f13b218_492 = False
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
                            _stmt_stack.append([])
                            try:
                                value_579 = local_t2p_l3767_b7d83a01b8_462
                                if value_579 is None:
                                    raise PortableFault(1, None)
                                value_580 = value_579.get()
                                _stmt_stack[-1].append(value_580)
                                value_581 = (value_580._fields[6].get() if value_580._addressed & (1 << 6) else value_580._fields[6])
                                value_582 = not (value_581)
                                if value_582:
                                    with _roots.heap.statement_context:
                                        value_583 = local_t2p_l3751_d7472ef9a3_64
                                        value_584 = value_583
                                        if value_583:
                                            value_585 = local_t2p_l3752_44b396f017_74
                                            value_584 = value_585
                                        value_586 = value_584
                                        if not value_584:
                                            value_587 = local_t2p_l3749_ddf729d1cf_49
                                            value_588 = value_587
                                            if value_587:
                                                value_589 = local_t2p_l3750_ca245db5a2_58
                                                value_590 = _storage._copy_722c8d56560652(value_589, False)
                                                _stmt_stack[-1].append(value_590)
                                                value_591 = _Cell(value_590)
                                                _stmt_stack[-1].append(value_591)
                                                value_592 = local_t2p_l3768_6715e27a3d_482
                                                value_593 = _storage._copy_722c8d56560652(value_592, False)
                                                _stmt_stack[-1].append(value_593)
                                                value_594 = _Cell(value_593)
                                                _stmt_stack[-1].append(value_594)
                                                value_595 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_591, value_594)
                                                value_596 = not (value_595)
                                                value_588 = value_596
                                            value_586 = value_588
                                        if value_586:
                                            def value_597():
                                                nonlocal local_t2p_l3745_742bdf7deb_17, local_t2p_l3746_72f22738e9_27, local_t2p_l3747_6cc147f393_33, local_t2p_l3748_2ca975e932_43, local_t2p_l3749_ddf729d1cf_49, local_t2p_l3751_d7472ef9a3_64, local_t2p_l3752_44b396f017_74, local_t2p_l3753_73125dc865_80, local_t2p_l3755_eeeb5850e9_108, local_t2p_l3757_2a1483c944_134, local_t2p_l3758_ab56c9a8a7_138, local_t2p_l3762_ab3a624ebd_333, local_t2p_l3763_1a13a39a73_381, local_t2p_l3764_7c9ce907e3_389, local_t2p_l3769_6b22329368_491, local_t2p_l3770_548f13b218_492
                                                try:
                                                    local_t2p_l3770_548f13b218_492 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_597()
                                        else:
                                            pass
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
                value_598 = local_t2p_l3770_548f13b218_492
                value_599 = not (value_598)
                if value_599:
                    _stmt_stack.append([])
                    try:
                        value_600 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_600)
                        value_601 = _storage._copy_722c8d56560652(value_600, False)
                        _stmt_stack[-1].append(value_601)
                        value_602 = _Cell(value_601)
                        _stmt_stack[-1].append(value_602)
                        value_603 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_602)
                        value_604 = value_603 + ""
                        value_605 = "Cannot redefine property: " + value_604
                        value_606 = _Cell(value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_606)
                        _stmt_stack[-1].append(value_607)
                        _roots.operands[0].append(value_607)
                        return value_607
                    except (_Return, _Thrown) as _stmt_error:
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
                value_608 = local_t2p_l3769_6b22329368_491
                value_609 = local_t2p_l3767_b7d83a01b8_462
                if value_609 is None:
                    raise PortableFault(1, None)
                value_610 = value_609.get()
                value_611 = (value_610._fields[4].get() if value_610._addressed & (1 << 4) else value_610._fields[4])
                value_612 = value_608 == value_611
                local_t2p_l3771_11c297e8ba_612 = value_612
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_614 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_614)
                        value_615 = _storage._copy_722c8d56560652(value_614, False)
                        _stmt_stack[-1].append(value_615)
                        value_616 = local_t2p_l3769_6b22329368_491
                        value_617 = local_t2p_l3771_11c297e8ba_612
                        value_618 = not (value_617)
                        value_619 = value_618
                        if not value_618:
                            value_620 = local_t2p_l3769_6b22329368_491
                            value_621 = not (value_620)
                            value_622 = value_621
                            if value_621:
                                value_623 = local_t2p_l3749_ddf729d1cf_49
                                value_622 = value_623
                            value_619 = value_622
                        value_624 = value_619
                        if not value_619:
                            value_625 = local_t2p_l3769_6b22329368_491
                            value_626 = value_625
                            if value_625:
                                value_627 = local_t2p_l3753_73125dc865_80
                                value_626 = value_627
                            value_628 = value_626
                            if value_626:
                                value_629 = local_t2p_l3755_eeeb5850e9_108
                                value_628 = value_629
                            value_624 = value_628
                        if value_624:
                            value_630 = ""
                        else:
                            value_631 = local_t2p_l3767_b7d83a01b8_462
                            if value_631 is None:
                                raise PortableFault(1, None)
                            value_632 = value_631.get()
                            _stmt_stack[-1].append(value_632)
                            value_633 = (value_632._fields[8].get() if value_632._addressed & (1 << 8) else value_632._fields[8])
                            value_630 = value_633
                        value_634 = local_t2p_l3749_ddf729d1cf_49
                        if value_634:
                            value_636 = local_t2p_l3750_ca245db5a2_58
                            value_637 = _storage._copy_722c8d56560652(value_636, False)
                            _stmt_stack[-1].append(value_637)
                            value_635 = value_637
                        else:
                            value_638 = local_t2p_l3771_11c297e8ba_612
                            if value_638:
                                value_640 = local_t2p_l3768_6715e27a3d_482
                                value_641 = _storage._copy_722c8d56560652(value_640, False)
                                _stmt_stack[-1].append(value_641)
                                value_639 = value_641
                            else:
                                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_642)
                                value_639 = value_642
                            value_635 = value_639
                        value_643 = local_t2p_l3753_73125dc865_80
                        if value_643:
                            value_645 = local_t2p_l3754_1cc061d93d_89
                            value_646 = _storage._copy_722c8d56560652(value_645, False)
                            _stmt_stack[-1].append(value_646)
                            value_644 = value_646
                        else:
                            value_647 = local_t2p_l3771_11c297e8ba_612
                            if value_647:
                                value_649 = local_t2p_l3767_b7d83a01b8_462
                                if value_649 is None:
                                    raise PortableFault(1, None)
                                value_650 = value_649.get()
                                _stmt_stack[-1].append(value_650)
                                value_651 = (value_650._fields[2].get() if value_650._addressed & (1 << 2) else value_650._fields[2])
                                _stmt_stack[-1].append(value_651)
                                value_652 = _storage._copy_722c8d56560652(value_651, False)
                                _stmt_stack[-1].append(value_652)
                                value_648 = value_652
                            else:
                                value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_653)
                                value_648 = value_653
                            value_644 = value_648
                        value_654 = local_t2p_l3755_eeeb5850e9_108
                        if value_654:
                            value_656 = local_t2p_l3756_84c7eec08c_117
                            value_657 = _storage._copy_722c8d56560652(value_656, False)
                            _stmt_stack[-1].append(value_657)
                            value_655 = value_657
                        else:
                            value_658 = local_t2p_l3771_11c297e8ba_612
                            if value_658:
                                value_660 = local_t2p_l3767_b7d83a01b8_462
                                if value_660 is None:
                                    raise PortableFault(1, None)
                                value_661 = value_660.get()
                                _stmt_stack[-1].append(value_661)
                                value_662 = (value_661._fields[3].get() if value_661._addressed & (1 << 3) else value_661._fields[3])
                                _stmt_stack[-1].append(value_662)
                                value_663 = _storage._copy_722c8d56560652(value_662, False)
                                _stmt_stack[-1].append(value_663)
                                value_659 = value_663
                            else:
                                value_664 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_664)
                                value_659 = value_664
                            value_655 = value_659
                        value_665 = local_t2p_l3751_d7472ef9a3_64
                        if value_665:
                            value_667 = local_t2p_l3752_44b396f017_74
                            value_666 = value_667
                        else:
                            value_668 = local_t2p_l3771_11c297e8ba_612
                            if value_668:
                                value_670 = local_t2p_l3767_b7d83a01b8_462
                                if value_670 is None:
                                    raise PortableFault(1, None)
                                value_671 = value_670.get()
                                _stmt_stack[-1].append(value_671)
                                value_672 = (value_671._fields[6].get() if value_671._addressed & (1 << 6) else value_671._fields[6])
                                value_669 = value_672
                            else:
                                value_669 = False
                            value_666 = value_669
                        value_673 = local_t2p_l3745_742bdf7deb_17
                        if value_673:
                            value_675 = local_t2p_l3746_72f22738e9_27
                            value_674 = value_675
                        else:
                            value_676 = local_t2p_l3767_b7d83a01b8_462
                            if value_676 is None:
                                raise PortableFault(1, None)
                            value_677 = value_676.get()
                            _stmt_stack[-1].append(value_677)
                            value_678 = (value_677._fields[5].get() if value_677._addressed & (1 << 5) else value_677._fields[5])
                            value_674 = value_678
                        value_679 = local_t2p_l3747_6cc147f393_33
                        if value_679:
                            value_681 = local_t2p_l3748_2ca975e932_43
                            value_680 = value_681
                        else:
                            value_682 = local_t2p_l3767_b7d83a01b8_462
                            if value_682 is None:
                                raise PortableFault(1, None)
                            value_683 = value_682.get()
                            _stmt_stack[-1].append(value_683)
                            value_684 = (value_683._fields[7].get() if value_683._addressed & (1 << 7) else value_683._fields[7])
                            value_680 = value_684
                        value_685 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_615, value_635, value_644, value_655, value_616, value_674, value_666, value_680, value_630))
                        local_t2p_l3772_b90f084d91_685 = _roots.bind(_Cell(value_685))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_687 = _roots.keep(local_t2p_l3772_b90f084d91_685)
                    value_688 = value_687
                local_t2p_l3773_fc636313f6_688 = value_688
                _roots.scopes[-1].append(local_t2p_l3773_fc636313f6_688)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_690 = local_t2p_l3759_f5007a57a2_149
                value_691 = _storage._read_tag_bd2038ed2e069f(value_690, _roots.operands[-1])
                value_692 = value_691 == 3
                value_693 = value_692
                if value_692:
                    value_694 = local_t2p_l3762_ab3a624ebd_333
                    value_695 = value_694 >= 0.0
                    value_693 = value_695
                if value_693:
                    _stmt_stack.append([])
                    try:
                        value_696 = local_t2p_l3742_3b1f60c196_0.get()
                        _stmt_stack[-1].append(value_696)
                        if value_696.tag != 7:
                            raise PortableFault(1, None)
                        value_697 = value_696._read(0)
                        _stmt_stack[-1].append(value_697)
                        value_698 = _Cell(value_697)
                        _stmt_stack[-1].append(value_698)
                        value_699 = local_t2p_l3762_ab3a624ebd_333
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        value_701 = local_t2p_l3773_fc636313f6_688
                        value_702 = _Cell(value_701)
                        _stmt_stack[-1].append(value_702)
                        value_703 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayStoreDescriptor_6152_f333db5d5c(state, value_698, value_700, value_702)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_704 = local_t2p_l3764_7c9ce907e3_389
                        value_705 = value_704 >= 0.0
                        if value_705:
                            try:
                                value_706 = None
                                try:
                                    value_708 = local_t2p_l3742_3b1f60c196_0.get()
                                    if value_708.tag != 7:
                                        raise PortableFault(1, None)
                                    value_709 = value_708._read(0)
                                    if value_709 is None:
                                        raise PortableFault(1, None)
                                    value_710 = value_709.get()
                                    value_711 = (value_710._fields[3].get() if value_710._addressed & (1 << 3) else value_710._fields[3])
                                    if value_711 is None:
                                        raise PortableFault(1, None)
                                    value_712 = value_711.get()
                                    value_707 = value_712
                                except PortableFault as value_713:
                                    value_706 = value_713
                                    value_707 = None
                                value_714 = local_t2p_l3764_7c9ce907e3_389
                                value_715 = value_714
                                if math.isnan(value_715):
                                    value_715 = 0
                                elif math.isinf(value_715):
                                    value_715 = ((1 << 64) - 1) if value_715 > 0 else 0
                                else:
                                    value_715 = int(value_715)
                                value_716 = int(value_715) & ((1 << 64) - 1)
                                value_717 = local_t2p_l3773_fc636313f6_688
                                if value_706 is not None:
                                    raise value_706
                                if value_716 < 0 or value_716 >= len(value_707.cells):
                                    raise PortableFault(1, None)
                                value_707.cells[value_716].value = value_717
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_718 = local_t2p_l3742_3b1f60c196_0.get()
                                _stmt_stack[-1].append(value_718)
                                if value_718.tag != 7:
                                    raise PortableFault(1, None)
                                value_719 = value_718._read(0)
                                _stmt_stack[-1].append(value_719)
                                if value_719 is None:
                                    raise PortableFault(1, None)
                                value_720 = value_719.get()
                                _stmt_stack[-1].append(value_720)
                                value_721 = (value_720._fields[3].get() if value_720._addressed & (1 << 3) else value_720._fields[3])
                                _stmt_stack[-1].append(value_721)
                                if value_721 is None:
                                    raise PortableFault(1, None)
                                value_722 = value_721.get()
                                _stmt_stack[-1].append(value_722)
                                value_723 = local_t2p_l3773_fc636313f6_688
                                value_724 = value_722.capacity
                                try:
                                    value_722.cells.append(_Cell(value_723))
                                    value_725 = len(value_722.cells)
                                    value_722.capacity = value_724 if value_725 <= value_724 else max(value_725, max(1, value_724 * 2))
                                    if value_722.capacity != value_724:
                                        value_722.owner = object()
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_726 = local_t2p_l3757_2a1483c944_134
                if value_726:
                    _stmt_stack.append([])
                    try:
                        value_727 = local_t2p_l3743_f95a2ebc6f_1.get()
                        _stmt_stack[-1].append(value_727)
                        value_728 = _storage._read_tag_722c8d56560652(value_727, _roots.operands[-1])
                        value_729 = value_728 == 4
                        if value_729:
                            _stmt_stack.append([])
                            try:
                                value_730 = local_t2p_l3742_3b1f60c196_0.get()
                                _stmt_stack[-1].append(value_730)
                                if value_730.tag != 7:
                                    raise PortableFault(1, None)
                                value_731 = value_730._read(0)
                                _stmt_stack[-1].append(value_731)
                                value_732 = _Cell(value_731)
                                _stmt_stack[-1].append(value_732)
                                value_733 = local_t2p_l3743_f95a2ebc6f_1.get()
                                _stmt_stack[-1].append(value_733)
                                if value_733.tag != 4:
                                    raise PortableFault(1, None)
                                value_734 = value_733._read(0)
                                value_735 = _Cell(value_734)
                                _stmt_stack[-1].append(value_735)
                                value_736 = unit_73e301235121.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_732, value_735)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_737 = local_t2p_l3749_ddf729d1cf_49
                        value_738 = value_737
                        if value_737:
                            value_739 = local_t2p_l3743_f95a2ebc6f_1.get()
                            _stmt_stack[-1].append(value_739)
                            value_740 = _storage._read_tag_722c8d56560652(value_739, _roots.operands[-1])
                            value_741 = value_740 == 4
                            value_738 = value_741
                        if value_738:
                            _stmt_stack.append([])
                            try:
                                value_742 = local_t2p_l3742_3b1f60c196_0.get()
                                _stmt_stack[-1].append(value_742)
                                if value_742.tag != 7:
                                    raise PortableFault(1, None)
                                value_743 = value_742._read(0)
                                _stmt_stack[-1].append(value_743)
                                value_744 = _Cell(value_743)
                                _stmt_stack[-1].append(value_744)
                                value_745 = local_t2p_l3743_f95a2ebc6f_1.get()
                                _stmt_stack[-1].append(value_745)
                                if value_745.tag != 4:
                                    raise PortableFault(1, None)
                                value_746 = value_745._read(0)
                                value_747 = _Cell(value_746)
                                _stmt_stack[-1].append(value_747)
                                value_748 = local_t2p_l3750_ca245db5a2_58
                                value_749 = _storage._copy_722c8d56560652(value_748, False)
                                _stmt_stack[-1].append(value_749)
                                value_750 = _Cell(value_749)
                                _stmt_stack[-1].append(value_750)
                                value_751 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_writeArgumentAlias_31640__e82919f517(state, value_744, value_747, value_750)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_752 = local_t2p_l3751_d7472ef9a3_64
                        value_753 = value_752
                        if value_752:
                            value_754 = local_t2p_l3752_44b396f017_74
                            value_755 = not (value_754)
                            value_753 = value_755
                        value_756 = value_753
                        if value_753:
                            value_757 = local_t2p_l3743_f95a2ebc6f_1.get()
                            _stmt_stack[-1].append(value_757)
                            value_758 = _storage._read_tag_722c8d56560652(value_757, _roots.operands[-1])
                            value_759 = value_758 == 4
                            value_756 = value_759
                        if value_756:
                            _stmt_stack.append([])
                            try:
                                value_760 = local_t2p_l3742_3b1f60c196_0.get()
                                _stmt_stack[-1].append(value_760)
                                if value_760.tag != 7:
                                    raise PortableFault(1, None)
                                value_761 = value_760._read(0)
                                _stmt_stack[-1].append(value_761)
                                value_762 = _Cell(value_761)
                                _stmt_stack[-1].append(value_762)
                                value_763 = local_t2p_l3743_f95a2ebc6f_1.get()
                                _stmt_stack[-1].append(value_763)
                                if value_763.tag != 4:
                                    raise PortableFault(1, None)
                                value_764 = value_763._read(0)
                                value_765 = _Cell(value_764)
                                _stmt_stack[-1].append(value_765)
                                value_766 = unit_73e301235121.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_762, value_765)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_767 = local_t2p_l3742_3b1f60c196_0.get()
                value_768 = _storage._copy_722c8d56560652(value_767, False)
                _roots.operands[0].append(value_768)
                return value_768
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

_linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1 = False
def fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, local_t2p_l3865_e200b06c18_0, local_t2p_l3866_5ccf54ee2d_1, local_t2p_l3867_e7565cc0e4_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1"
    global _linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1 = True
    with state._heap.frame(state, (local_t2p_l3865_e200b06c18_0, local_t2p_l3866_5ccf54ee2d_1, local_t2p_l3867_e7565cc0e4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3865_e200b06c18_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3866_5ccf54ee2d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3867_e7565cc0e4_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_6, value_9, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755 = False
def fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, local_t2p_l3978_27a17abb03_0, local_t2p_l3979_09aa3d56b4_1):
    "Generated function: fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755"
    global _linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755 = True
    with state._heap.frame(state, (local_t2p_l3978_27a17abb03_0, local_t2p_l3979_09aa3d56b4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3978_27a17abb03_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("default")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3980_581f2bddc1_7 = value_7
                _roots.scopes[-1].append(local_t2p_l3980_581f2bddc1_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3979_09aa3d56b4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("default")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3981_f7533ad76f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3981_f7533ad76f_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l3980_581f2bddc1_7
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 == 5
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l3981_f7533ad76f_13
                    value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                    value_21 = value_20 == 5
                    value_18 = value_21
                if value_18:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l3980_581f2bddc1_7
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_24)
                            _stmt_stack[-1].append(value_25)
                            local_t2p_l3982_61b35f3fc7_25 = _roots.bind(_Cell(value_25))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l3981_f7533ad76f_13
                            value_28 = _storage._copy_722c8d56560652(value_27, False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            local_t2p_l3983_71d9c1128d_30 = _roots.bind(_Cell(value_30))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3984_40f0d3ff2a_31 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_33 = local_t2p_l3984_40f0d3ff2a_31
                                        value_34 = local_t2p_l3983_71d9c1128d_30.get()
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        value_36 = len(value_35.cells)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        value_38 = float(value_37)
                                        value_39 = value_33 < value_38
                                        value_40 = value_39
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_40:
                                        break
                                    try:
                                        def value_41():
                                            nonlocal local_t2p_l3984_40f0d3ff2a_31
                                            with _roots.heap.statement_context:
                                                value_42 = local_t2p_l3982_61b35f3fc7_25.get()
                                                _stmt_stack[-1].append(value_42)
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = local_t2p_l3983_71d9c1128d_30.get()
                                                _stmt_stack[-1].append(value_44)
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = local_t2p_l3984_40f0d3ff2a_31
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
                                                value_50 = value_43.capacity
                                                try:
                                                    value_43.cells.append(_Cell(value_49))
                                                    value_51 = len(value_43.cells)
                                                    value_43.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                                    if value_43.capacity != value_50:
                                                        value_43.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_41()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_52():
                                            nonlocal local_t2p_l3984_40f0d3ff2a_31
                                            try:
                                                value_53 = local_t2p_l3984_40f0d3ff2a_31
                                                value_54 = value_53 + 1.0
                                                local_t2p_l3984_40f0d3ff2a_31 = value_54
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_52()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l3982_61b35f3fc7_25.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsStringOfUnits_161357____bcfe45a629(state, value_56)
                            _stmt_stack[-1].append(value_57)
                            _roots.operands[0].append(value_57)
                            return value_57
                        except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l3980_581f2bddc1_7
                value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                value_60 = value_59 == 4
                value_61 = value_60
                if not value_60:
                    value_62 = local_t2p_l3981_f7533ad76f_13
                    value_63 = _storage._read_tag_722c8d56560652(value_62, _roots.operands[-1])
                    value_64 = value_63 == 4
                    value_61 = value_64
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l3980_581f2bddc1_7
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_67)
                        value_69 = local_t2p_l3981_f7533ad76f_13
                        value_70 = _storage._copy_722c8d56560652(value_69, False)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_71)
                        value_73 = value_68 + value_72
                        value_74 = value_73
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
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
                value_76 = local_t2p_l3980_581f2bddc1_7
                value_77 = _storage._read_tag_722c8d56560652(value_76, _roots.operands[-1])
                value_78 = value_77 == 8
                value_79 = value_78
                if not value_78:
                    value_80 = local_t2p_l3981_f7533ad76f_13
                    value_81 = _storage._read_tag_722c8d56560652(value_80, _roots.operands[-1])
                    value_82 = value_81 == 8
                    value_79 = value_82
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_83 = _Cell("Add")
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l3980_581f2bddc1_7
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l3981_f7533ad76f_13
                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, value_83, value_86, value_89)
                        _stmt_stack[-1].append(value_90)
                        _roots.operands[0].append(value_90)
                        return value_90
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l3980_581f2bddc1_7
                value_92 = _storage._copy_722c8d56560652(value_91, False)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_93)
                value_95 = local_t2p_l3981_f7533ad76f_13
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_97)
                value_99 = value_94 + value_98
                value_100 = value_99
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                _stmt_stack[-1].append(value_101)
                _roots.operands[0].append(value_101)
                return value_101
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9 = False
def fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, local_t2p_l3993_6f50e87a91_0, local_t2p_l3994_9c532acf9c_1):
    "Generated function: fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9"
    global _linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9 = True
    with state._heap.frame(state, (local_t2p_l3993_6f50e87a91_0, local_t2p_l3994_9c532acf9c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3993_6f50e87a91_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l3994_9c532acf9c_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_11)
                    value_13 = not (value_12)
                    value_8 = value_13
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Sub")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3993_6f50e87a91_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3994_9c532acf9c_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, value_14, value_17, value_20)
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
                value_22 = local_t2p_l3993_6f50e87a91_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_24)
                value_26 = local_t2p_l3994_9c532acf9c_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_28)
                value_30 = value_25 - value_29
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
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

_linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22 = False
def fn_t2p_rt_core_ts_mathRound_379397____d048948f22(state, local_t2p_l4085_ac4baa924a_0, local_t2p_l4086_c47bb3c511_1):
    "Generated function: fn_t2p_rt_core_ts_mathRound_379397____d048948f22"
    global _linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathRound_379397____d048948f22 = True
    with state._heap.frame(state, (local_t2p_l4085_ac4baa924a_0, local_t2p_l4086_c47bb3c511_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4086_c47bb3c511_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_roundNumber_378849____cc1a4aa1f8(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c = False
def fn_t2p_rt_core_ts_mathLog_386792____1b409e751c(state, local_t2p_l4188_57a07224e6_0, local_t2p_l4189_d29c797048_1):
    "Generated function: fn_t2p_rt_core_ts_mathLog_386792____1b409e751c"
    global _linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathLog_386792____1b409e751c = True
    with state._heap.frame(state, (local_t2p_l4188_57a07224e6_0, local_t2p_l4189_d29c797048_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4189_d29c797048_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_7)
                local_t2p_l4190_c6f3de03d6_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4190_c6f3de03d6_8
                value_11 = value_10 == 0.0
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = -(1.0)
                        if 0.0 == 0.0:
                            value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
                        else:
                            value_13 = value_12 / 0.0
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        state._heap.poll()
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
                value_16 = local_t2p_l4190_c6f3de03d6_8
                value_17 = value_16 < 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        if 0.0 == 0.0:
                            value_18 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_18 = 0.0 / 0.0
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        state._heap.poll()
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
                value_21 = local_t2p_l4190_c6f3de03d6_8
                value_22 = local_t2p_l4190_c6f3de03d6_8
                value_23 = value_21 != value_22
                value_24 = value_23
                if not value_23:
                    value_25 = local_t2p_l4190_c6f3de03d6_8
                    if 0.0 == 0.0:
                        value_26 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_26 = 1.0 / 0.0
                    value_27 = value_25 == value_26
                    value_24 = value_27
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l4190_c6f3de03d6_8
                        value_29 = value_28
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        state._heap.poll()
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
                value_31 = local_t2p_l4190_c6f3de03d6_8
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf(state, value_32)
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_36,))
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

_linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7 = False
def fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7(state, local_t2p_l4202_8dcf1794ad_0, local_t2p_l4203_cdc76169cd_1):
    "Generated function: fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7"
    global _linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7, unit_4f29d38dbbfe, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7:
        from pcc_js.runtime.units.runtime_source import number_radix_df7785892e as unit_4f29d38dbbfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7 = True
    with state._heap.frame(state, (local_t2p_l4202_8dcf1794ad_0, local_t2p_l4203_cdc76169cd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4202_8dcf1794ad_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toString")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, value_5, value_6)
                local_t2p_l4204_c571535157_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4203_cdc76169cd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4205_92b1be2e19_12 = value_12
                _roots.scopes[-1].append(local_t2p_l4205_92b1be2e19_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4205_92b1be2e19_12
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                if value_16:
                    value_17 = 10.0
                else:
                    value_18 = local_t2p_l4205_92b1be2e19_12
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_20)
                    value_17 = value_21
                local_t2p_l4206_a283c9cde2_21 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l4206_a283c9cde2_21
                value_24 = value_23 < 2.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l4206_a283c9cde2_21
                    value_27 = value_26 > 36.0
                    value_25 = value_27
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_28 = fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("toString() radix argument must be between 2 and 36")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_32)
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
                value_34 = local_t2p_l4206_a283c9cde2_21
                value_35 = value_34 == 10.0
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l4204_c571535157_7
                    value_38 = local_t2p_l4204_c571535157_7
                    value_39 = value_37 != value_38
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l4204_c571535157_7
                    if 0.0 == 0.0:
                        value_42 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_42 = 1.0 / 0.0
                    value_43 = value_41 == value_42
                    value_40 = value_43
                value_44 = value_40
                if not value_40:
                    value_45 = local_t2p_l4204_c571535157_7
                    value_46 = -(1.0)
                    if 0.0 == 0.0:
                        value_47 = float('nan') if value_46 == 0.0 or math.isnan(value_46) else math.copysign(float('inf'), value_46 * math.copysign(1.0, 0.0))
                    else:
                        value_47 = value_46 / 0.0
                    value_48 = value_45 == value_47
                    value_44 = value_48
                value_49 = value_44
                if not value_44:
                    value_50 = local_t2p_l4204_c571535157_7
                    value_51 = value_50 == 0.0
                    value_49 = value_51
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l4204_c571535157_7
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        state._heap.poll()
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_55)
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
                value_59 = local_t2p_l4204_c571535157_7
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l4206_a283c9cde2_21
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3(state, value_60, value_62)
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                _stmt_stack[-1].append(value_65)
                state._heap.poll()
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4 = False
def fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4(state):
    "Generated function: fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4"
    global _linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0):
                                return unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216), (state, ))
                        value_2 = _roots.keep(value_1())
                        value_3 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_2))
                        local_t2p_l71352_77c570d7dd_3 = _roots.bind(_Cell(value_3))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l71352_77c570d7dd_3)
                    value_6 = value_5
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc = False
def fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc(state):
    "Generated function: fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc"
    global _linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setClassCache_14957___ini_7fa22b53cc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348 = False
def fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348(state):
    "Generated function: fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348"
    global _linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_scopeCompiler_76515___ini_d6a0864348 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_1()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_noScopeCompiler_76431____6b00166fc5), (state, ))
                value_2 = _roots.keep(value_1())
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

_linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616 = False
def fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616(state):
    "Generated function: fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616"
    global _linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_regExpHooks_164387___init_949ce23616 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_1()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_5()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_7()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
                        value_8 = _roots.keep(value_7())
                        def value_9():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_9()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
                        value_10 = _roots.keep(value_9())
                        def value_11():
                            def invoke(argument0, argument1):
                                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_11()
                            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_regExpUnlinked_164249____91aaeee2ef), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_RegExpHooks_164122____20a64bd140(value_2, value_4, value_6, value_8, value_10, value_12))
                        local_t2p_l71369_a6ed0d90db_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l71369_a6ed0d90db_13)
                    value_16 = value_15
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_ignorableRanges_189416____646f77f041(state):
    "Generated function: fn_t2p_rt_core_ts_ignorableRanges_189416____646f77f041"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71374_db3cd31a91_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71374_db3cd31a91_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2 = False
def fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_272839_done___ini_e4092a25e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_272839____1098666691(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618 = False
def fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_274809____6bb29511c6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b = False
def fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275471_done___ini_731bcf3b2b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275471____352626e267(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129 = False
def fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_276416_done___ini_86d5f58129 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_276416____a65b513386(state)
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

_linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481 = False
def fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481(state):
    "Generated function: fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481"
    global _linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefClassCache_294107__4089a83481 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_realmExitInstalled_404786_6b46562c4e(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmExitInstalled_404786_6b46562c4e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4 = False
def fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408485____01c9b30e15(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839 = False
def fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_408669_done___ini_d3c79f4839 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_408669____91ea17ad9b(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5083b5a6fc(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5083b5a6fc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0bd393aa4f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0bd393aa4f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0bd393aa4f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0bd393aa4f, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0bd393aa4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0bd393aa4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_moduleFunctionValues_7135_0bd4664ade(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0000aee5a3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0000aee5a3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0000aee5a3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0000aee5a3, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0000aee5a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0000aee5a3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_272702_done___ini_6f9c444a31(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_65d5629905 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_65d5629905(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_65d5629905"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_65d5629905, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_65d5629905:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_65d5629905 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0d53736c53 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0d53736c53(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0d53736c53"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0d53736c53, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0d53736c53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0d53736c53 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_275369_done___ini_a6d7bff43a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7799bb5fba = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7799bb5fba(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7799bb5fba"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7799bb5fba, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7799bb5fba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7799bb5fba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_weakRefTargets_294036___i_947c571e14(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77e4a357d0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77e4a357d0(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77e4a357d0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77e4a357d0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77e4a357d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77e4a357d0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_realmJobFinalizers_404650_51b8e44f86(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_91458b0dad = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_91458b0dad(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_91458b0dad"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_91458b0dad, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_91458b0dad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_91458b0dad = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ced06f532f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ced06f532f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ced06f532f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ced06f532f, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ced06f532f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ced06f532f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503(state)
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
