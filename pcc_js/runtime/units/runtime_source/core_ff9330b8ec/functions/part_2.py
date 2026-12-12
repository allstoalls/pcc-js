# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2 = False
def fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2(state, local_t2p_l657_7d4f4a1a81_0, local_t2p_l658_63d3135f75_1, local_t2p_l659_baca5b472a_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2"
    global _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nativeCallableMetadata_10_2bc8192cf2 = True
    with state._heap.frame(state, (local_t2p_l657_7d4f4a1a81_0, local_t2p_l658_63d3135f75_1, local_t2p_l659_baca5b472a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l659_baca5b472a_2.get()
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
                value_10 = local_t2p_l657_7d4f4a1a81_0.get()
                if value_10.tag != 6:
                    raise PortableFault(1, None)
                value_11 = value_10._read(0)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = _storage._copy_798546d244897c(value_13, False)
                local_t2p_l660_4f8a1c8e3f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l660_4f8a1c8e3f_14
                value_18 = _storage._read_tag_798546d244897c(value_16, _stmt_stack[-1])
                value_19 = value_18 != 4
                if value_19:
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
                        value_20 = _Vector([], 0)
                        local_t2p_l661_e945fede9b_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l661_e945fede9b_20)
                    value_23 = value_22
                local_t2p_l662_a458eb8ed8_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25.tag != 6:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("length")
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l659_baca5b472a_2.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_27, value_28, value_32, value_33, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_37)
                if value_37.tag != 6:
                    raise PortableFault(1, None)
                value_38 = value_37._read(0)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("name")
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l658_63d3135f75_1.get()
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_39, value_40, value_44, value_45, value_46, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_49)
                if value_49.tag != 6:
                    raise PortableFault(1, None)
                value_50 = value_49._read(0)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("length")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_51, value_52)
                local_t2p_l663_97fcd78a94_53 = value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_55)
                if value_55.tag != 6:
                    raise PortableFault(1, None)
                value_56 = value_55._read(0)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("name")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_57, value_58)
                local_t2p_l664_0e5f0726fa_59 = value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l662_a458eb8ed8_23.get()
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_63)
                if value_63.tag != 6:
                    raise PortableFault(1, None)
                value_64 = value_63._read(0)
                _stmt_stack[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l663_97fcd78a94_53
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
                _stmt_stack[-1].append(value_71)
                value_72 = value_62.capacity
                try:
                    value_62.cells.append(_Cell(value_71))
                    value_73 = len(value_62.cells)
                    value_62.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                    if value_62.capacity != value_72:
                        value_62.owner = object()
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
                value_74 = local_t2p_l662_a458eb8ed8_23.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_76)
                if value_76.tag != 6:
                    raise PortableFault(1, None)
                value_77 = value_76._read(0)
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
                _stmt_stack[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l664_0e5f0726fa_59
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
                value_85 = value_75.capacity
                try:
                    value_75.cells.append(_Cell(value_84))
                    value_86 = len(value_75.cells)
                    value_75.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                    if value_75.capacity != value_85:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l665_f03452befc_86 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_88 = local_t2p_l665_f03452befc_86
                            value_89 = local_t2p_l657_7d4f4a1a81_0.get()
                            if value_89.tag != 6:
                                raise PortableFault(1, None)
                            value_90 = value_89._read(0)
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_92 = (value_91._fields[3].get() if value_91._addressed & (1 << 3) else value_91._fields[3])
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            value_94 = len(value_93.cells)
                            value_95 = int(value_94) & ((1 << 64) - 1)
                            value_96 = float(value_95)
                            value_97 = value_88 < value_96
                            value_98 = value_97
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_98:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_99 = local_t2p_l657_7d4f4a1a81_0.get()
                                    if value_99.tag != 6:
                                        raise PortableFault(1, None)
                                    value_100 = value_99._read(0)
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100.get()
                                    value_102 = (value_101._fields[3].get() if value_101._addressed & (1 << 3) else value_101._fields[3])
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_103 = value_102.get()
                                    value_104 = local_t2p_l665_f03452befc_86
                                    value_105 = value_104
                                    if math.isnan(value_105):
                                        value_105 = 0
                                    elif math.isinf(value_105):
                                        value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                    else:
                                        value_105 = int(value_105)
                                    value_106 = int(value_105) & ((1 << 64) - 1)
                                    if value_106 < 0 or value_106 >= len(value_103.cells):
                                        raise PortableFault(1, None)
                                    value_107 = value_103.cells[value_106].get()
                                    local_t2p_l666_e16dd55cc3_107 = _roots.bind(_Cell(value_107))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_109 = local_t2p_l666_e16dd55cc3_107.get()
                                    _stmt_stack[-1].append(value_109)
                                    if value_109 is None:
                                        raise PortableFault(1, None)
                                    value_110 = value_109.get()
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("length")
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_113, value_114)
                                    value_116 = not (value_115)
                                    value_117 = value_116
                                    if value_116:
                                        value_118 = local_t2p_l666_e16dd55cc3_107.get()
                                        _stmt_stack[-1].append(value_118)
                                        if value_118 is None:
                                            raise PortableFault(1, None)
                                        value_119 = value_118.get()
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = (value_119._fields[0].get() if value_119._addressed & (1 << 0) else value_119._fields[0])
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell("name")
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, value_122, value_123)
                                        value_125 = not (value_124)
                                        value_117 = value_125
                                    if value_117:
                                        def value_126():
                                            nonlocal local_t2p_l663_97fcd78a94_53, local_t2p_l664_0e5f0726fa_59, local_t2p_l665_f03452befc_86
                                            with _roots.heap.statement_context:
                                                value_127 = local_t2p_l662_a458eb8ed8_23.get()
                                                _stmt_stack[-1].append(value_127)
                                                if value_127 is None:
                                                    raise PortableFault(1, None)
                                                value_128 = value_127.get()
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = local_t2p_l666_e16dd55cc3_107.get()
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = value_128.capacity
                                                try:
                                                    value_128.cells.append(_Cell(value_129))
                                                    value_131 = len(value_128.cells)
                                                    value_128.capacity = value_130 if value_131 <= value_130 else max(value_131, max(1, value_130 * 2))
                                                    if value_128.capacity != value_130:
                                                        value_128.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_126()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_132 = local_t2p_l665_f03452befc_86
                                value_133 = value_132 + 1.0
                                local_t2p_l665_f03452befc_86 = value_133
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
                value_134 = local_t2p_l657_7d4f4a1a81_0.get()
                _stmt_stack[-1].append(value_134)
                if value_134.tag != 6:
                    raise PortableFault(1, None)
                value_135 = value_134._read(0)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l662_a458eb8ed8_23.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_136, value_138)
            except (_Return, _Thrown) as _stmt_error:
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
                value_140 = None
                try:
                    value_142 = local_t2p_l657_7d4f4a1a81_0.get()
                    if value_142.tag != 6:
                        raise PortableFault(1, None)
                    value_143 = value_142._read(0)
                    if value_143 is None:
                        raise PortableFault(1, None)
                    value_144 = value_143.get()
                    value_141 = value_144
                except PortableFault as value_145:
                    value_140 = value_145
                    value_141 = None
                value_146 = local_t2p_l658_63d3135f75_1.get()
                value_147 = _Cell(value_146)
                value_148 = local_t2p_l660_4f8a1c8e3f_14
                if value_148.tag != 4:
                    raise PortableFault(1, None)
                value_149 = value_148.cells[1].get()
                value_150 = _Cell(value_149)
                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [value_147, value_150])
                if value_140 is not None:
                    raise value_140
                value_141._cell(5).value = _storage._store_798546d244897c(value_141._cell(5).value, value_151)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1 = False
def fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1"
    global _linked_fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1 = True
    with state._heap.frame(state, (local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        if not _stmt_heap.force_collection:
            if _descriptor_index.define_string(local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, (local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5)):
                _stmt_heap.poll()
                return None
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l789_b9b5eeef75_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l790_c854a6275b_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l791_77a3dcc44d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l792_e80decd9ae_3.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l793_344a959441_4.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l794_27b0d47a26_5.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_8, value_12, value_15, value_17, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17 = False
def fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17(state, local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17"
    global _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_5078_285c64cb17 = True
    with state._heap.frame(state, (local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l967_d5ebaad8cd_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                value_7 = _storage._copy_798546d244897c(value_6, False)
                local_t2p_l970_28eefd140d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l970_28eefd140d_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l970_28eefd140d_7
                value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                value_12 = value_11 != 3
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: missing array descriptor storage")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l968_65a52202e9_1.get()
                value_16 = local_t2p_l970_28eefd140d_7
                if value_16.tag != 3:
                    raise PortableFault(1, None)
                value_17 = value_16.cells[0].get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_15 < value_21
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l970_28eefd140d_7
                    if value_24.tag != 3:
                        raise PortableFault(1, None)
                    value_25 = value_24.cells[1].get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_27 = local_t2p_l968_65a52202e9_1.get()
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
                    value_23 = value_30
                local_t2p_l971_7d5ffef7e2_30 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l971_7d5ffef7e2_30
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l969_1e297a988f_2.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                    value_37 = not (value_36)
                    value_33 = value_37
                value_38 = value_33
                if value_33:
                    value_39 = local_t2p_l969_1e297a988f_2.get()
                    _stmt_stack[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = (value_40._fields[5].get() if value_40._addressed & (1 << 5) else value_40._fields[5])
                    value_38 = value_41
                value_42 = value_38
                if value_38:
                    value_43 = local_t2p_l969_1e297a988f_2.get()
                    _stmt_stack[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = (value_44._fields[6].get() if value_44._addressed & (1 << 6) else value_44._fields[6])
                    value_46 = local_t2p_l970_28eefd140d_7
                    if value_46.tag != 3:
                        raise PortableFault(1, None)
                    value_47 = value_46.cells[2].get()
                    _stmt_stack[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                    value_50 = not (value_49)
                    value_51 = value_45 == value_50
                    value_42 = value_51
                value_52 = value_42
                if value_42:
                    value_53 = local_t2p_l969_1e297a988f_2.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = (value_54._fields[7].get() if value_54._addressed & (1 << 7) else value_54._fields[7])
                    value_56 = local_t2p_l970_28eefd140d_7
                    if value_56.tag != 3:
                        raise PortableFault(1, None)
                    value_57 = value_56.cells[2].get()
                    _stmt_stack[-1].append(value_57)
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                    value_60 = not (value_59)
                    value_61 = value_55 == value_60
                    value_52 = value_61
                if value_52:
                    try:
                        value_62 = None
                        try:
                            value_64 = local_t2p_l970_28eefd140d_7
                            if value_64.tag != 3:
                                raise PortableFault(1, None)
                            value_65 = value_64.cells[0].get()
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_63 = value_66
                        except PortableFault as value_67:
                            value_62 = value_67
                            value_63 = None
                        value_68 = local_t2p_l968_65a52202e9_1.get()
                        value_69 = value_68
                        if math.isnan(value_69):
                            value_69 = 0
                        elif math.isinf(value_69):
                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                        else:
                            value_69 = int(value_69)
                        value_70 = int(value_69) & ((1 << 64) - 1)
                        value_71 = local_t2p_l969_1e297a988f_2.get()
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                        if value_62 is not None:
                            raise value_62
                        if value_70 < 0 or value_70 >= len(value_63.cells):
                            raise PortableFault(1, None)
                        value_63.cells[value_70].value = _storage._store_37f69ecb266d05(value_63.cells[value_70].value, value_74)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l971_7d5ffef7e2_30
                        if value_75:
                            try:
                                value_76 = None
                                try:
                                    value_78 = local_t2p_l970_28eefd140d_7
                                    if value_78.tag != 3:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.cells[1].get()
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    value_77 = value_80
                                except PortableFault as value_81:
                                    value_76 = value_81
                                    value_77 = None
                                value_82 = local_t2p_l968_65a52202e9_1.get()
                                value_83 = value_82
                                if math.isnan(value_83):
                                    value_83 = 0
                                elif math.isinf(value_83):
                                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                else:
                                    value_83 = int(value_83)
                                value_84 = int(value_83) & ((1 << 64) - 1)
                                if value_76 is not None:
                                    raise value_76
                                if value_84 < 0 or value_84 >= len(value_77.cells):
                                    raise PortableFault(1, None)
                                value_77.cells[value_84].value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = None
                                try:
                                    value_87 = local_t2p_l970_28eefd140d_7
                                    if value_87.tag != 3:
                                        raise PortableFault(1, None)
                                    value_88 = value_87.cells[0].get()
                                    _stmt_stack[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_86 = value_89
                                except PortableFault as value_90:
                                    value_85 = value_90
                                    value_86 = None
                                value_91 = local_t2p_l968_65a52202e9_1.get()
                                value_92 = value_91
                                if math.isnan(value_92):
                                    value_92 = 0
                                elif math.isinf(value_92):
                                    value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                else:
                                    value_92 = int(value_92)
                                value_93 = int(value_92) & ((1 << 64) - 1)
                                value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _stmt_stack[-1].append(value_94)
                                if value_85 is not None:
                                    raise value_85
                                if value_93 < 0 or value_93 >= len(value_86.cells):
                                    raise PortableFault(1, None)
                                value_86.cells[value_93].value = _storage._store_37f69ecb266d05(value_86.cells[value_93].value, value_94)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_95 = local_t2p_l967_d5ebaad8cd_0.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        with _roots.heap.scope_context:
                            try:
                                value_97 = local_t2p_l968_65a52202e9_1.get()
                                local_t2p_l972_aad8dd7193_97 = value_97
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_99 = local_t2p_l972_aad8dd7193_97
                            value_100 = value_99 == 0.0
                            if value_100:
                                value_101 = "0"
                            else:
                                value_102 = local_t2p_l972_aad8dd7193_97
                                value_103 = _roots.keep(_t2p_float_text(value_102, 64, "Decimal"))
                                value_101 = value_103
                            value_104 = _roots.keep(value_101)
                        value_105 = "" + value_104
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_96, value_106)
                        local_t2p_l973_88efa1536a_107 = value_107
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l973_88efa1536a_107
                        value_110 = value_109 < 0.0
                        if value_110:
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l967_d5ebaad8cd_0.get()
                                _stmt_stack[-1].append(value_111)
                                if value_111 is None:
                                    raise PortableFault(1, None)
                                value_112 = value_111.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = (value_112._fields[3].get() if value_112._addressed & (1 << 3) else value_112._fields[3])
                                _stmt_stack[-1].append(value_113)
                                if value_113 is None:
                                    raise PortableFault(1, None)
                                value_114 = value_113.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l969_1e297a988f_2.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = value_114.capacity
                                try:
                                    value_114.cells.append(_Cell(value_115))
                                    value_117 = len(value_114.cells)
                                    value_114.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                                    if value_114.capacity != value_116:
                                        value_114.owner = object()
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
                            try:
                                value_118 = None
                                try:
                                    value_120 = local_t2p_l967_d5ebaad8cd_0.get()
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120.get()
                                    value_122 = (value_121._fields[3].get() if value_121._addressed & (1 << 3) else value_121._fields[3])
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.get()
                                    value_119 = value_123
                                except PortableFault as value_124:
                                    value_118 = value_124
                                    value_119 = None
                                value_125 = local_t2p_l973_88efa1536a_107
                                value_126 = value_125
                                if math.isnan(value_126):
                                    value_126 = 0
                                elif math.isinf(value_126):
                                    value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                else:
                                    value_126 = int(value_126)
                                value_127 = int(value_126) & ((1 << 64) - 1)
                                value_128 = local_t2p_l969_1e297a988f_2.get()
                                if value_118 is not None:
                                    raise value_118
                                if value_127 < 0 or value_127 >= len(value_119.cells):
                                    raise PortableFault(1, None)
                                value_119.cells[value_127].value = value_128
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
                        value_129 = None
                        try:
                            value_131 = local_t2p_l970_28eefd140d_7
                            if value_131.tag != 3:
                                raise PortableFault(1, None)
                            value_132 = value_131.cells[2].get()
                            if value_132 is None:
                                raise PortableFault(1, None)
                            value_133 = value_132.get()
                            value_130 = value_133
                        except PortableFault as value_134:
                            value_129 = value_134
                            value_130 = None
                        if value_129 is not None:
                            raise value_129
                        value_130._cell(1).value = False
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
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l968_65a52202e9_1.get()
                value_136 = local_t2p_l970_28eefd140d_7
                if value_136.tag != 3:
                    raise PortableFault(1, None)
                value_137 = value_136.cells[2].get()
                _stmt_stack[-1].append(value_137)
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                _stmt_stack[-1].append(value_138)
                value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                value_140 = value_135 >= value_139
                if value_140:
                    try:
                        value_141 = None
                        try:
                            value_143 = local_t2p_l970_28eefd140d_7
                            if value_143.tag != 3:
                                raise PortableFault(1, None)
                            value_144 = value_143.cells[2].get()
                            if value_144 is None:
                                raise PortableFault(1, None)
                            value_145 = value_144.get()
                            value_142 = value_145
                        except PortableFault as value_146:
                            value_141 = value_146
                            value_142 = None
                        value_147 = local_t2p_l968_65a52202e9_1.get()
                        value_148 = value_147 + 1.0
                        if value_141 is not None:
                            raise value_141
                        value_142._cell(0).value = value_148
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

_linked_fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31 = False
def fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31(state, local_t2p_l977_5ddcbbd744_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31"
    global _linked_fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31, unit_232313f05355, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArrayHoles_52559____87d519cc31 = True
    with state._heap.frame(state, (local_t2p_l977_5ddcbbd744_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l977_5ddcbbd744_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isIntegral_45426____b4bb1d0623(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l977_5ddcbbd744_0.get()
                    value_8 = value_7 < 0.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l977_5ddcbbd744_0.get()
                    value_11 = value_10 > 4294967295.0
                    value_9 = value_11
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_16)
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
                value_18 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l978_83591d0c96_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l978_83591d0c96_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l979_34bd622c05_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l979_34bd622c05_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l977_5ddcbbd744_0.get()
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(value_32, False, False, False, True)
                        local_t2p_l980_a8ab78fe8b_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l980_a8ab78fe8b_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, [value_26, value_31, value_37])
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_21, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_41)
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

_linked_fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2 = False
def fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, local_t2p_l1002_a29de88e82_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2"
    global _linked_fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2 = True
    with state._heap.frame(state, (local_t2p_l1002_a29de88e82_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1002_a29de88e82_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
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
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1002_a29de88e82_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 6:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 == 1
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1002_a29de88e82_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("IsArray")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = fn_t2p_rt_core_ts_jsIsArray_54837____a4f15f1af2(state, value_20)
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
            try:
                value_22 = local_t2p_l1002_a29de88e82_0.get()
                if value_22.tag != 6:
                    raise PortableFault(1, None)
                value_23 = value_22._read(0)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                value_27 = _storage._read_tag_798546d244897c(value_25, None)
                value_28 = value_27 == 3
                return value_28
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

_linked_fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86 = False
def fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86(state, local_t2p_l1013_78f7c393d1_0, local_t2p_l1014_c613cca9a6_1):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86"
    global _linked_fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsFunctionNew_57321____cff3095c86 = True
    with state._heap.frame(state, (local_t2p_l1013_78f7c393d1_0, local_t2p_l1014_c613cca9a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1013_78f7c393d1_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1014_c613cca9a6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, [value_8, value_10])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_6, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = value_13
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_14,))
                _stmt_stack[-1].append(value_15)
                local_t2p_l1015_0e45ce844a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1015_0e45ce844a_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1015_0e45ce844a_15
                if value_17.tag != 6:
                    raise PortableFault(1, None)
                value_18 = value_17._read(0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("name")
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1013_78f7c393d1_0.get()
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_19, value_20, value_24, value_25, value_26, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l1015_0e45ce844a_15
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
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

_linked_fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3 = False
def fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, local_t2p_l1133_0ef4a9882e_0, local_t2p_l1134_0760a10d62_1, local_t2p_l1135_2adecf0759_2):
    "Generated function: fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3"
    global _linked_fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3 = True
    with state._heap.frame(state, (local_t2p_l1133_0ef4a9882e_0, local_t2p_l1134_0760a10d62_1, local_t2p_l1135_2adecf0759_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1133_0ef4a9882e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 6
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l1133_0ef4a9882e_0.get()
                            if value_7.tag != 6:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                            value_11 = _storage._copy_798546d244897c(value_10, False)
                            local_t2p_l1136_47c7ec5d96_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l1136_47c7ec5d96_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1136_47c7ec5d96_11
                            value_15 = _storage._read_tag_798546d244897c(value_13, _stmt_stack[-1])
                            value_16 = value_15 == 1
                            value_17 = value_16
                            if value_16:
                                value_18 = local_t2p_l1136_47c7ec5d96_11
                                if value_18.tag != 1:
                                    raise PortableFault(1, None)
                                value_19 = value_18.cells[0].get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                                value_17 = value_21
                            if value_17:
                                _stmt_stack.append([])
                                try:
                                    value_22 = local_t2p_l1133_0ef4a9882e_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l1134_0760a10d62_1.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyCall_174232____bb162a35e8(state, value_24, value_27, value_29)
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
                            value_31 = local_t2p_l1136_47c7ec5d96_11
                            value_33 = _storage._read_tag_798546d244897c(value_31, _stmt_stack[-1])
                            value_34 = value_33 == 4
                            if value_34:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l1136_47c7ec5d96_11
                                    if value_35.tag != 4:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.cells[1].get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1134_0760a10d62_1.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_36.invoke(value_38, value_39)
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
                            value_41 = local_t2p_l1136_47c7ec5d96_11
                            value_43 = _storage._read_tag_798546d244897c(value_41, _stmt_stack[-1])
                            value_44 = value_43 == 5
                            if value_44:
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l1136_47c7ec5d96_11
                                    if value_45.tag != 5:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.cells[1].get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l1133_0ef4a9882e_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l1134_0760a10d62_1.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_52)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_46.invoke(value_48, value_49, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    _roots.operands[0].append(value_53)
                                    return value_53
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_54 = local_t2p_l1136_47c7ec5d96_11
                            value_56 = _storage._read_tag_798546d244897c(value_54, _stmt_stack[-1])
                            value_57 = value_56 == 6
                            if value_57:
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l1136_47c7ec5d96_11
                                    if value_58.tag != 6:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.cells[0].get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l1136_47c7ec5d96_11
                                    if value_62.tag != 6:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.cells[1].get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l1136_47c7ec5d96_11
                                    if value_66.tag != 6:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.cells[2].get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_boundArguments_156059____fc434b73dd(state, value_68, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_61, value_65, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    _roots.operands[0].append(value_73)
                                    return value_73
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_74 = local_t2p_l1136_47c7ec5d96_11
                            value_76 = _storage._read_tag_798546d244897c(value_74, _stmt_stack[-1])
                            value_77 = value_76 == 7
                            if value_77:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l1136_47c7ec5d96_11
                                    if value_78.tag != 7:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.cells[1].get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l1134_0760a10d62_1.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_82)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_79.invoke(value_81, value_82)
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
                            value_84 = local_t2p_l1136_47c7ec5d96_11
                            value_86 = _storage._read_tag_798546d244897c(value_84, _stmt_stack[-1])
                            value_87 = value_86 == 8
                            if value_87:
                                _stmt_stack.append([])
                                try:
                                    value_88 = _Cell("t2p: dynamic function construction needs runtime source compilation")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    _roots.operands[0].append(value_89)
                                    return value_89
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_90 = local_t2p_l1136_47c7ec5d96_11
                            value_92 = _storage._read_tag_798546d244897c(value_90, _stmt_stack[-1])
                            value_93 = value_92 == 9
                            if value_93:
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l1136_47c7ec5d96_11
                                    if value_94.tag != 9:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.cells[1].get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = local_t2p_l1134_0760a10d62_1.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_98)
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_95.invoke(value_97, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    _roots.operands[0].append(value_99)
                                    return value_99
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_100 = local_t2p_l1136_47c7ec5d96_11
                            value_102 = _storage._read_tag_798546d244897c(value_100, _stmt_stack[-1])
                            value_103 = value_102 == 10
                            if value_103:
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l1136_47c7ec5d96_11
                                    if value_104.tag != 10:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.cells[1].get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l1134_0760a10d62_1.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l1135_2adecf0759_2.get()
                                    _stmt_stack[-1].append(value_108)
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_105.invoke(value_107, value_108)
                                    _stmt_stack[-1].append(value_109)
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
                            value_110 = local_t2p_l1136_47c7ec5d96_11
                            value_112 = _storage._read_tag_798546d244897c(value_110, _stmt_stack[-1])
                            value_113 = value_112 == 11
                            if value_113:
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l1133_0ef4a9882e_0.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _storage._equal_37f69ecb266d05(value_115, value_117)
                                    value_119 = value_118
                                    if not value_118:
                                        value_120 = local_t2p_l1133_0ef4a9882e_0.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = state.global_t2p_rt_core_ts_typeErrorClassCache_11942_c03ecd0629.get()
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _storage._equal_37f69ecb266d05(value_121, value_123)
                                        value_119 = value_124
                                    value_125 = value_119
                                    if not value_119:
                                        value_126 = local_t2p_l1133_0ef4a9882e_0.get()
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _storage._copy_37f69ecb266d05(value_126, False)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.get()
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _storage._equal_37f69ecb266d05(value_127, value_129)
                                        value_125 = value_130
                                    value_131 = value_125
                                    if not value_125:
                                        value_132 = local_t2p_l1133_0ef4a9882e_0.get()
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _storage._equal_37f69ecb266d05(value_133, value_135)
                                        value_131 = value_136
                                    value_137 = value_131
                                    if not value_131:
                                        value_138 = local_t2p_l1133_0ef4a9882e_0.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.get()
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _storage._copy_37f69ecb266d05(value_140, False)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _storage._equal_37f69ecb266d05(value_139, value_141)
                                        value_137 = value_142
                                    if value_137:
                                        def value_143():
                                            with _roots.heap.statement_context:
                                                value_144 = local_t2p_l1133_0ef4a9882e_0.get()
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = local_t2p_l1135_2adecf0759_2.get()
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = _Cell(value_147)
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_146, value_148)
                                                _stmt_stack[-1].append(value_149)
                                                _roots.operands[0].append(value_149)
                                                return (value_149,)
                                        _forwarded = value_143()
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
                                    value_150 = local_t2p_l1136_47c7ec5d96_11
                                    if value_150.tag != 11:
                                        raise PortableFault(1, None)
                                    value_151 = value_150.cells[0].get()
                                    value_152 = "Class constructor " + value_151
                                    value_153 = value_152 + " cannot be invoked without 'new'"
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_154)
                                    _stmt_stack[-1].append(value_155)
                                    _roots.operands[0].append(value_155)
                                    return value_155
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l1133_0ef4a9882e_0.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_158)
                value_160 = "" + value_159
                value_161 = value_160 + " is not a function"
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_162)
                _stmt_stack[-1].append(value_163)
                _roots.operands[0].append(value_163)
                return value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8 = False
def fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, local_t2p_l1142_1894439895_0, local_t2p_l1143_8eebfb4069_1, local_t2p_l1144_c87b11c899_2):
    "Generated function: fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8"
    global _linked_fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8, unit_8bbb157562b1, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8 = True
    with state._heap.frame(state, (local_t2p_l1142_1894439895_0, local_t2p_l1143_8eebfb4069_1, local_t2p_l1144_c87b11c899_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1142_1894439895_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1143_8eebfb4069_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1142_1894439895_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1143_8eebfb4069_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1144_c87b11c899_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallMember_73982____d9e8ca1db2(state, value_10, value_13, value_15, value_17)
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

_linked_fn_t2p_rt_core_ts_constructWith_78088____c8d487949e = False
def fn_t2p_rt_core_ts_constructWith_78088____c8d487949e(state, local_t2p_l1172_1d2f792765_0, local_t2p_l1173_1088a66643_1, local_t2p_l1174_300cd6e339_2, local_t2p_l1175_28e549dce9_3):
    "Generated function: fn_t2p_rt_core_ts_constructWith_78088____c8d487949e"
    global _linked_fn_t2p_rt_core_ts_constructWith_78088____c8d487949e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_constructWith_78088____c8d487949e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_constructWith_78088____c8d487949e = True
    with state._heap.frame(state, (local_t2p_l1172_1d2f792765_0, local_t2p_l1173_1088a66643_1, local_t2p_l1174_300cd6e339_2, local_t2p_l1175_28e549dce9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1172_1d2f792765_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1175_28e549dce9_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36(state, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1176_0132ea759c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1176_0132ea759c_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1174_300cd6e339_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1176_0132ea759c_11
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1173_1088a66643_1.get()
                _stmt_stack[-1].append(value_16)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_17 = value_13.invoke(value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l1177_430b8f22ad_17 = value_17
                _roots.scopes[-1].append(local_t2p_l1177_430b8f22ad_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l1177_430b8f22ad_17
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 == 6
                if value_21:
                    value_23 = local_t2p_l1177_430b8f22ad_17
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l1176_0132ea759c_11
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_22 = value_26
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

_linked_fn_t2p_rt_core_ts_jsSuperConstructValue_794_0d421cf5d6 = False
def fn_t2p_rt_core_ts_jsSuperConstructValue_794_0d421cf5d6(state, local_t2p_l1182_251035fd7c_0, local_t2p_l1183_8fe28f77ba_1, local_t2p_l1184_b10d0301a2_2, local_t2p_l1185_7b73861719_3):
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructValue_794_0d421cf5d6"
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_794_0d421cf5d6, unit_73e301235121, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_794_0d421cf5d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_794_0d421cf5d6 = True
    with state._heap.frame(state, (local_t2p_l1182_251035fd7c_0, local_t2p_l1183_8fe28f77ba_1, local_t2p_l1184_b10d0301a2_2, local_t2p_l1185_7b73861719_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1182_251035fd7c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_requireConstructBody_7464_771427c002(state, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1185_7b73861719_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1182_251035fd7c_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1182_251035fd7c_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 6
                if value_19:
                    with _roots.heap.scope_context:
                        try:
                            value_20 = local_t2p_l1182_251035fd7c_0.get()
                            if value_20.tag != 6:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                            value_24 = _storage._copy_798546d244897c(value_23, False)
                            local_t2p_l1186_950a6d2e5f_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l1186_950a6d2e5f_24)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l1186_950a6d2e5f_24
                            value_28 = _storage._read_tag_798546d244897c(value_26, _stmt_stack[-1])
                            value_29 = value_28 == 11
                            if value_29:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_30 = local_t2p_l1186_950a6d2e5f_24
                                        if value_30.tag != 11:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.cells[1].get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l1183_8fe28f77ba_1.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l1184_b10d0301a2_2.get()
                                        _stmt_stack[-1].append(value_34)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_31.invoke(value_33, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        local_t2p_l1187_2a81d63ded_35 = value_35
                                        _roots.scopes[-1].append(local_t2p_l1187_2a81d63ded_35)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = local_t2p_l1187_2a81d63ded_35
                                        value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                                        value_39 = value_38 == 6
                                        if value_39:
                                            value_41 = local_t2p_l1187_2a81d63ded_35
                                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                            _stmt_stack[-1].append(value_42)
                                            value_40 = value_42
                                        else:
                                            value_43 = local_t2p_l1183_8fe28f77ba_1.get()
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                            _stmt_stack[-1].append(value_44)
                                            value_40 = value_44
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
                            value_45 = local_t2p_l1186_950a6d2e5f_24
                            value_47 = _storage._read_tag_798546d244897c(value_45, _stmt_stack[-1])
                            value_48 = value_47 == 10
                            if value_48:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_49 = local_t2p_l1186_950a6d2e5f_24
                                        if value_49.tag != 10:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.cells[2].get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l1183_8fe28f77ba_1.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l1184_b10d0301a2_2.get()
                                        _stmt_stack[-1].append(value_53)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_50.invoke(value_52, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        local_t2p_l1188_6e0034f751_54 = value_54
                                        _roots.scopes[-1].append(local_t2p_l1188_6e0034f751_54)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_56 = local_t2p_l1188_6e0034f751_54
                                        value_57 = _storage._read_tag_37f69ecb266d05(value_56, _roots.operands[-1])
                                        value_58 = value_57 == 6
                                        if value_58:
                                            value_60 = local_t2p_l1188_6e0034f751_54
                                            value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                            _stmt_stack[-1].append(value_61)
                                            value_59 = value_61
                                        else:
                                            value_62 = local_t2p_l1183_8fe28f77ba_1.get()
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                            _stmt_stack[-1].append(value_63)
                                            value_59 = value_63
                                        _roots.operands[0].append(value_59)
                                        return value_59
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_64 = local_t2p_l1186_950a6d2e5f_24
                            value_66 = _storage._read_tag_798546d244897c(value_64, _stmt_stack[-1])
                            value_67 = value_66 == 6
                            value_68 = value_67
                            if not value_67:
                                value_69 = local_t2p_l1186_950a6d2e5f_24
                                value_71 = _storage._read_tag_798546d244897c(value_69, _stmt_stack[-1])
                                value_72 = value_71 == 5
                                value_68 = value_72
                            if value_68:
                                _stmt_stack.append([])
                                try:
                                    value_73 = _Cell("t2p: function super construction needs its derived receiver/newTarget protocol")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_73)
                                    _stmt_stack[-1].append(value_74)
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
                        _stmt_stack.append([])
                        try:
                            value_75 = _Cell("t2p: this superclass needs its original construct/newTarget protocol")
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_75)
                            _stmt_stack[-1].append(value_76)
                            _roots.operands[0].append(value_76)
                            return value_76
                        except (_Return, _Thrown) as _stmt_error:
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
                value_77 = _Cell("t2p: nonconstructible superclass invocation needs its original diagnostic")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_77)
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

_linked_fn_t2p_rt_core_ts_jsArgsFrom_82172____892164c991 = False
def fn_t2p_rt_core_ts_jsArgsFrom_82172____892164c991(state, local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1):
    "Generated function: fn_t2p_rt_core_ts_jsArgsFrom_82172____892164c991"
    global _linked_fn_t2p_rt_core_ts_jsArgsFrom_82172____892164c991, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsArgsFrom_82172____892164c991:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsArgsFrom_82172____892164c991 = True
    with state._heap.frame(state, (local_t2p_l1202_1dbed34ea7_0, local_t2p_l1203_39f90e2dc3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1204_5d71d4aaad_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1204_5d71d4aaad_3)
                    value_6 = value_5
                local_t2p_l1205_51ff5ca962_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1205_51ff5ca962_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_8 = local_t2p_l1203_39f90e2dc3_1.get()
                    local_t2p_l1206_497353d60a_8 = value_8
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l1206_497353d60a_8
                            value_11 = local_t2p_l1202_1dbed34ea7_0.get()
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
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l1205_51ff5ca962_6
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1202_1dbed34ea7_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1206_497353d60a_8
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
                                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = value_19.capacity
                                try:
                                    value_19.cells.append(_Cell(value_26))
                                    value_28 = len(value_19.cells)
                                    value_19.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                                    if value_19.capacity != value_27:
                                        value_19.owner = object()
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
                                value_29 = local_t2p_l1206_497353d60a_8
                                value_30 = value_29 + 1.0
                                local_t2p_l1206_497353d60a_8 = value_30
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
                value_31 = local_t2p_l1205_51ff5ca962_6
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_32)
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

_linked_fn_t2p_rt_core_ts_jsArg_82425____f9915042a0 = False
def fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, local_t2p_l1207_58134b0d4f_0, local_t2p_l1208_bb5100fe78_1):
    "Generated function: fn_t2p_rt_core_ts_jsArg_82425____f9915042a0"
    global _linked_fn_t2p_rt_core_ts_jsArg_82425____f9915042a0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArg_82425____f9915042a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArg_82425____f9915042a0 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.argument(local_t2p_l1207_58134b0d4f_0, local_t2p_l1208_bb5100fe78_1)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1207_58134b0d4f_0, local_t2p_l1208_bb5100fe78_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1207_58134b0d4f_0, local_t2p_l1208_bb5100fe78_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1208_bb5100fe78_1.get()
                value_4 = local_t2p_l1207_58134b0d4f_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_3 < value_8
                if value_9:
                    try:
                        value_10 = local_t2p_l1207_58134b0d4f_0.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = local_t2p_l1208_bb5100fe78_1.get()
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
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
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
            try:
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b = False
def fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, local_t2p_l1290_1f4f246d68_0, local_t2p_l1291_6c83bfb5c3_1):
    "Generated function: fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b"
    global _linked_fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b, unit_4d89f1d7a209, unit_8bbb157562b1, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b = True
    with state._heap.frame(state, (local_t2p_l1290_1f4f246d68_0, local_t2p_l1291_6c83bfb5c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1290_1f4f246d68_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 1
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1290_1f4f246d68_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 0
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1290_1f4f246d68_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1291_6c83bfb5c3_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_13, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1292_b7f473c893_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1292_b7f473c893_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1292_b7f473c893_18
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 0
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l1292_b7f473c893_18
                    value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                    value_26 = value_25 == 1
                    value_23 = value_26
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_27)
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
                value_28 = local_t2p_l1292_b7f473c893_18
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_30)
                value_32 = not (value_31)
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l1292_b7f473c893_18
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_methodNotCallable_96311___7497b93454(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        _roots.operands[0].append(value_36)
                        return value_36
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l1292_b7f473c893_18
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[0].append(value_38)
                return value_38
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

_linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_98_40ba383755 = False
def fn_t2p_rt_core_ts_jsDefineComputedMethod_98_40ba383755(state, local_t2p_l1312_27ee713011_0, local_t2p_l1313_2e9ecc8816_1, local_t2p_l1314_037bf3f312_2, local_t2p_l1315_6d85839cc5_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedMethod_98_40ba383755"
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_98_40ba383755, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_98_40ba383755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsDefineComputedMethod_98_40ba383755 = True
    with state._heap.frame(state, (local_t2p_l1312_27ee713011_0, local_t2p_l1313_2e9ecc8816_1, local_t2p_l1314_037bf3f312_2, local_t2p_l1315_6d85839cc5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1312_27ee713011_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1313_2e9ecc8816_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1314_037bf3f312_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1315_6d85839cc5_3.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708(state, value_7, value_10, value_13, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, local_t2p_l1367_ce48224e42_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c"
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.truthy(local_t2p_l1367_ce48224e42_0)
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1367_ce48224e42_0, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1367_ce48224e42_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1367_ce48224e42_0.get()
                    value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
                    local_t2p_l1368_9f37d3b063_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1368_9f37d3b063_3
                    value_6 = value_5 == 0
                    value_7 = value_6
                    if not value_6:
                        value_8 = local_t2p_l1368_9f37d3b063_3
                        value_9 = value_8 == 1
                        value_7 = value_9
                    if value_7:
                        try:
                            return False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l1368_9f37d3b063_3
                            value_11 = value_10 == 2
                            if value_11:
                                try:
                                    value_12 = local_t2p_l1367_ce48224e42_0.get()
                                    if value_12.tag != 2:
                                        raise PortableFault(1, None)
                                    value_13 = value_12._read(0)
                                    return value_13
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_14 = local_t2p_l1368_9f37d3b063_3
                                    value_15 = value_14 == 3
                                    if value_15:
                                        def value_16():
                                            nonlocal local_t2p_l1368_9f37d3b063_3
                                            with _roots.heap.statement_context:
                                                value_17 = local_t2p_l1367_ce48224e42_0.get()
                                                _stmt_stack[-1].append(value_17)
                                                if value_17.tag != 3:
                                                    raise PortableFault(1, None)
                                                value_18 = value_17._read(0)
                                                value_19 = value_18 != 0.0
                                                value_20 = value_19
                                                if value_19:
                                                    value_21 = local_t2p_l1367_ce48224e42_0.get()
                                                    _stmt_stack[-1].append(value_21)
                                                    if value_21.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_22 = value_21._read(0)
                                                    value_23 = local_t2p_l1367_ce48224e42_0.get()
                                                    _stmt_stack[-1].append(value_23)
                                                    if value_23.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_24 = value_23._read(0)
                                                    value_25 = value_22 == value_24
                                                    value_20 = value_25
                                                return (value_20,)
                                        _forwarded = value_16()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_26():
                                            nonlocal local_t2p_l1368_9f37d3b063_3
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l1368_9f37d3b063_3
                                                value_28 = value_27 == 4
                                                if value_28:
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l1367_ce48224e42_0.get()
                                                        _stmt_stack[-1].append(value_29)
                                                        if value_29.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_30 = value_29._read(0)
                                                        value_31 = value_30 != ""
                                                        return (value_31,)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l1368_9f37d3b063_3
                                                        value_33 = value_32 == 5
                                                        value_34 = value_33
                                                        if not value_33:
                                                            value_35 = local_t2p_l1368_9f37d3b063_3
                                                            value_36 = value_35 == 6
                                                            value_34 = value_36
                                                        if value_34:
                                                            with _roots.heap.statement_context:
                                                                return (True,)
                                                        else:
                                                            pass
                                        _forwarded = value_26()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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

_linked_fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0 = False
def fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0(state, local_t2p_l1369_e6ab000651_0, local_t2p_l1370_e51ccdc48c_1):
    "Generated function: fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0"
    global _linked_fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_booleanCall_104765____cfacf9f3e0 = True
    with state._heap.frame(state, (local_t2p_l1369_e6ab000651_0, local_t2p_l1370_e51ccdc48c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1370_e51ccdc48c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_9)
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

_linked_fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928 = False
def fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928(state, local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1):
    "Generated function: fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928"
    global _linked_fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928 = True
    with state._heap.frame(state, (local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1465_f4a0fcda21_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1467_43e691ddd3_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1467_43e691ddd3_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1466_d158c475a8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_110910____2470e3c625(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1468_99361554e0_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1468_99361554e0_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1466_d158c475a8_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_18)
                local_t2p_l1469_c888454b4f_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1469_c888454b4f_19
                value_22 = local_t2p_l1469_c888454b4f_19
                value_23 = value_21 != value_22
                if value_23:
                    if 0.0 == 0.0:
                        value_25 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_25 = 1.0 / 0.0
                    value_24 = value_25
                else:
                    value_26 = local_t2p_l1469_c888454b4f_19
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_29)
                    value_24 = value_30
                local_t2p_l1470_f9526dd42e_30 = value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l1467_43e691ddd3_7
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1468_99361554e0_12
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1470_f9526dd42e_30
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1467_43e691ddd3_7
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = float(value_42)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_37, value_38, value_44)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_unitsLastIndexOf_113038___e88c29bb0f(state, value_33, value_35, value_46)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_48)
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

_linked_fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3 = False
def fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3(state, local_t2p_l1481_4fb054f1df_0, local_t2p_l1482_aa6db7a8dd_1):
    "Generated function: fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3"
    global _linked_fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringEndsWith_116237____d080dcb1a3 = True
    with state._heap.frame(state, (local_t2p_l1481_4fb054f1df_0, local_t2p_l1482_aa6db7a8dd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1481_4fb054f1df_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("endsWith")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1483_6c868bb847_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1483_6c868bb847_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1482_aa6db7a8dd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("endsWith")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c(state, value_13, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1482_aa6db7a8dd_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_110910____2470e3c625(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l1484_3f2dd37de8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l1484_3f2dd37de8_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1482_aa6db7a8dd_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1485_573a8904c7_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1485_573a8904c7_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1485_573a8904c7_24
                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    value_30 = local_t2p_l1483_6c868bb847_7
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = float(value_33)
                    value_29 = value_34
                else:
                    value_35 = local_t2p_l1485_573a8904c7_24
                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_37)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(0.0)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l1483_6c868bb847_7
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = len(value_42.cells)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = float(value_44)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_39, value_40, value_46)
                    value_29 = value_47
                local_t2p_l1486_be99b795f5_47 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1483_6c868bb847_7
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1484_3f2dd37de8_19
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1486_be99b795f5_47
                value_54 = local_t2p_l1484_3f2dd37de8_19
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = len(value_55.cells)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = float(value_57)
                value_59 = value_53 - value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_unitsMatchAt_112626____90ed18f2fb(state, value_50, value_52, value_60)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_62,))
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

_linked_fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf = False
def fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf(state, local_t2p_l1662_2eeae88397_0, local_t2p_l1663_6fcafa651f_1):
    "Generated function: fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf"
    global _linked_fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf, unit_4d89f1d7a209, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf = True
    with state._heap.frame(state, (local_t2p_l1662_2eeae88397_0, local_t2p_l1663_6fcafa651f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1662_2eeae88397_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("normalize")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_6)
                local_t2p_l1664_c9faccc141_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1663_6fcafa651f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1665_b144d6a97b_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1665_b144d6a97b_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1665_b144d6a97b_12
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 == 0
                if value_16:
                    value_17 = "NFC"
                else:
                    value_18 = local_t2p_l1665_b144d6a97b_12
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_20)
                    value_17 = value_21
                local_t2p_l1666_30135c028e_21 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1666_30135c028e_21
                value_24 = value_23 != "NFC"
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l1666_30135c028e_21
                    value_27 = value_26 != "NFD"
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l1666_30135c028e_21
                    value_30 = value_29 != "NFKC"
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l1666_30135c028e_21
                    value_33 = value_32 != "NFKD"
                    value_31 = value_33
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("The normalization form should be one of NFC, NFD, NFKC, NFKD.")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l1664_c9faccc141_7
                        value_41 = value_40.encode('utf-16-le')
                        def value_42(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_43 = value_42(value_41)
                        local_t2p_l1667_c06ade3d60_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1667_c06ade3d60_43)
                    value_46 = value_45
                local_t2p_l1668_37c393edcf_46 = value_46
                _roots.scopes[-1].append(local_t2p_l1668_37c393edcf_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1669_9d7e7266e5_47 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_49 = local_t2p_l1669_9d7e7266e5_47
                            value_50 = local_t2p_l1668_37c393edcf_46
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_49 < value_54
                            value_56 = value_55
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l1668_37c393edcf_46
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l1669_9d7e7266e5_47
                                value_60 = value_59
                                if math.isnan(value_60):
                                    value_60 = 0
                                elif math.isinf(value_60):
                                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                else:
                                    value_60 = int(value_60)
                                value_61 = int(value_60) & ((1 << 64) - 1)
                                if value_61 < 0 or value_61 >= len(value_58.cells):
                                    raise PortableFault(1, None)
                                value_62 = value_58.cells[value_61].get()
                                value_63 = value_62 >= 128.0
                                if value_63:
                                    with _roots.heap.statement_context:
                                        value_64 = _Cell("t2p: normalize of a string beyond ASCII is not translated yet")
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_64)
                                        _stmt_stack[-1].append(value_65)
                                        _roots.operands[0].append(value_65)
                                        return value_65
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_66 = local_t2p_l1669_9d7e7266e5_47
                                value_67 = value_66 + 1.0
                                local_t2p_l1669_9d7e7266e5_47 = value_67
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
                value_68 = local_t2p_l1664_c9faccc141_7
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_69,))
                _roots.operands[0].append(value_70)
                return value_70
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

_linked_fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4 = False
def fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4(state, local_t2p_l1672_81284dc594_0, local_t2p_l1673_422f307572_1):
    "Generated function: fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4"
    global _linked_fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4 = True
    with state._heap.frame(state, (local_t2p_l1672_81284dc594_0, local_t2p_l1673_422f307572_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1672_81284dc594_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toWellFormed")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_8,))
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

_linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50 = False
def fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50(state, local_t2p_l1705_ce9486d568_0, local_t2p_l1706_072e590982_1, local_t2p_l1707_3c87365ab9_2):
    "Generated function: fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50"
    global _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsStringSplitBuiltin_1353_63e78e1c50 = True
    with state._heap.frame(state, (local_t2p_l1705_ce9486d568_0, local_t2p_l1706_072e590982_1, local_t2p_l1707_3c87365ab9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1705_ce9486d568_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1706_072e590982_1.get()
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        value_9 = _Cell(value_8)
                        value_10 = local_t2p_l1707_3c87365ab9_2.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_9, value_12], 2)
                        local_t2p_l1708_1a9188ee38_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l1708_1a9188ee38_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_stringSplit_121194____b874a42917(state, value_6, value_17)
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

_linked_fn_t2p_rt_core_ts_arrayReverse_138985____14944439df = False
def fn_t2p_rt_core_ts_arrayReverse_138985____14944439df(state, local_t2p_l1750_e488db930d_0, local_t2p_l1751_5e65aafe8c_1):
    "Generated function: fn_t2p_rt_core_ts_arrayReverse_138985____14944439df"
    global _linked_fn_t2p_rt_core_ts_arrayReverse_138985____14944439df, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayReverse_138985____14944439df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayReverse_138985____14944439df = True
    with state._heap.frame(state, (local_t2p_l1750_e488db930d_0, local_t2p_l1751_5e65aafe8c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1750_e488db930d_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l1752_a379a55461_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1752_a379a55461_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1753_86c471d44f_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1753_86c471d44f_15.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("length")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_22)
                local_t2p_l1754_c6fa8987d4_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1754_c6fa8987d4_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l1754_c6fa8987d4_23 = 0.0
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
                value_27 = local_t2p_l1754_c6fa8987d4_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l1754_c6fa8987d4_23 = 9007199254740991.0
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
                try:
                    local_t2p_l1755_fd2098fd46_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_30 = local_t2p_l1755_fd2098fd46_28
                            value_31 = local_t2p_l1754_c6fa8987d4_23
                            value_32 = local_t2p_l1755_fd2098fd46_28
                            value_33 = value_31 - value_32
                            value_34 = value_33 - 1.0
                            value_35 = value_30 < value_34
                            value_36 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_36:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_37 = local_t2p_l1754_c6fa8987d4_23
                                            value_38 = local_t2p_l1755_fd2098fd46_28
                                            value_39 = value_37 - value_38
                                            value_40 = value_39 - 1.0
                                            local_t2p_l1756_25fbec2ec3_40 = value_40
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_42 = local_t2p_l1756_25fbec2ec3_40
                                        value_43 = value_42 == 0.0
                                        if value_43:
                                            value_44 = "0"
                                        else:
                                            value_45 = local_t2p_l1756_25fbec2ec3_40
                                            value_46 = _roots.keep(_t2p_float_text(value_45, 64, "Decimal"))
                                            value_44 = value_46
                                        value_47 = _roots.keep(value_44)
                                    value_48 = "" + value_47
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l1757_1d9acc1885_50 = _roots.bind(_Cell(value_50))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_52 = local_t2p_l1755_fd2098fd46_28
                                            local_t2p_l1758_fe53652931_52 = value_52
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_54 = local_t2p_l1758_fe53652931_52
                                        value_55 = value_54 == 0.0
                                        if value_55:
                                            value_56 = "0"
                                        else:
                                            value_57 = local_t2p_l1758_fe53652931_52
                                            value_58 = _roots.keep(_t2p_float_text(value_57, 64, "Decimal"))
                                            value_56 = value_58
                                        value_59 = _roots.keep(value_56)
                                    value_60 = "" + value_59
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    local_t2p_l1759_d77ab98d2b_62 = _roots.bind(_Cell(value_62))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l1753_86c471d44f_15.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l1759_d77ab98d2b_62.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_66, value_69)
                                    local_t2p_l1760_a56754c5c5_70 = value_70
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _stmt_stack[-1].append(value_72)
                                    local_t2p_l1761_226bbb179e_72 = _roots.bind(_Cell(value_72))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l1760_a56754c5c5_70
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l1754_c6fa8987d4_23, local_t2p_l1755_fd2098fd46_28, local_t2p_l1760_a56754c5c5_70
                                            _stmt_stack.append([])
                                            try:
                                                value_76 = local_t2p_l1753_86c471d44f_15.get()
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = _Cell(value_77)
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = local_t2p_l1759_d77ab98d2b_62.get()
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = _Cell(value_80)
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_78, value_81)
                                                _stmt_stack[-1].append(value_82)
                                                local_t2p_l1761_226bbb179e_72.value = _storage._store_37f69ecb266d05(local_t2p_l1761_226bbb179e_72.value, value_82)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_75()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l1753_86c471d44f_15.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l1757_1d9acc1885_50.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_85, value_88)
                                    local_t2p_l1762_7b5c061821_89 = value_89
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l1763_196a0fa073_91 = _roots.bind(_Cell(value_91))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l1762_7b5c061821_89
                                    if value_93:
                                        def value_94():
                                            nonlocal local_t2p_l1754_c6fa8987d4_23, local_t2p_l1755_fd2098fd46_28, local_t2p_l1760_a56754c5c5_70, local_t2p_l1762_7b5c061821_89
                                            _stmt_stack.append([])
                                            try:
                                                value_95 = local_t2p_l1753_86c471d44f_15.get()
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = local_t2p_l1757_1d9acc1885_50.get()
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_97, value_100)
                                                _stmt_stack[-1].append(value_101)
                                                local_t2p_l1763_196a0fa073_91.value = _storage._store_37f69ecb266d05(local_t2p_l1763_196a0fa073_91.value, value_101)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_94()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_102 = local_t2p_l1760_a56754c5c5_70
                                    value_103 = value_102
                                    if value_102:
                                        value_104 = local_t2p_l1762_7b5c061821_89
                                        value_103 = value_104
                                    if value_103:
                                        def value_105():
                                            nonlocal local_t2p_l1754_c6fa8987d4_23, local_t2p_l1755_fd2098fd46_28, local_t2p_l1760_a56754c5c5_70, local_t2p_l1762_7b5c061821_89
                                            _stmt_stack.append([])
                                            try:
                                                value_106 = local_t2p_l1753_86c471d44f_15.get()
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell(value_107)
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = local_t2p_l1759_d77ab98d2b_62.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = local_t2p_l1763_196a0fa073_91.get()
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = _Cell(True)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_108, value_111, value_114, value_115)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_117 = local_t2p_l1753_86c471d44f_15.get()
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = _Cell(value_118)
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = local_t2p_l1757_1d9acc1885_50.get()
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                                _stmt_stack[-1].append(value_121)
                                                value_122 = _Cell(value_121)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = local_t2p_l1761_226bbb179e_72.get()
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = _Cell(value_124)
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = _Cell(True)
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_119, value_122, value_125, value_126)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_105()
                                    else:
                                        def value_128():
                                            nonlocal local_t2p_l1754_c6fa8987d4_23, local_t2p_l1755_fd2098fd46_28, local_t2p_l1760_a56754c5c5_70, local_t2p_l1762_7b5c061821_89
                                            with _roots.heap.statement_context:
                                                value_129 = local_t2p_l1762_7b5c061821_89
                                                if value_129:
                                                    with _roots.heap.statement_context:
                                                        value_130 = local_t2p_l1753_86c471d44f_15.get()
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = local_t2p_l1759_d77ab98d2b_62.get()
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = local_t2p_l1763_196a0fa073_91.get()
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(True)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_132, value_135, value_138, value_139)
                                                    with _roots.heap.statement_context:
                                                        value_141 = local_t2p_l1753_86c471d44f_15.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = local_t2p_l1757_1d9acc1885_50.get()
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = _Cell(value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = _Cell(True)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_143, value_146, value_147)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_149 = local_t2p_l1760_a56754c5c5_70
                                                        if value_149:
                                                            with _roots.heap.statement_context:
                                                                value_150 = local_t2p_l1753_86c471d44f_15.get()
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = _Cell(value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = local_t2p_l1759_d77ab98d2b_62.get()
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell(True)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_152, value_155, value_156)
                                                            with _roots.heap.statement_context:
                                                                value_158 = local_t2p_l1753_86c471d44f_15.get()
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = _Cell(value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = local_t2p_l1757_1d9acc1885_50.get()
                                                                _stmt_stack[-1].append(value_161)
                                                                value_162 = _storage._copy_37f69ecb266d05(value_161, False)
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = _Cell(value_162)
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = local_t2p_l1761_226bbb179e_72.get()
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = _Cell(value_165)
                                                                _stmt_stack[-1].append(value_166)
                                                                value_167 = _Cell(True)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_160, value_163, value_166, value_167)
                                                        else:
                                                            pass
                                        value_128()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_169 = local_t2p_l1755_fd2098fd46_28
                                value_170 = value_169 + 1.0
                                local_t2p_l1755_fd2098fd46_28 = value_170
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
                value_171 = local_t2p_l1753_86c471d44f_15.get()
                value_172 = _storage._copy_37f69ecb266d05(value_171, False)
                _roots.operands[0].append(value_172)
                return value_172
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

_linked_fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0 = False
def fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0(state, local_t2p_l2029_00806345f5_0, local_t2p_l2030_58e210c312_1, local_t2p_l2031_33834f0902_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0"
    global _linked_fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_internalDefine_163961____d1baf0cab0 = True
    with state._heap.frame(state, (local_t2p_l2029_00806345f5_0, local_t2p_l2030_58e210c312_1, local_t2p_l2031_33834f0902_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2029_00806345f5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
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
                value_7 = local_t2p_l2029_00806345f5_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 6:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                _stmt_stack[-1].append(value_10)
                value_12 = _storage._read_tag_798546d244897c(value_10, _stmt_stack[-1])
                value_13 = value_12 == 1
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2029_00806345f5_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2030_58e210c312_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2031_33834f0902_2.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_proxyDefine_175272____ee811e1708(state, value_16, value_19, value_22)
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
                value_24 = local_t2p_l2029_00806345f5_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ordinaryPropertyTarget_16_c53f4528d7(state, value_26)
                value_28 = not (value_27)
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: Reflect descriptor writes on this exotic object need their native profile")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
                        _stmt_stack[-1].append(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = local_t2p_l2029_00806345f5_0.get()
                        value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                        value_35 = _Cell(value_34)
                        value_36 = local_t2p_l2030_58e210c312_1.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_35, value_38], 2)
                        local_t2p_l2032_92ed1c5f80_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l2032_92ed1c5f80_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_32, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l2033_b77441ff6e_44 = value_44
                _roots.scopes[-1].append(local_t2p_l2033_b77441ff6e_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2033_b77441ff6e_44
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2031_33834f0902_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l2029_00806345f5_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc(state, value_54)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_compatibleDescriptor_1626_a3c3b44c23(state, value_48, value_51, value_56)
                value_58 = not (value_57)
                if value_58:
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
                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    try:
                        value_61 = local_t2p_l2029_00806345f5_0.get()
                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                        value_63 = _Cell(value_62)
                        value_64 = local_t2p_l2030_58e210c312_1.get()
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        value_66 = _Cell(value_65)
                        value_67 = local_t2p_l2031_33834f0902_2.get()
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        value_69 = _Cell(value_68)
                        value_70 = _Vector([value_63, value_66, value_69], 3)
                        local_t2p_l2034_c298b8b38f_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l2034_c298b8b38f_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, value_60, value_74)
                _stmt_stack[-1].append(value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                return True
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

_linked_fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9 = False
def fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9(state, local_t2p_l2154_e34bf3a406_0):
    "Generated function: fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9"
    global _linked_fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9 = True
    with state._heap.frame(state, (local_t2p_l2154_e34bf3a406_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2154_e34bf3a406_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ownKeys")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_7)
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

_linked_fn_t2p_rt_core_ts_functionToString_180174___57abd83d02 = False
def fn_t2p_rt_core_ts_functionToString_180174___57abd83d02(state, local_t2p_l2181_74553be107_0, local_t2p_l2182_0f3b409b9e_1):
    "Generated function: fn_t2p_rt_core_ts_functionToString_180174___57abd83d02"
    global _linked_fn_t2p_rt_core_ts_functionToString_180174___57abd83d02, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionToString_180174___57abd83d02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionToString_180174___57abd83d02 = True
    with state._heap.frame(state, (local_t2p_l2181_74553be107_0, local_t2p_l2182_0f3b409b9e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2181_74553be107_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Function.prototype.toString requires that 'this' be a Function")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_6)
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
                value_8 = local_t2p_l2181_74553be107_0.get()
                if value_8.tag != 6:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_798546d244897c(value_11, False)
                local_t2p_l2183_8bc93859a1_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2183_8bc93859a1_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2183_8bc93859a1_12
                value_16 = _storage._read_tag_798546d244897c(value_14, _stmt_stack[-1])
                value_17 = value_16 == 1
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l2183_8bc93859a1_12
                    if value_19.tag != 1:
                        raise PortableFault(1, None)
                    value_20 = value_19.cells[0].get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                    value_18 = value_22
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("function () { [native code] }")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_23)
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
                value_25 = local_t2p_l2183_8bc93859a1_12
                value_27 = _storage._read_tag_798546d244897c(value_25, _stmt_stack[-1])
                value_28 = value_27 == 6
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("function () { [native code] }")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_29)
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
                value_31 = local_t2p_l2183_8bc93859a1_12
                value_33 = _storage._read_tag_798546d244897c(value_31, _stmt_stack[-1])
                value_34 = value_33 == 5
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2183_8bc93859a1_12
                        if value_35.tag != 5:
                            raise PortableFault(1, None)
                        value_36 = value_35.cells[3].get()
                        value_37 = value_36 == ""
                        if value_37:
                            _stmt_stack.append([])
                            try:
                                value_38 = _Cell("t2p: TypeScript callable text needs original runtime transform evidence")
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
                                _stmt_stack[-1].append(value_39)
                                _roots.operands[0].append(value_39)
                                return value_39
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = local_t2p_l2183_8bc93859a1_12
                        if value_40.tag != 5:
                            raise PortableFault(1, None)
                        value_41 = value_40.cells[3].get()
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_42,))
                        _roots.operands[0].append(value_43)
                        return value_43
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
                value_44 = local_t2p_l2183_8bc93859a1_12
                value_46 = _storage._read_tag_798546d244897c(value_44, _stmt_stack[-1])
                value_47 = value_46 == 9
                if value_47:
                    try:
                        value_48 = local_t2p_l2183_8bc93859a1_12
                        if value_48.tag != 9:
                            raise PortableFault(1, None)
                        value_49 = value_48.cells[0].get()
                        value_50 = "function " + value_49
                        value_51 = value_50 + "() { [native code] }"
                        value_52 = value_51
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_52,))
                        _roots.operands[0].append(value_53)
                        return value_53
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
                value_54 = local_t2p_l2183_8bc93859a1_12
                value_56 = _storage._read_tag_798546d244897c(value_54, _stmt_stack[-1])
                value_57 = value_56 == 10
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l2183_8bc93859a1_12
                        if value_58.tag != 10:
                            raise PortableFault(1, None)
                        value_59 = value_58.cells[3].get()
                        value_60 = value_59 == ""
                        if value_60:
                            value_62 = local_t2p_l2183_8bc93859a1_12
                            if value_62.tag != 10:
                                raise PortableFault(1, None)
                            value_63 = value_62.cells[0].get()
                            value_64 = "function " + value_63
                            value_65 = value_64 + "() { [native code] }"
                            value_61 = value_65
                        else:
                            value_66 = local_t2p_l2183_8bc93859a1_12
                            if value_66.tag != 10:
                                raise PortableFault(1, None)
                            value_67 = value_66.cells[3].get()
                            value_61 = value_67
                        value_68 = value_61
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l2183_8bc93859a1_12
                value_72 = _storage._read_tag_798546d244897c(value_70, _stmt_stack[-1])
                value_73 = value_72 == 8
                if value_73:
                    try:
                        value_74 = local_t2p_l2183_8bc93859a1_12
                        if value_74.tag != 8:
                            raise PortableFault(1, None)
                        value_75 = value_74.cells[0].get()
                        value_76 = "function " + value_75
                        value_77 = value_76 + "() { [native code] }"
                        value_78 = value_77
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_78,))
                        _roots.operands[0].append(value_79)
                        return value_79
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
                value_80 = local_t2p_l2183_8bc93859a1_12
                value_82 = _storage._read_tag_798546d244897c(value_80, _stmt_stack[-1])
                value_83 = value_82 == 4
                value_84 = value_83
                if not value_83:
                    value_85 = local_t2p_l2183_8bc93859a1_12
                    value_87 = _storage._read_tag_798546d244897c(value_85, _stmt_stack[-1])
                    value_88 = value_87 == 7
                    value_84 = value_88
                value_89 = value_84
                if not value_84:
                    value_90 = local_t2p_l2183_8bc93859a1_12
                    value_92 = _storage._read_tag_798546d244897c(value_90, _stmt_stack[-1])
                    value_93 = value_92 == 11
                    value_89 = value_93
                if value_89:
                    _stmt_stack.append([])
                    try:
                        value_94 = _Cell("t2p: Function.prototype.toString needs the original source text")
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_94)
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
            _stmt_stack.append([])
            try:
                value_96 = _Cell("Function.prototype.toString requires that 'this' be a Function")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_96)
                _stmt_stack[-1].append(value_97)
                _roots.operands[0].append(value_97)
                return value_97
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2 = False
def fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185257____6121df03b2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("push")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_arrayPush_138152____06b179f349(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_arrayPush_138152____06b179f349, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_arrayPush_138152____06b179f349), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97 = False
def fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97, unit_73e301235121, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185484____86b4dadc97 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("join")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185619____953d271bca = False
def fn_t2p_rt_core_ts_t2p_top_185619____953d271bca(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185619____953d271bca"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185619____953d271bca, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185619____953d271bca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185619____953d271bca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("filter")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_arrayFilter_143034____720ae1191a), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd = False
def fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_185895____f6d10e0fcd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_53101____f19084408e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("findIndex")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayFindIndex_146721____393c734695), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c = False
def fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_186234____a5210e375c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("charAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringCharAt_113601____5eb9c73b28), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75 = False
def fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187477____e035bb3e75 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("match")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringMatch_125812____0ce976e0f2), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187577____39c9752788 = False
def fn_t2p_rt_core_ts_t2p_top_187577____39c9752788(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187577____39c9752788"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187577____39c9752788, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187577____39c9752788:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_187577____39c9752788 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("search")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2 = False
def fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_187626____803618f5f2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("localeCompare")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringLocaleCompare_12743_0fd55bb0c0), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f = False
def fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toWellFormed")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringToWellFormed_128386_4ef934b1c4), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e = False
def fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toLowerCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_install_183690____e69ec94e72(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9 = False
def fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9(state, local_t2p_l2338_8fc45c7d22_0, local_t2p_l2339_171167be62_1):
    "Generated function: fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9"
    global _linked_fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_weakSetDelete_207446____e3d68a6cf9 = True
    with state._heap.frame(state, (local_t2p_l2338_8fc45c7d22_0, local_t2p_l2339_171167be62_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2338_8fc45c7d22_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2339_171167be62_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_weakPresence_206527____0d271d6647(state, value_5, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca = False
def fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca(state, local_t2p_l2430_32489bd4f0_0, local_t2p_l2431_5391f508e6_1):
    "Generated function: fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca"
    global _linked_fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapSize_216808____c2c530fdca = True
    with state._heap.frame(state, (local_t2p_l2430_32489bd4f0_0, local_t2p_l2431_5391f508e6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2430_32489bd4f0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("size")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_10,))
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

_linked_fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9 = False
def fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9(state, local_t2p_l2456_4cc45a7726_0, local_t2p_l2457_9f6f6f6ea3_1):
    "Generated function: fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9"
    global _linked_fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setForEach_218668____617a7ed9d9 = True
    with state._heap.frame(state, (local_t2p_l2456_4cc45a7726_0, local_t2p_l2457_9f6f6f6ea3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2456_4cc45a7726_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("forEach")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2458_3038aeeae7_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2457_9f6f6f6ea3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2459_fbdadc2596_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2459_fbdadc2596_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2459_fbdadc2596_12
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2457_9f6f6f6ea3_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l2460_906edaa89e_21 = value_21
                _roots.scopes[-1].append(local_t2p_l2460_906edaa89e_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2461_abb745b547_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l2461_abb745b547_22
                            value_25 = local_t2p_l2458_3038aeeae7_7.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l2458_3038aeeae7_7.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l2461_abb745b547_22
                                value_39 = value_38
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_37.cells[value_40].get()
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l2459_fbdadc2596_12
                                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l2460_906edaa89e_21
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        def value_48():
                                            nonlocal local_t2p_l2461_abb745b547_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_49 = local_t2p_l2458_3038aeeae7_7.get()
                                                    if value_49 is None:
                                                        raise PortableFault(1, None)
                                                    value_50 = value_49.get()
                                                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    value_53 = local_t2p_l2461_abb745b547_22
                                                    value_54 = value_53
                                                    if math.isnan(value_54):
                                                        value_54 = 0
                                                    elif math.isinf(value_54):
                                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                    else:
                                                        value_54 = int(value_54)
                                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                                        raise PortableFault(1, None)
                                                    value_56 = value_52.cells[value_55].get()
                                                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                                    value_58 = _Cell(value_57)
                                                    value_59 = local_t2p_l2458_3038aeeae7_7.get()
                                                    if value_59 is None:
                                                        raise PortableFault(1, None)
                                                    value_60 = value_59.get()
                                                    value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l2461_abb745b547_22
                                                    value_64 = value_63
                                                    if math.isnan(value_64):
                                                        value_64 = 0
                                                    elif math.isinf(value_64):
                                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                    else:
                                                        value_64 = int(value_64)
                                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_66 = value_62.cells[value_65].get()
                                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                    value_68 = _Cell(value_67)
                                                    value_69 = local_t2p_l2456_4cc45a7726_0.get()
                                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                                    value_71 = _Cell(value_70)
                                                    value_72 = _Vector([value_58, value_68, value_71], 3)
                                                    local_t2p_l2462_b2c53a0912_72 = _roots.bind(_Cell(value_72))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_74 = _roots.keep(local_t2p_l2462_b2c53a0912_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_48())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_44, value_47, value_77)
                                        _stmt_stack[-1].append(value_78)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l2461_abb745b547_22
                                value_80 = value_79 + 1.0
                                local_t2p_l2461_abb745b547_22 = value_80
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e = False
def fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e(state, local_t2p_l2469_0abe71dbcf_0):
    "Generated function: fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e"
    global _linked_fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsForInStart_221770____f9bde8282e = True
    with state._heap.frame(state, (local_t2p_l2469_0abe71dbcf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l2470_7d04291b05_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l2470_7d04291b05_2)
                    value_5 = value_4
                local_t2p_l2471_eb2834472f_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = _Vector([], 0)
                        local_t2p_l2472_1dd63f55ca_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2472_1dd63f55ca_7)
                    value_10 = value_9
                local_t2p_l2473_648257109e_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l2469_0abe71dbcf_0.get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l2474_9d82f96cae_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2469_0abe71dbcf_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 3
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = value_18
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = value_24
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2474_9d82f96cae_13.value = _storage._store_37f69ecb266d05(local_t2p_l2474_9d82f96cae_13.value, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l2469_0abe71dbcf_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 2
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = value_30
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = value_36
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l2474_9d82f96cae_13.value = _storage._store_37f69ecb266d05(local_t2p_l2474_9d82f96cae_13.value, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l2474_9d82f96cae_13.get()
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                local_t2p_l2475_4c16e8c6e2_40 = _roots.bind(_Cell(value_40))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_42 = local_t2p_l2475_4c16e8c6e2_40.get()
                        value_43 = _storage._read_tag_37f69ecb266d05(value_42, None)
                        value_44 = value_43 == 6
                        value_45 = value_44
                        if not value_44:
                            value_46 = local_t2p_l2475_4c16e8c6e2_40.get()
                            value_47 = _storage._read_tag_37f69ecb266d05(value_46, None)
                            value_48 = value_47 == 4
                            value_45 = value_48
                        value_49 = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_49:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l2475_4c16e8c6e2_40.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _storage._read_tag_37f69ecb266d05(value_50, _roots.operands[-1])
                                value_52 = value_51 == 6
                                value_53 = value_52
                                if value_52:
                                    value_54 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54.tag != 6:
                                        raise PortableFault(1, None)
                                    value_55 = value_54._read(0)
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = (value_56._fields[5].get() if value_56._addressed & (1 << 5) else value_56._fields[5])
                                    _stmt_stack[-1].append(value_57)
                                    value_59 = _storage._read_tag_798546d244897c(value_57, _stmt_stack[-1])
                                    value_60 = value_59 == 1
                                    value_53 = value_60
                                if value_53:
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = _Cell("t2p: Proxy for-in enumeration needs its native enumeration profile")
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_61)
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
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_63 = local_t2p_l2475_4c16e8c6e2_40.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _storage._read_tag_37f69ecb266d05(value_63, _roots.operands[-1])
                                value_65 = value_64 == 6
                                value_66 = value_65
                                if value_65:
                                    value_67 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_67)
                                    if value_67.tag != 6:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                                    _stmt_stack[-1].append(value_70)
                                    value_72 = _storage._read_tag_798546d244897c(value_70, _stmt_stack[-1])
                                    value_73 = value_72 == 0
                                    value_66 = value_73
                                value_74 = value_66
                                if value_66:
                                    value_75 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_75)
                                    if value_75.tag != 6:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._read(0)
                                    _stmt_stack[-1].append(value_76)
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = (value_77._fields[10].get() if value_77._addressed & (1 << 10) else value_77._fields[10])
                                    value_79 = value_78 == ""
                                    value_74 = value_79
                                value_80 = value_74
                                if value_74:
                                    value_81 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_81)
                                    if value_81.tag != 6:
                                        raise PortableFault(1, None)
                                    value_82 = value_81._read(0)
                                    _stmt_stack[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                                    value_85 = value_84 == ""
                                    value_80 = value_85
                                value_86 = value_80
                                if value_80:
                                    value_87 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_87)
                                    if value_87.tag != 6:
                                        raise PortableFault(1, None)
                                    value_88 = value_87._read(0)
                                    _stmt_stack[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _storage._read_tag_37f69ecb266d05(value_90, _roots.operands[-1])
                                    value_92 = value_91 == 1
                                    value_86 = value_92
                                if value_86:
                                    try:
                                        local_t2p_l2476_09940a1f15_92 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_94():
                                            nonlocal local_t2p_l2476_09940a1f15_92
                                            try:
                                                local_t2p_l2477_e40d9d8c69_94 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_96 = local_t2p_l2477_e40d9d8c69_94
                                                        value_97 = local_t2p_l2475_4c16e8c6e2_40.get()
                                                        if value_97.tag != 6:
                                                            raise PortableFault(1, None)
                                                        value_98 = value_97._read(0)
                                                        if value_98 is None:
                                                            raise PortableFault(1, None)
                                                        value_99 = value_98.get()
                                                        value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                                                        if value_100 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_100.get()
                                                        value_102 = len(value_101.cells)
                                                        value_103 = int(value_102) & ((1 << 64) - 1)
                                                        value_104 = float(value_103)
                                                        value_105 = value_96 < value_104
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
                                                            try:
                                                                value_107 = local_t2p_l2475_4c16e8c6e2_40.get()
                                                                if value_107.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_108 = value_107._read(0)
                                                                if value_108 is None:
                                                                    raise PortableFault(1, None)
                                                                value_109 = value_108.get()
                                                                value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                                                                if value_110 is None:
                                                                    raise PortableFault(1, None)
                                                                value_111 = value_110.get()
                                                                value_112 = local_t2p_l2477_e40d9d8c69_94
                                                                value_113 = value_112
                                                                if math.isnan(value_113):
                                                                    value_113 = 0
                                                                elif math.isinf(value_113):
                                                                    value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                                                else:
                                                                    value_113 = int(value_113)
                                                                value_114 = int(value_113) & ((1 << 64) - 1)
                                                                if value_114 < 0 or value_114 >= len(value_111.cells):
                                                                    raise PortableFault(1, None)
                                                                value_115 = value_111.cells[value_114].get()
                                                                local_t2p_l2478_b2fda79303_115 = value_115
                                                                _roots.scopes[-1].append(local_t2p_l2478_b2fda79303_115)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_117 = local_t2p_l2478_b2fda79303_115
                                                                if value_117 is None:
                                                                    raise PortableFault(1, None)
                                                                value_118 = value_117.get()
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = (value_118._fields[5].get() if value_118._addressed & (1 << 5) else value_118._fields[5])
                                                                value_120 = value_119
                                                                if value_119:
                                                                    value_121 = local_t2p_l2478_b2fda79303_115
                                                                    if value_121 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_122 = value_121.get()
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = (value_122._fields[0].get() if value_122._addressed & (1 << 0) else value_122._fields[0])
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _storage._read_tag_37f69ecb266d05(value_123, _roots.operands[-1])
                                                                    value_125 = value_124 == 4
                                                                    value_120 = value_125
                                                                if value_120:
                                                                    try:
                                                                        local_t2p_l2476_09940a1f15_92 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_126 = local_t2p_l2477_e40d9d8c69_94
                                                            value_127 = value_126 + 1.0
                                                            local_t2p_l2477_e40d9d8c69_94 = value_127
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_94()
                                    _stmt_stack.append([])
                                    try:
                                        value_128 = local_t2p_l2476_09940a1f15_92
                                        value_129 = not (value_128)
                                        if value_129:
                                            def value_130():
                                                nonlocal local_t2p_l2476_09940a1f15_92
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Break()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_130()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_131 = local_t2p_l2475_4c16e8c6e2_40.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = _storage._read_tag_37f69ecb266d05(value_131, _roots.operands[-1])
                                value_133 = value_132 == 6
                                value_134 = value_133
                                if value_133:
                                    value_135 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135.tag != 6:
                                        raise PortableFault(1, None)
                                    value_136 = value_135._read(0)
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = (value_137._fields[5].get() if value_137._addressed & (1 << 5) else value_137._fields[5])
                                    _stmt_stack[-1].append(value_138)
                                    value_140 = _storage._read_tag_798546d244897c(value_138, _stmt_stack[-1])
                                    value_141 = value_140 == 0
                                    value_134 = value_141
                                value_142 = value_134
                                if value_134:
                                    value_143 = local_t2p_l2475_4c16e8c6e2_40.get()
                                    _stmt_stack[-1].append(value_143)
                                    if value_143.tag != 6:
                                        raise PortableFault(1, None)
                                    value_144 = value_143._read(0)
                                    _stmt_stack[-1].append(value_144)
                                    if value_144 is None:
                                        raise PortableFault(1, None)
                                    value_145 = value_144.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = (value_145._fields[10].get() if value_145._addressed & (1 << 10) else value_145._fields[10])
                                    value_147 = value_146 == ""
                                    value_142 = value_147
                                if value_142:
                                    _stmt_stack.append([])
                                    try:
                                        value_148 = local_t2p_l2475_4c16e8c6e2_40.get()
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _storage._copy_37f69ecb266d05(value_148, False)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = local_t2p_l2473_648257109e_10.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = _Cell(value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = local_t2p_l2471_eb2834472f_5.get()
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _Cell(value_153)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ordinaryEnumeration_22391_ff79a46f03(state, value_150, value_152, value_154)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_156 = local_t2p_l2475_4c16e8c6e2_40.get()
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e(state, value_158)
                                        _stmt_stack[-1].append(value_159)
                                        local_t2p_l2475_4c16e8c6e2_40.value = _storage._store_37f69ecb266d05(local_t2p_l2475_4c16e8c6e2_40.value, value_159)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_160 = local_t2p_l2475_4c16e8c6e2_40.get()
                                _stmt_stack[-1].append(value_160)
                                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(False)
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, value_162, value_163)
                                _stmt_stack[-1].append(value_164)
                                local_t2p_l2479_deeb509f92_164 = _roots.bind(_Cell(value_164))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l2480_39ca7350e3_165 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_167 = local_t2p_l2480_39ca7350e3_165
                                            value_168 = local_t2p_l2479_deeb509f92_164.get()
                                            if value_168 is None:
                                                raise PortableFault(1, None)
                                            value_169 = value_168.get()
                                            value_170 = len(value_169.cells)
                                            value_171 = int(value_170) & ((1 << 64) - 1)
                                            value_172 = float(value_171)
                                            value_173 = value_167 < value_172
                                            value_174 = value_173
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_174:
                                            break
                                        try:
                                            def value_175():
                                                nonlocal local_t2p_l2480_39ca7350e3_165
                                                try:
                                                    value_176 = local_t2p_l2479_deeb509f92_164.get()
                                                    if value_176 is None:
                                                        raise PortableFault(1, None)
                                                    value_177 = value_176.get()
                                                    value_178 = local_t2p_l2480_39ca7350e3_165
                                                    value_179 = value_178
                                                    if math.isnan(value_179):
                                                        value_179 = 0
                                                    elif math.isinf(value_179):
                                                        value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                                                    else:
                                                        value_179 = int(value_179)
                                                    value_180 = int(value_179) & ((1 << 64) - 1)
                                                    if value_180 < 0 or value_180 >= len(value_177.cells):
                                                        raise PortableFault(1, None)
                                                    value_181 = value_177.cells[value_180].get()
                                                    local_t2p_l2481_fb58b9ced0_181 = value_181
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_183 = local_t2p_l2473_648257109e_10.get()
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = _Cell(value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = local_t2p_l2481_fb58b9ced0_181
                                                    value_186 = _Cell(value_185)
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = fn_t2p_rt_core_ts_enumerationSeen_224934____be8f6bb693(state, value_184, value_186)
                                                    value_188 = not (value_187)
                                                    if value_188:
                                                        with _roots.heap.statement_context:
                                                            value_189 = local_t2p_l2473_648257109e_10.get()
                                                            _stmt_stack[-1].append(value_189)
                                                            if value_189 is None:
                                                                raise PortableFault(1, None)
                                                            value_190 = value_189.get()
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = local_t2p_l2481_fb58b9ced0_181
                                                            value_192 = value_190.capacity
                                                            try:
                                                                value_190.cells.append(_Cell(value_191))
                                                                value_193 = len(value_190.cells)
                                                                value_190.capacity = value_192 if value_193 <= value_192 else max(value_193, max(1, value_192 * 2))
                                                                if value_190.capacity != value_192:
                                                                    value_190.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_194 = local_t2p_l2475_4c16e8c6e2_40.get()
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = _storage._copy_37f69ecb266d05(value_194, False)
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = _Cell(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = local_t2p_l2481_fb58b9ced0_181
                                                            value_198 = _Cell(value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = _Cell(True)
                                                            _stmt_stack[-1].append(value_199)
                                                            value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41(state, value_196, value_198, value_199)
                                                            if value_200:
                                                                with _roots.heap.statement_context:
                                                                    value_201 = local_t2p_l2471_eb2834472f_5.get()
                                                                    _stmt_stack[-1].append(value_201)
                                                                    if value_201 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_202 = value_201.get()
                                                                    _stmt_stack[-1].append(value_202)
                                                                    value_203 = local_t2p_l2481_fb58b9ced0_181
                                                                    value_204 = value_202.capacity
                                                                    try:
                                                                        value_202.cells.append(_Cell(value_203))
                                                                        value_205 = len(value_202.cells)
                                                                        value_202.capacity = value_204 if value_205 <= value_204 else max(value_205, max(1, value_204 * 2))
                                                                        if value_202.capacity != value_204:
                                                                            value_202.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                pass
                                                    else:
                                                        pass
                                            value_175()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_206():
                                                nonlocal local_t2p_l2480_39ca7350e3_165
                                                try:
                                                    value_207 = local_t2p_l2480_39ca7350e3_165
                                                    value_208 = value_207 + 1.0
                                                    local_t2p_l2480_39ca7350e3_165 = value_208
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_206()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_209 = local_t2p_l2475_4c16e8c6e2_40.get()
                                _stmt_stack[-1].append(value_209)
                                value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationPrototype_2250_310478760e(state, value_211)
                                _stmt_stack[-1].append(value_212)
                                local_t2p_l2475_4c16e8c6e2_40.value = _storage._store_37f69ecb266d05(local_t2p_l2475_4c16e8c6e2_40.value, value_212)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l2474_9d82f96cae_13.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                        _stmt_stack[-1].append(value_216)
                        value_217 = local_t2p_l2471_eb2834472f_5.get()
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_8109____f24ffa0703(value_216, value_217, 0.0, value_218))
                        local_t2p_l2482_0eba94ae0f_219 = _roots.bind(_Cell(value_219))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_221 = _roots.keep(local_t2p_l2482_0eba94ae0f_219)
                    value_222 = value_221
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(28, [value_223])
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_214, value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = value_226
                _stmt_stack[-1].append(value_227)
                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_227,))
                _stmt_stack[-1].append(value_228)
                _roots.operands[0].append(value_228)
                return value_228
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_enumerationSeen_224934____be8f6bb693(state, local_t2p_l2503_c261f21df5_0, local_t2p_l2504_d6031db121_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_enumerationSeen_224934____be8f6bb693"
    with state._heap.frame(state, (local_t2p_l2503_c261f21df5_0, local_t2p_l2504_d6031db121_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2505_1c3aa28386_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l2505_1c3aa28386_2
                            value_5 = local_t2p_l2503_c261f21df5_0.get()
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
                                value_12 = local_t2p_l2503_c261f21df5_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l2505_1c3aa28386_2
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
                                value_18 = local_t2p_l2504_d6031db121_1.get()
                                value_19 = value_17 == value_18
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_20 = local_t2p_l2505_1c3aa28386_2
                                value_21 = value_20 + 1.0
                                local_t2p_l2505_1c3aa28386_2 = value_21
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

_linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e = False
def fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e(state, local_t2p_l2585_fc2b3daa9a_0, local_t2p_l2586_cf1c9b0c7a_1):
    "Generated function: fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e"
    global _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_bf80e9e37e = True
    with state._heap.frame(state, (local_t2p_l2585_fc2b3daa9a_0, local_t2p_l2586_cf1c9b0c7a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2586_cf1c9b0c7a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2587_8e0a1c6a47_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2587_8e0a1c6a47_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2585_fc2b3daa9a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2587_8e0a1c6a47_8
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e(state, value_14, value_17, value_18)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_20)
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

_linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c = False
def fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c(state, local_t2p_l2608_4d9e846211_0, local_t2p_l2609_de61bbf02c_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c"
    global _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_2342_7ca3224e9c = True
    with state._heap.frame(state, (local_t2p_l2608_4d9e846211_0, local_t2p_l2609_de61bbf02c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2609_de61bbf02c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2610_fca7191765_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2610_fca7191765_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2610_fca7191765_8
                value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                value_12 = value_11 == 6
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2610_fca7191765_8
                        if value_13.tag != 6:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_15)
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
                value_17 = local_t2p_l2610_fca7191765_8
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 4
                if value_19:
                    try:
                        value_20 = state.global_t2p_rt_core_ts_stringPrototype_108905____9a6f6fee02.get()
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_21,))
                        _roots.operands[0].append(value_22)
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
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2610_fca7191765_8
                value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                value_25 = value_24 == 5
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = state.global_t2p_rt_core_ts_symbolPrototype_88551____575d1ab0ac.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = _Cell("t2p: primitive prototype boxing for this value is not translated yet")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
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

_linked_fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481 = False
def fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481(state, local_t2p_l2676_d621fb9f8b_0):
    "Generated function: fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481"
    global _linked_fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481 = True
    with state._heap.frame(state, (local_t2p_l2676_d621fb9f8b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2676_d621fb9f8b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2676_d621fb9f8b_0.get()
                            if value_5.tag != 6:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_798546d244897c(value_8, False)
                            local_t2p_l2677_c0b0a795d2_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2677_c0b0a795d2_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2677_c0b0a795d2_9
                            value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                            value_14 = value_13 == 32
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l2677_c0b0a795d2_9
                                if value_16.tag != 32:
                                    raise PortableFault(1, None)
                                value_17 = value_16.cells[2].get()
                                value_15 = value_17
                            if value_15:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l2676_d621fb9f8b_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(True)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, value_20, value_21)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2676_d621fb9f8b_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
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

_linked_fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07 = False
def fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07(state, local_t2p_l2793_29f223a44c_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07"
    global _linked_fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsToPropertyKey_257676____e841c4dd07 = True
    with state._heap.frame(state, (local_t2p_l2793_29f223a44c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2793_29f223a44c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_4)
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

def fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, local_t2p_l2867_8f9bdcf0d5_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l2867_8f9bdcf0d5_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l2867_8f9bdcf0d5_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2867_8f9bdcf0d5_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd = False
def fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd(state, local_t2p_l2885_8148a133b5_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd"
    global _linked_fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd = True
    with state._heap.frame(state, (local_t2p_l2885_8148a133b5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l2885_8148a133b5_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l2886_4d7394d300_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l2886_4d7394d300_5)
                    value_8 = value_7
                local_t2p_l2887_2942209dab_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2887_2942209dab_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2888_dbea72fed7_9 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l2887_2942209dab_8
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                local_t2p_l2889_9fbe72d862_15 = value_15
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
                        value_17 = local_t2p_l2888_dbea72fed7_9
                        value_18 = local_t2p_l2889_9fbe72d862_15
                        value_19 = value_17 < value_18
                        value_20 = value_19
                        if value_19:
                            value_21 = local_t2p_l2887_2942209dab_8
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l2888_dbea72fed7_9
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
                            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, value_27)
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
                            value_30 = local_t2p_l2888_dbea72fed7_9
                            value_31 = value_30 + 1.0
                            local_t2p_l2888_dbea72fed7_9 = value_31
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
                        value_32 = local_t2p_l2889_9fbe72d862_15
                        value_33 = local_t2p_l2888_dbea72fed7_9
                        value_34 = value_32 > value_33
                        value_35 = value_34
                        if value_34:
                            value_36 = local_t2p_l2887_2942209dab_8
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l2889_9fbe72d862_15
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
                            value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, value_43)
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
                            value_46 = local_t2p_l2889_9fbe72d862_15
                            value_47 = value_46 - 1.0
                            local_t2p_l2889_9fbe72d862_15 = value_47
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
                value_48 = local_t2p_l2888_dbea72fed7_9
                value_49 = local_t2p_l2889_9fbe72d862_15
                value_50 = value_48 == value_49
                if value_50:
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
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l2889_9fbe72d862_15
                value_52 = local_t2p_l2888_dbea72fed7_9
                value_53 = value_51 - value_52
                value_54 = value_53 > 2.0
                value_55 = value_54
                if value_54:
                    value_56 = local_t2p_l2887_2942209dab_8
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l2888_dbea72fed7_9
                    value_59 = value_58
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_57.cells):
                        raise PortableFault(1, None)
                    value_61 = value_57.cells[value_60].get()
                    value_62 = value_61 == 48.0
                    value_55 = value_62
                if value_55:
                    try:
                        value_63 = local_t2p_l2887_2942209dab_8
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        value_65 = local_t2p_l2888_dbea72fed7_9
                        value_66 = value_65 + 1.0
                        value_67 = value_66
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        if value_68 < 0 or value_68 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_69 = value_64.cells[value_68].get()
                        local_t2p_l2890_a92042bd63_69 = value_69
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l2890_a92042bd63_69
                        value_72 = value_71 == 120.0
                        value_73 = value_72
                        if not value_72:
                            value_74 = local_t2p_l2890_a92042bd63_69
                            value_75 = value_74 == 88.0
                            value_73 = value_75
                        if value_73:
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l2887_2942209dab_8
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l2888_dbea72fed7_9
                                value_79 = value_78 + 2.0
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = local_t2p_l2889_9fbe72d862_15
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(16.0)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167(state, value_77, value_80, value_82, value_83)
                                return value_84
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = local_t2p_l2890_a92042bd63_69
                        value_86 = value_85 == 111.0
                        value_87 = value_86
                        if not value_86:
                            value_88 = local_t2p_l2890_a92042bd63_69
                            value_89 = value_88 == 79.0
                            value_87 = value_89
                        if value_87:
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l2887_2942209dab_8
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l2888_dbea72fed7_9
                                value_93 = value_92 + 2.0
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l2889_9fbe72d862_15
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(8.0)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167(state, value_91, value_94, value_96, value_97)
                                return value_98
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = local_t2p_l2890_a92042bd63_69
                        value_100 = value_99 == 98.0
                        value_101 = value_100
                        if not value_100:
                            value_102 = local_t2p_l2890_a92042bd63_69
                            value_103 = value_102 == 66.0
                            value_101 = value_103
                        if value_101:
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l2887_2942209dab_8
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l2888_dbea72fed7_9
                                value_107 = value_106 + 2.0
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l2889_9fbe72d862_15
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(2.0)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167(state, value_105, value_108, value_110, value_111)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l2887_2942209dab_8
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l2888_dbea72fed7_9
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l2889_9fbe72d862_15
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("Infinity")
                _stmt_stack[-1].append(value_119)
                value_120 = unit_de618a50001c.fn_t2p_rt_core_ts_unitsAre_267626____7fd8f3fdb7(state, value_114, value_116, value_118, value_119)
                value_121 = value_120
                if not value_120:
                    value_122 = local_t2p_l2887_2942209dab_8
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l2888_dbea72fed7_9
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l2889_9fbe72d862_15
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell("+Infinity")
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_de618a50001c.fn_t2p_rt_core_ts_unitsAre_267626____7fd8f3fdb7(state, value_123, value_125, value_127, value_128)
                    value_121 = value_129
                if value_121:
                    try:
                        if 0.0 == 0.0:
                            value_130 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_130 = 1.0 / 0.0
                        return value_130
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
                value_131 = local_t2p_l2887_2942209dab_8
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l2888_dbea72fed7_9
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l2889_9fbe72d862_15
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("-Infinity")
                _stmt_stack[-1].append(value_137)
                value_138 = unit_de618a50001c.fn_t2p_rt_core_ts_unitsAre_267626____7fd8f3fdb7(state, value_132, value_134, value_136, value_137)
                if value_138:
                    try:
                        value_139 = -(1.0)
                        if 0.0 == 0.0:
                            value_140 = float('nan') if value_139 == 0.0 or math.isnan(value_139) else math.copysign(float('inf'), value_139 * math.copysign(1.0, 0.0))
                        else:
                            value_140 = value_139 / 0.0
                        return value_140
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
                value_141 = local_t2p_l2887_2942209dab_8
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l2888_dbea72fed7_9
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l2889_9fbe72d862_15
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_isDecimalLiteral_266521___fb9592abb8(state, value_142, value_144, value_146)
                value_148 = not (value_147)
                if value_148:
                    try:
                        if 0.0 == 0.0:
                            value_149 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_149 = 0.0 / 0.0
                        return value_149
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
                value_150 = local_t2p_l2887_2942209dab_8
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150.get()
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l2888_dbea72fed7_9
                value_153 = value_152
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                value_155 = local_t2p_l2889_9fbe72d862_15
                value_156 = value_155
                if math.isnan(value_156):
                    value_156 = 0
                elif math.isinf(value_156):
                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                else:
                    value_156 = int(value_156)
                value_157 = int(value_156) & ((1 << 64) - 1)
                if value_154 < 0 or value_157 < value_154 or value_157 > len(value_151.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_158 = _roots.keep(bytearray())
                for value_159 in range(value_154, value_157):
                    value_160 = _roots.keep(value_151.cells[value_159].get())
                    if not (0 <= value_160 <= 65535) or int(value_160) != value_160:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_161 = int(value_160)
                    value_158.append(value_161 & 255)
                    value_158.append(value_161 >> 8)
                try:
                    value_162 = value_158.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                if not _t2p_decimal_literal(value_162):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_163 = float(value_162)
                return value_163
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8 = False
def fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8(state, local_t2p_l2891_dcab88f2e5_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8"
    global _linked_fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8, unit_7b3fe7ddb961, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8 = True
    with state._heap.frame(state, (local_t2p_l2891_dcab88f2e5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l2891_dcab88f2e5_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l2892_29ce2b5977_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l2892_29ce2b5977_5)
                    value_8 = value_7
                local_t2p_l2893_68e7608564_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2893_68e7608564_8)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2894_69d91519a4_9 = 0.0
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
                        value_11 = local_t2p_l2894_69d91519a4_9
                        value_12 = local_t2p_l2893_68e7608564_8
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_11 < value_16
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l2893_68e7608564_8
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l2894_69d91519a4_9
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
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, value_25)
                            value_18 = value_26
                        value_27 = value_18
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        try:
                            value_28 = local_t2p_l2894_69d91519a4_9
                            value_29 = value_28 + 1.0
                            local_t2p_l2894_69d91519a4_9 = value_29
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
                value_30 = local_t2p_l2894_69d91519a4_9
                local_t2p_l2895_343d458a8a_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2895_343d458a8a_30
                value_33 = local_t2p_l2893_68e7608564_8
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_32 < value_37
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l2893_68e7608564_8
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l2895_343d458a8a_30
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
                    value_46 = value_45 == 43.0
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l2893_68e7608564_8
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l2895_343d458a8a_30
                        value_51 = value_50
                        if math.isnan(value_51):
                            value_51 = 0
                        elif math.isinf(value_51):
                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                        else:
                            value_51 = int(value_51)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        if value_52 < 0 or value_52 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_53 = value_49.cells[value_52].get()
                        value_54 = value_53 == 45.0
                        value_47 = value_54
                    value_39 = value_47
                if value_39:
                    try:
                        value_55 = local_t2p_l2895_343d458a8a_30
                        value_56 = value_55 + 1.0
                        local_t2p_l2895_343d458a8a_30 = value_56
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
                value_57 = local_t2p_l2893_68e7608564_8
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l2895_343d458a8a_30
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l2895_343d458a8a_30
                value_62 = value_61 + 8.0
                value_63 = local_t2p_l2893_68e7608564_8
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = len(value_64.cells)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = float(value_66)
                value_68 = value_62 <= value_67
                if value_68:
                    value_70 = local_t2p_l2895_343d458a8a_30
                    value_71 = value_70 + 8.0
                    value_69 = value_71
                else:
                    value_72 = local_t2p_l2893_68e7608564_8
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = len(value_73.cells)
                    value_75 = int(value_74) & ((1 << 64) - 1)
                    value_76 = float(value_75)
                    value_69 = value_76
                value_77 = _Cell(value_69)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("Infinity")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_de618a50001c.fn_t2p_rt_core_ts_unitsAre_267626____7fd8f3fdb7(state, value_58, value_60, value_77, value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l2893_68e7608564_8
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l2894_69d91519a4_9
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        if value_84 < 0 or value_84 >= len(value_81.cells):
                            raise PortableFault(1, None)
                        value_85 = value_81.cells[value_84].get()
                        value_86 = value_85 == 45.0
                        if value_86:
                            value_88 = -(1.0)
                            if 0.0 == 0.0:
                                value_89 = float('nan') if value_88 == 0.0 or math.isnan(value_88) else math.copysign(float('inf'), value_88 * math.copysign(1.0, 0.0))
                            else:
                                value_89 = value_88 / 0.0
                            value_87 = value_89
                        else:
                            if 0.0 == 0.0:
                                value_90 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                            else:
                                value_90 = 1.0 / 0.0
                            value_87 = value_90
                        return value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l2895_343d458a8a_30
                local_t2p_l2896_f91db88369_91 = value_91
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
                        value_93 = local_t2p_l2895_343d458a8a_30
                        value_94 = local_t2p_l2893_68e7608564_8
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = len(value_95.cells)
                        value_97 = int(value_96) & ((1 << 64) - 1)
                        value_98 = float(value_97)
                        value_99 = value_93 < value_98
                        value_100 = value_99
                        if value_99:
                            value_101 = local_t2p_l2893_68e7608564_8
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l2895_343d458a8a_30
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
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, value_107)
                            value_100 = value_108
                        value_109 = value_100
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_109:
                        break
                    try:
                        try:
                            value_110 = local_t2p_l2895_343d458a8a_30
                            value_111 = value_110 + 1.0
                            local_t2p_l2895_343d458a8a_30 = value_111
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
                value_112 = local_t2p_l2895_343d458a8a_30
                local_t2p_l2897_7dd120dcba_112 = value_112
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l2895_343d458a8a_30
                value_115 = local_t2p_l2893_68e7608564_8
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = len(value_116.cells)
                value_118 = int(value_117) & ((1 << 64) - 1)
                value_119 = float(value_118)
                value_120 = value_114 < value_119
                value_121 = value_120
                if value_120:
                    value_122 = local_t2p_l2893_68e7608564_8
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122.get()
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l2895_343d458a8a_30
                    value_125 = value_124
                    if math.isnan(value_125):
                        value_125 = 0
                    elif math.isinf(value_125):
                        value_125 = ((1 << 64) - 1) if value_125 > 0 else 0
                    else:
                        value_125 = int(value_125)
                    value_126 = int(value_125) & ((1 << 64) - 1)
                    if value_126 < 0 or value_126 >= len(value_123.cells):
                        raise PortableFault(1, None)
                    value_127 = value_123.cells[value_126].get()
                    value_128 = value_127 == 46.0
                    value_121 = value_128
                if value_121:
                    try:
                        value_129 = local_t2p_l2895_343d458a8a_30
                        value_130 = value_129 + 1.0
                        local_t2p_l2895_343d458a8a_30 = value_130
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
                                value_131 = local_t2p_l2895_343d458a8a_30
                                value_132 = local_t2p_l2893_68e7608564_8
                                if value_132 is None:
                                    raise PortableFault(1, None)
                                value_133 = value_132.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = len(value_133.cells)
                                value_135 = int(value_134) & ((1 << 64) - 1)
                                value_136 = float(value_135)
                                value_137 = value_131 < value_136
                                value_138 = value_137
                                if value_137:
                                    value_139 = local_t2p_l2893_68e7608564_8
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = local_t2p_l2895_343d458a8a_30
                                    value_142 = value_141
                                    if math.isnan(value_142):
                                        value_142 = 0
                                    elif math.isinf(value_142):
                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                    else:
                                        value_142 = int(value_142)
                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                    if value_143 < 0 or value_143 >= len(value_140.cells):
                                        raise PortableFault(1, None)
                                    value_144 = value_140.cells[value_143].get()
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, value_145)
                                    value_138 = value_146
                                value_147 = value_138
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_147:
                                break
                            try:
                                try:
                                    value_148 = local_t2p_l2895_343d458a8a_30
                                    value_149 = value_148 + 1.0
                                    local_t2p_l2895_343d458a8a_30 = value_149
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
                        value_150 = local_t2p_l2895_343d458a8a_30
                        value_151 = local_t2p_l2896_f91db88369_91
                        value_152 = value_151 + 1.0
                        value_153 = value_150 > value_152
                        value_154 = value_153
                        if not value_153:
                            value_155 = local_t2p_l2897_7dd120dcba_112
                            value_156 = local_t2p_l2896_f91db88369_91
                            value_157 = value_155 > value_156
                            value_154 = value_157
                        if value_154:
                            try:
                                value_158 = local_t2p_l2895_343d458a8a_30
                                local_t2p_l2897_7dd120dcba_112 = value_158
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
                value_159 = local_t2p_l2897_7dd120dcba_112
                value_160 = local_t2p_l2896_f91db88369_91
                value_161 = value_159 == value_160
                value_162 = value_161
                if not value_161:
                    value_163 = local_t2p_l2897_7dd120dcba_112
                    value_164 = local_t2p_l2896_f91db88369_91
                    value_165 = value_164 + 1.0
                    value_166 = value_163 == value_165
                    value_167 = value_166
                    if value_166:
                        value_168 = local_t2p_l2893_68e7608564_8
                        if value_168 is None:
                            raise PortableFault(1, None)
                        value_169 = value_168.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = local_t2p_l2896_f91db88369_91
                        value_171 = value_170
                        if math.isnan(value_171):
                            value_171 = 0
                        elif math.isinf(value_171):
                            value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                        else:
                            value_171 = int(value_171)
                        value_172 = int(value_171) & ((1 << 64) - 1)
                        if value_172 < 0 or value_172 >= len(value_169.cells):
                            raise PortableFault(1, None)
                        value_173 = value_169.cells[value_172].get()
                        value_174 = value_173 == 46.0
                        value_167 = value_174
                    value_162 = value_167
                if value_162:
                    try:
                        if 0.0 == 0.0:
                            value_175 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_175 = 0.0 / 0.0
                        return value_175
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
                value_176 = local_t2p_l2897_7dd120dcba_112
                value_177 = local_t2p_l2893_68e7608564_8
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                _stmt_stack[-1].append(value_178)
                value_179 = len(value_178.cells)
                value_180 = int(value_179) & ((1 << 64) - 1)
                value_181 = float(value_180)
                value_182 = value_176 < value_181
                value_183 = value_182
                if value_182:
                    value_184 = local_t2p_l2893_68e7608564_8
                    if value_184 is None:
                        raise PortableFault(1, None)
                    value_185 = value_184.get()
                    _stmt_stack[-1].append(value_185)
                    value_186 = local_t2p_l2897_7dd120dcba_112
                    value_187 = value_186
                    if math.isnan(value_187):
                        value_187 = 0
                    elif math.isinf(value_187):
                        value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                    else:
                        value_187 = int(value_187)
                    value_188 = int(value_187) & ((1 << 64) - 1)
                    if value_188 < 0 or value_188 >= len(value_185.cells):
                        raise PortableFault(1, None)
                    value_189 = value_185.cells[value_188].get()
                    value_190 = value_189 == 101.0
                    value_191 = value_190
                    if not value_190:
                        value_192 = local_t2p_l2893_68e7608564_8
                        if value_192 is None:
                            raise PortableFault(1, None)
                        value_193 = value_192.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l2897_7dd120dcba_112
                        value_195 = value_194
                        if math.isnan(value_195):
                            value_195 = 0
                        elif math.isinf(value_195):
                            value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                        else:
                            value_195 = int(value_195)
                        value_196 = int(value_195) & ((1 << 64) - 1)
                        if value_196 < 0 or value_196 >= len(value_193.cells):
                            raise PortableFault(1, None)
                        value_197 = value_193.cells[value_196].get()
                        value_198 = value_197 == 69.0
                        value_191 = value_198
                    value_183 = value_191
                if value_183:
                    try:
                        value_199 = local_t2p_l2897_7dd120dcba_112
                        value_200 = value_199 + 1.0
                        local_t2p_l2898_8ce9f2b924_200 = value_200
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l2898_8ce9f2b924_200
                        value_203 = local_t2p_l2893_68e7608564_8
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = len(value_204.cells)
                        value_206 = int(value_205) & ((1 << 64) - 1)
                        value_207 = float(value_206)
                        value_208 = value_202 < value_207
                        value_209 = value_208
                        if value_208:
                            value_210 = local_t2p_l2893_68e7608564_8
                            if value_210 is None:
                                raise PortableFault(1, None)
                            value_211 = value_210.get()
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l2898_8ce9f2b924_200
                            value_213 = value_212
                            if math.isnan(value_213):
                                value_213 = 0
                            elif math.isinf(value_213):
                                value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                            else:
                                value_213 = int(value_213)
                            value_214 = int(value_213) & ((1 << 64) - 1)
                            if value_214 < 0 or value_214 >= len(value_211.cells):
                                raise PortableFault(1, None)
                            value_215 = value_211.cells[value_214].get()
                            value_216 = value_215 == 43.0
                            value_217 = value_216
                            if not value_216:
                                value_218 = local_t2p_l2893_68e7608564_8
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _stmt_stack[-1].append(value_219)
                                value_220 = local_t2p_l2898_8ce9f2b924_200
                                value_221 = value_220
                                if math.isnan(value_221):
                                    value_221 = 0
                                elif math.isinf(value_221):
                                    value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                else:
                                    value_221 = int(value_221)
                                value_222 = int(value_221) & ((1 << 64) - 1)
                                if value_222 < 0 or value_222 >= len(value_219.cells):
                                    raise PortableFault(1, None)
                                value_223 = value_219.cells[value_222].get()
                                value_224 = value_223 == 45.0
                                value_217 = value_224
                            value_209 = value_217
                        if value_209:
                            try:
                                value_225 = local_t2p_l2898_8ce9f2b924_200
                                value_226 = value_225 + 1.0
                                local_t2p_l2898_8ce9f2b924_200 = value_226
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
                        value_227 = local_t2p_l2898_8ce9f2b924_200
                        local_t2p_l2899_da4f491e27_227 = value_227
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
                                value_229 = local_t2p_l2898_8ce9f2b924_200
                                value_230 = local_t2p_l2893_68e7608564_8
                                if value_230 is None:
                                    raise PortableFault(1, None)
                                value_231 = value_230.get()
                                _stmt_stack[-1].append(value_231)
                                value_232 = len(value_231.cells)
                                value_233 = int(value_232) & ((1 << 64) - 1)
                                value_234 = float(value_233)
                                value_235 = value_229 < value_234
                                value_236 = value_235
                                if value_235:
                                    value_237 = local_t2p_l2893_68e7608564_8
                                    if value_237 is None:
                                        raise PortableFault(1, None)
                                    value_238 = value_237.get()
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = local_t2p_l2898_8ce9f2b924_200
                                    value_240 = value_239
                                    if math.isnan(value_240):
                                        value_240 = 0
                                    elif math.isinf(value_240):
                                        value_240 = ((1 << 64) - 1) if value_240 > 0 else 0
                                    else:
                                        value_240 = int(value_240)
                                    value_241 = int(value_240) & ((1 << 64) - 1)
                                    if value_241 < 0 or value_241 >= len(value_238.cells):
                                        raise PortableFault(1, None)
                                    value_242 = value_238.cells[value_241].get()
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = fn_t2p_rt_core_ts_isDigitUnit_267184____4f38aff452(state, value_243)
                                    value_236 = value_244
                                value_245 = value_236
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_245:
                                break
                            try:
                                try:
                                    value_246 = local_t2p_l2898_8ce9f2b924_200
                                    value_247 = value_246 + 1.0
                                    local_t2p_l2898_8ce9f2b924_200 = value_247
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
                        value_248 = local_t2p_l2898_8ce9f2b924_200
                        value_249 = local_t2p_l2899_da4f491e27_227
                        value_250 = value_248 > value_249
                        if value_250:
                            try:
                                value_251 = local_t2p_l2898_8ce9f2b924_200
                                local_t2p_l2897_7dd120dcba_112 = value_251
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
                value_252 = local_t2p_l2893_68e7608564_8
                if value_252 is None:
                    raise PortableFault(1, None)
                value_253 = value_252.get()
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l2894_69d91519a4_9
                value_255 = value_254
                if math.isnan(value_255):
                    value_255 = 0
                elif math.isinf(value_255):
                    value_255 = ((1 << 64) - 1) if value_255 > 0 else 0
                else:
                    value_255 = int(value_255)
                value_256 = int(value_255) & ((1 << 64) - 1)
                value_257 = local_t2p_l2897_7dd120dcba_112
                value_258 = value_257
                if math.isnan(value_258):
                    value_258 = 0
                elif math.isinf(value_258):
                    value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                else:
                    value_258 = int(value_258)
                value_259 = int(value_258) & ((1 << 64) - 1)
                if value_256 < 0 or value_259 < value_256 or value_259 > len(value_253.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_260 = _roots.keep(bytearray())
                for value_261 in range(value_256, value_259):
                    value_262 = _roots.keep(value_253.cells[value_261].get())
                    if not (0 <= value_262 <= 65535) or int(value_262) != value_262:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_263 = int(value_262)
                    value_260.append(value_263 & 255)
                    value_260.append(value_263 >> 8)
                try:
                    value_264 = value_260.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                if not _t2p_decimal_literal(value_264):
                    raise PortableFault(1, "t2p: internal: not a decimal literal")
                value_265 = float(value_264)
                return value_265
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba = False
def fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba(state, local_t2p_l2916_b1498708fd_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba"
    global _linked_fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_ceilNumber_271832____f7136993ba = True
    with state._heap.frame(state, (local_t2p_l2916_b1498708fd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2916_b1498708fd_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_isFiniteNumber_271502____db499e2b9d(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l2916_b1498708fd_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l2916_b1498708fd_0.get()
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
            try:
                value_10 = local_t2p_l2916_b1498708fd_0.get()
                value_11 = local_t2p_l2916_b1498708fd_0.get()
                if 1.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 1.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_10 - value_12
                local_t2p_l2917_e0050da074_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2916_b1498708fd_0.get()
                value_16 = value_15 > 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l2917_e0050da074_13
                    value_19 = local_t2p_l2916_b1498708fd_0.get()
                    value_20 = value_18 != value_19
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = local_t2p_l2917_e0050da074_13
                        value_22 = value_21 + 1.0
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
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2917_e0050da074_13
                value_24 = value_23 == 0.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l2916_b1498708fd_0.get()
                    value_27 = value_26 < 0.0
                    value_25 = value_27
                if value_25:
                    try:
                        value_28 = -(0.0)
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
            try:
                value_29 = local_t2p_l2917_e0050da074_13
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

_linked_fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6 = False
def fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6(state, local_t2p_l2952_3311061a24_0, local_t2p_l2953_c7bbb82020_1):
    "Generated function: fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6"
    global _linked_fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_mathSqrt_274714____286aeef4c6 = True
    with state._heap.frame(state, (local_t2p_l2952_3311061a24_0, local_t2p_l2953_c7bbb82020_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Math.sqrt needs its shared numeric operation")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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

_linked_fn_t2p_rt_core_ts_numberCall_278135____ba23c33532 = False
def fn_t2p_rt_core_ts_numberCall_278135____ba23c33532(state, local_t2p_l2983_3faeab1e86_0, local_t2p_l2984_cbe4bb373e_1):
    "Generated function: fn_t2p_rt_core_ts_numberCall_278135____ba23c33532"
    global _linked_fn_t2p_rt_core_ts_numberCall_278135____ba23c33532, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_numberCall_278135____ba23c33532:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_numberCall_278135____ba23c33532 = True
    with state._heap.frame(state, (local_t2p_l2983_3faeab1e86_0, local_t2p_l2984_cbe4bb373e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2984_cbe4bb373e_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                if value_8:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l2984_cbe4bb373e_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = 0.0
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_15 = value_12.cells[value_14].get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_19,))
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

_linked_fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7 = False
def fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7(state, local_t2p_l2989_ac45644fe9_0, local_t2p_l2990_f665050296_1):
    "Generated function: fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7"
    global _linked_fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7 = True
    with state._heap.frame(state, (local_t2p_l2989_ac45644fe9_0, local_t2p_l2990_f665050296_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2990_f665050296_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_7)
                local_t2p_l2991_8388de3926_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l2991_8388de3926_8
                value_11 = local_t2p_l2991_8388de3926_8
                value_12 = value_10 != value_11
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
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

_linked_fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e = False
def fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e(state, local_t2p_l3001_4271ffbde1_0, local_t2p_l3002_91894a82a2_1, local_t2p_l3003_bab5fb34ad_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e"
    global _linked_fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsDeleteMode_281818____980eaef01e = True
    with state._heap.frame(state, (local_t2p_l3001_4271ffbde1_0, local_t2p_l3002_91894a82a2_1, local_t2p_l3003_bab5fb34ad_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3001_4271ffbde1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3002_91894a82a2_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3003_bab5fb34ad_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_6, value_10, value_12)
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

_linked_fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e = False
def fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e(state, local_t2p_l3026_e39d08cf0f_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e"
    global _linked_fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArrayOf_285065____db9bd4801e = True
    with state._heap.frame(state, (local_t2p_l3026_e39d08cf0f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3026_e39d08cf0f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3026_e39d08cf0f_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l3026_e39d08cf0f_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_11)
                        value_13 = "" + value_12
                        value_14 = value_13 + " is not iterable"
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_15)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3026_e39d08cf0f_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_10898____bf3d2f12d0(value_20, 0.0, 0.0, False))
                        local_t2p_l3027_adbab67ac9_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l3027_adbab67ac9_21)
                    value_24 = value_23
                local_t2p_l3028_59a09373aa_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3028_59a09373aa_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3028_59a09373aa_24
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(29, [value_29])
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_27, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = value_32
                _stmt_stack[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_33,))
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359 = False
def fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359(state, local_t2p_l3044_c0e9b8c411_0, local_t2p_l3045_dfdbda24a1_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359"
    global _linked_fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructureFinish_28682_7a11711359 = True
    with state._heap.frame(state, (local_t2p_l3044_c0e9b8c411_0, local_t2p_l3045_dfdbda24a1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3044_c0e9b8c411_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3046_e810442859_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3046_e810442859_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l3046_e810442859_6
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                        value_11 = not (value_10)
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l3046_e810442859_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            value_16 = local_t2p_l3045_dfdbda24a1_1.get()
                            value_17 = value_15 < value_16
                            value_12 = value_17
                        value_18 = value_12
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_18:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l3046_e810442859_6
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l3046_e810442859_6
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_23, value_27)
                            local_t2p_l3047_403430198e_28 = value_28
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l3047_403430198e_28
                            value_31 = value_30 < 0.0
                            if value_31:
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l3046_e810442859_6
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        value_33 = value_35
                                    except PortableFault as value_36:
                                        value_32 = value_36
                                        value_33 = None
                                    if value_32 is not None:
                                        raise value_32
                                    value_33._cell(3).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_37 = None
                                    try:
                                        value_39 = local_t2p_l3046_e810442859_6
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_38 = value_40
                                    except PortableFault as value_41:
                                        value_37 = value_41
                                        value_38 = None
                                    value_42 = local_t2p_l3047_403430198e_28
                                    value_43 = value_42 + 1.0
                                    if value_37 is not None:
                                        raise value_37
                                    value_38._cell(1).value = value_43
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_44 = None
                                    try:
                                        value_46 = local_t2p_l3046_e810442859_6
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = local_t2p_l3046_e810442859_6
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                    value_52 = value_51 + 1.0
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(2).value = value_52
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
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l3044_c0e9b8c411_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919 = False
def fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, local_t2p_l3048_68c336cbfb_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919"
    global _linked_fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919 = True
    with state._heap.frame(state, (local_t2p_l3048_68c336cbfb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3048_68c336cbfb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3049_dcdd7e0113_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3049_dcdd7e0113_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3049_dcdd7e0113_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = None
                try:
                    value_15 = local_t2p_l3049_dcdd7e0113_5
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = _storage._store_37f69ecb266d05(value_14._cell(0).value, value_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l3049_dcdd7e0113_5
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                if value_19 is not None:
                    raise value_19
                value_20._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe = False
def fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe"
    global _linked_fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.get()
                if value_1:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_4 = state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.get()
                                    value_5 = state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.get()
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
                                    with _roots.heap.scope_context:
                                        try:
                                            value_12 = state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.get()
                                            if value_12 is None:
                                                raise PortableFault(1, None)
                                            value_13 = value_12.get()
                                            value_14 = state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.get()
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
                                            local_t2p_l3082_3eefb7a175_17 = value_17
                                            _roots.scopes[-1].append(local_t2p_l3082_3eefb7a175_17)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_19 = None
                                            try:
                                                value_21 = state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.get()
                                                _stmt_stack[-1].append(value_21)
                                                if value_21 is None:
                                                    raise PortableFault(1, None)
                                                value_22 = value_21.get()
                                                _stmt_stack[-1].append(value_22)
                                                value_20 = value_22
                                            except PortableFault as value_23:
                                                value_19 = value_23
                                                value_20 = None
                                            value_24 = state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.get()
                                            value_25 = value_24
                                            if math.isnan(value_25):
                                                value_25 = 0
                                            elif math.isinf(value_25):
                                                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                            else:
                                                value_25 = int(value_25)
                                            value_26 = int(value_25) & ((1 << 64) - 1)
                                            def value_27():
                                                def invoke():
                                                    return unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242(state)
                                                def clone():
                                                    return value_27()
                                                return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_emptyRealmJob_289229____41172e4242), (state, ))
                                            value_28 = _roots.keep(value_27())
                                            if value_19 is not None:
                                                raise value_19
                                            if value_26 < 0 or value_26 >= len(value_20.cells):
                                                raise PortableFault(1, None)
                                            value_20.cells[value_26].value = value_28
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_29 = state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.get()
                                            value_30 = value_29 + 1.0
                                            state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.value = value_30
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_31 = local_t2p_l3082_3eefb7a175_17
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.invoke()
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_3:
                        raise
                except BaseException as value_3:
                    value_2 = value_3
                if not isinstance(value_2, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_2):
                            _stmt_stack.append([])
                            try:
                                value_33 = state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.get()
                                value_34 = state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = len(value_35.cells)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                value_38 = float(value_37)
                                value_39 = value_33 == value_38
                                if value_39:
                                    _stmt_stack.append([])
                                    try:
                                        def value_40():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_41 = _Vector([], 0)
                                                    local_t2p_l3083_336ea40e31_41 = _roots.bind(_Cell(value_41))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_43 = _roots.keep(local_t2p_l3083_336ea40e31_41)
                                                value_44 = value_43
                                            return value_44
                                        value_45 = _roots.keep(value_40())
                                        state.global_t2p_rt_core_ts_realmJobs_288823____3610135fdb.value = value_45
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        state.global_t2p_rt_core_ts_realmJobCursor_288851____499d759823.value = 0.0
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
                                state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_3:
                        value_2 = value_3
                if value_2 is not None:
                    raise value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_293200____45aae79528 = False
def fn_t2p_rt_core_ts_t2p_top_293200____45aae79528(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293200____45aae79528"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293200____45aae79528, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293200____45aae79528:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_293200____45aae79528 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_83688____02a45085bd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Error.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0 = False
def fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0(state, local_t2p_l3100_8d32b6bfb6_0, local_t2p_l3101_d0e9644744_1):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0, unit_232313f05355, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_260198____c61ad6d3a0 = True
    with state._heap.frame(state, (local_t2p_l3100_8d32b6bfb6_0, local_t2p_l3101_d0e9644744_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3101_d0e9644744_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3101_d0e9644744_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_7, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_14)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0 = False
def fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0(state):
    "Generated function: fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0"
    global _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_asyncGeneratorFunctionPro_73b82139e0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563 = False
def fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563(state):
    "Generated function: fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563"
    global _linked_fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayPrototype_53101___in_61c5a60563 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l45796_43caa45474_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l45796_43caa45474_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l45797_d13e0ddbe6_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l45797_d13e0ddbe6_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_6702____a3c4fd1c5e(0.0, True, False, False, True)
                        local_t2p_l45798_fbb0af72fd_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l45798_fbb0af72fd_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(3, [value_9, value_14, value_19])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_21)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_moduleFunctionValues_6009_d3662b70bd(state):
    "Generated function: fn_t2p_rt_core_ts_moduleFunctionValues_6009_d3662b70bd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45799_abf5d79f7b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45799_abf5d79f7b_1)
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

_linked_fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109 = False
def fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109(state):
    "Generated function: fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109"
    global _linked_fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_symbolPrototype_88551___i_5758c4d109 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06 = False
def fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06"
    global _linked_fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_183933_done___ini_8411018d06 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_183933____ed3cd1be06(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7 = False
def fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_184203____2267902460(state)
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

def fn_t2p_rt_core_ts_t2p_top_185619_done___ini_9c5f856493(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185619_done___ini_9c5f856493"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_185619____953d271bca(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3 = False
def fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_185852_done___ini_5ba8d2caf3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187224_done___ini_71bef68ba2 = False
def fn_t2p_rt_core_ts_t2p_top_187224_done___ini_71bef68ba2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187224_done___ini_71bef68ba2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187224_done___ini_71bef68ba2, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187224_done___ini_71bef68ba2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_187224_done___ini_71bef68ba2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_187224____7a3b00e45e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704 = False
def fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_187420_done___ini_7c7a5b5704 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_187420____be4daa9b59(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188055_done___ini_8c452f3d98 = False
def fn_t2p_rt_core_ts_t2p_top_188055_done___ini_8c452f3d98(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188055_done___ini_8c452f3d98"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188055_done___ini_8c452f3d98, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188055_done___ini_8c452f3d98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_188055_done___ini_8c452f3d98 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_188055____650f250856(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d = False
def fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_188571_done___ini_09cbea5f8d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_188571____a4ce0611ef(state)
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

_linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a = False
def fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a(state):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIteratorPrototype_18_089b35616a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_55699___4204bfda6c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed = False
def fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed(state):
    "Generated function: fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed"
    global _linked_fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296 = False
def fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_292651_done___ini_e056669296 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_292651____4dc72a1bb6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9b7bcb22a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_36e8730dda = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_isFiniteCache_12760___ini_347bd87747(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9f7d57fefd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_enumerationNumberPrototyp_e23678d246(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb1abfe2e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_nativeAllocators_66913____7fc83e2486(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_56ef2e1d9c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7378930d8b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_185527_done___ini_a931cd70aa(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1b7ecb2c4f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_186815_done___ini_7bd29c83a9(state)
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
