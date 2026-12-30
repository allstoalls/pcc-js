# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304 = False
def fn_t2p_rt_regexp_ts_choices_7000____fc373ec304(state, local_t2p_l14093_5e6ee9bda3_0):
    "Generated function: fn_t2p_rt_regexp_ts_choices_7000____fc373ec304"
    global _linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304 = True
    with state._heap.frame(state, (local_t2p_l14093_5e6ee9bda3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14093_5e6ee9bda3_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 1.0
                if value_7:
                    try:
                        value_8 = local_t2p_l14093_5e6ee9bda3_0.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = 0.0
                        if math.isnan(value_10):
                            value_10 = 0
                        elif math.isinf(value_10):
                            value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
                        else:
                            value_10 = int(value_10)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        if value_11 < 0 or value_11 >= len(value_9.cells):
                            raise PortableFault(1, None)
                        value_12 = value_9.cells[value_11].get()
                        _roots.operands[0].append(value_12)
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
            try:
                value_13 = local_t2p_l14093_5e6ee9bda3_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = local_t2p_l14093_5e6ee9bda3_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 - 1.0
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_23 = value_14.cells[value_22].get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                local_t2p_l14094_883cee7e48_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14095_0df57f7e09_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l14095_0df57f7e09_28
                            value_31 = local_t2p_l14093_5e6ee9bda3_0.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_35 - 1.0
                            value_37 = value_30 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l14094_883cee7e48_27
                                value_40 = local_t2p_l14093_5e6ee9bda3_0.get()
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = local_t2p_l14095_0df57f7e09_28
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
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = len(value_46.cells)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                value_49 = float(value_48)
                                value_50 = value_49 + 5.0
                                value_51 = value_39 + value_50
                                local_t2p_l14094_883cee7e48_27 = value_51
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
                                value_52 = local_t2p_l14095_0df57f7e09_28
                                value_53 = value_52 + 1.0
                                local_t2p_l14095_0df57f7e09_28 = value_53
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
                with _roots.heap.scope_context:
                    try:
                        value_54 = _Vector([], 0)
                        local_t2p_l14096_b93a534fd3_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l14096_b93a534fd3_54)
                    value_57 = value_56
                local_t2p_l14097_682c9a782d_57 = value_57
                _roots.scopes[-1].append(local_t2p_l14097_682c9a782d_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14098_b3538de3e4_58 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_60 = local_t2p_l14098_b3538de3e4_58
                            value_61 = local_t2p_l14093_5e6ee9bda3_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = len(value_62.cells)
                            value_64 = int(value_63) & ((1 << 64) - 1)
                            value_65 = float(value_64)
                            value_66 = value_65 - 1.0
                            value_67 = value_60 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_69 = local_t2p_l14093_5e6ee9bda3_0.get()
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = local_t2p_l14098_b3538de3e4_58
                                    value_72 = value_71
                                    if math.isnan(value_72):
                                        value_72 = 0
                                    elif math.isinf(value_72):
                                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                    else:
                                        value_72 = int(value_72)
                                    value_73 = int(value_72) & ((1 << 64) - 1)
                                    if value_73 < 0 or value_73 >= len(value_70.cells):
                                        raise PortableFault(1, None)
                                    value_74 = value_70.cells[value_73].get()
                                    local_t2p_l14099_6c3158e4b5_74 = value_74
                                    _roots.scopes[-1].append(local_t2p_l14099_6c3158e4b5_74)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_76 = local_t2p_l14094_883cee7e48_27
                                    value_77 = local_t2p_l14099_6c3158e4b5_74
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    value_79 = len(value_78.cells)
                                    value_80 = int(value_79) & ((1 << 64) - 1)
                                    value_81 = float(value_80)
                                    value_82 = value_81 + 5.0
                                    value_83 = value_76 - value_82
                                    local_t2p_l14094_883cee7e48_27 = value_83
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l14097_682c9a782d_57
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = value_85.capacity
                                    try:
                                        value_85.cells.append(_Cell(4.0))
                                        value_87 = len(value_85.cells)
                                        value_85.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                        if value_85.capacity != value_86:
                                            value_85.owner = object()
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
                                    value_88 = local_t2p_l14097_682c9a782d_57
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = value_89.capacity
                                    try:
                                        value_89.cells.append(_Cell(3.0))
                                        value_91 = len(value_89.cells)
                                        value_89.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                        if value_89.capacity != value_90:
                                            value_89.owner = object()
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
                                    value_92 = local_t2p_l14097_682c9a782d_57
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l14099_6c3158e4b5_74
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = len(value_95.cells)
                                    value_97 = int(value_96) & ((1 << 64) - 1)
                                    value_98 = float(value_97)
                                    value_99 = 3.0 + value_98
                                    value_100 = value_99 + 2.0
                                    value_101 = value_93.capacity
                                    try:
                                        value_93.cells.append(_Cell(value_100))
                                        value_102 = len(value_93.cells)
                                        value_93.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                                        if value_93.capacity != value_101:
                                            value_93.owner = object()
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
                                    value_103 = local_t2p_l14097_682c9a782d_57
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l14099_6c3158e4b5_74
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_104, value_106)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l14097_682c9a782d_57
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = value_109.capacity
                                    try:
                                        value_109.cells.append(_Cell(5.0))
                                        value_111 = len(value_109.cells)
                                        value_109.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
                                        if value_109.capacity != value_110:
                                            value_109.owner = object()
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
                                    value_112 = local_t2p_l14097_682c9a782d_57
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l14094_883cee7e48_27
                                    value_115 = 2.0 + value_114
                                    value_116 = value_113.capacity
                                    try:
                                        value_113.cells.append(_Cell(value_115))
                                        value_117 = len(value_113.cells)
                                        value_113.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                                        if value_113.capacity != value_116:
                                            value_113.owner = object()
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
                                value_118 = local_t2p_l14098_b3538de3e4_58
                                value_119 = value_118 + 1.0
                                local_t2p_l14098_b3538de3e4_58 = value_119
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
                value_120 = local_t2p_l14097_682c9a782d_57
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l14093_5e6ee9bda3_0.get()
                _stmt_stack[-1].append(value_122)
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122.get()
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l14093_5e6ee9bda3_0.get()
                _stmt_stack[-1].append(value_124)
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _stmt_stack[-1].append(value_125)
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_128 - 1.0
                value_130 = value_129
                if math.isnan(value_130):
                    value_130 = 0
                elif math.isinf(value_130):
                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                else:
                    value_130 = int(value_130)
                value_131 = int(value_130) & ((1 << 64) - 1)
                if value_131 < 0 or value_131 >= len(value_123.cells):
                    raise PortableFault(1, None)
                value_132 = value_123.cells[value_131].get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_121, value_133)
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = local_t2p_l14097_682c9a782d_57
                _roots.operands[0].append(value_135)
                return value_135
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

_linked_fn_t2p_rt_regexp_ts_term_8510____769516074d = False
def fn_t2p_rt_regexp_ts_term_8510____769516074d(state, local_t2p_l14110_39ce4cd519_0):
    "Generated function: fn_t2p_rt_regexp_ts_term_8510____769516074d"
    global _linked_fn_t2p_rt_regexp_ts_term_8510____769516074d, unit_4f482208d373, unit_74a9ef478e7d, unit_851cbb19034b, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_term_8510____769516074d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_term_8510____769516074d = True
    with state._heap.frame(state, (local_t2p_l14110_39ce4cd519_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14110_39ce4cd519_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3)
                local_t2p_l14111_95518515dd_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = None
                try:
                    value_8 = local_t2p_l14110_39ce4cd519_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l14110_39ce4cd519_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[7].get() if value_12._addressed & (1 << 7) else value_12._fields[7])
                value_14 = value_13 + 1.0
                if value_6 is not None:
                    raise value_6
                value_7._cell(12).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l14111_95518515dd_4
                value_16 = value_15 == 94.0
                if value_16:
                    try:
                        value_17 = None
                        try:
                            value_19 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_18 = value_20
                        except PortableFault as value_21:
                            value_17 = value_21
                            value_18 = None
                        value_22 = local_t2p_l14110_39ce4cd519_0.get()
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                        value_25 = value_24 + 1.0
                        if value_17 is not None:
                            raise value_17
                        value_18._cell(1).value = value_25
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
                                value_26 = _Cell(7.0)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l14110_39ce4cd519_0.get()
                                _stmt_stack[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = (value_28._fields[6].get() if value_28._addressed & (1 << 6) else value_28._fields[6])
                                if value_29:
                                    value_30 = 1.0
                                else:
                                    value_30 = 0.0
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _roots.keep(_Vector([value_26, value_31], 2))
                                local_t2p_l14112_149dbc130e_32 = _roots.bind(_Cell(value_32))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_34 = _roots.keep(local_t2p_l14112_149dbc130e_32)
                            value_35 = value_34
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
                value_36 = local_t2p_l14111_95518515dd_4
                value_37 = value_36 == 36.0
                if value_37:
                    try:
                        value_38 = None
                        try:
                            value_40 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_39 = value_41
                        except PortableFault as value_42:
                            value_38 = value_42
                            value_39 = None
                        value_43 = local_t2p_l14110_39ce4cd519_0.get()
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                        value_46 = value_45 + 1.0
                        if value_38 is not None:
                            raise value_38
                        value_39._cell(1).value = value_46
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
                                value_47 = _Cell(8.0)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l14110_39ce4cd519_0.get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                                if value_50:
                                    value_51 = 1.0
                                else:
                                    value_51 = 0.0
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _roots.keep(_Vector([value_47, value_52], 2))
                                local_t2p_l14113_75444fb3bc_53 = _roots.bind(_Cell(value_53))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_55 = _roots.keep(local_t2p_l14113_75444fb3bc_53)
                            value_56 = value_55
                        _roots.operands[0].append(value_56)
                        return value_56
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l14111_95518515dd_4
                value_58 = value_57 == 92.0
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l14110_39ce4cd519_0.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(1.0)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_61, value_62)
                    value_64 = value_63 == 98.0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l14110_39ce4cd519_0.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(1.0)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_67, value_68)
                        value_70 = value_69 == 66.0
                        value_65 = value_70
                    value_59 = value_65
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l14110_39ce4cd519_0.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(1.0)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_72, value_73)
                        value_75 = value_74 == 66.0
                        local_t2p_l14114_f8c7449cb6_75 = value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = None
                        try:
                            value_79 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            value_78 = value_80
                        except PortableFault as value_81:
                            value_77 = value_81
                            value_78 = None
                        value_82 = local_t2p_l14110_39ce4cd519_0.get()
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82.get()
                        value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                        value_85 = value_84 + 2.0
                        if value_77 is not None:
                            raise value_77
                        value_78._cell(1).value = value_85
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
                                value_86 = _Cell(9.0)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l14114_f8c7449cb6_75
                                if value_87:
                                    value_88 = 1.0
                                else:
                                    value_88 = 0.0
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l14110_39ce4cd519_0.get()
                                _stmt_stack[-1].append(value_90)
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = (value_91._fields[4].get() if value_91._addressed & (1 << 4) else value_91._fields[4])
                                value_93 = value_92
                                if value_92:
                                    value_94 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_94)
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                    value_93 = value_96
                                if value_93:
                                    value_97 = 1.0
                                else:
                                    value_97 = 0.0
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _roots.keep(_Vector([value_86, value_89, value_98], 3))
                                local_t2p_l14115_cd61d9af48_99 = _roots.bind(_Cell(value_99))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = _roots.keep(local_t2p_l14115_cd61d9af48_99)
                            value_102 = value_101
                        _roots.operands[0].append(value_102)
                        return value_102
                    except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l14111_95518515dd_4
                value_104 = value_103 == 40.0
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l14110_39ce4cd519_0.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = _Cell(1.0)
                    _stmt_stack[-1].append(value_108)
                    value_109 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_107, value_108)
                    value_110 = value_109 == 63.0
                    value_105 = value_110
                value_111 = value_105
                if value_105:
                    value_112 = local_t2p_l14110_39ce4cd519_0.get()
                    _stmt_stack[-1].append(value_112)
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = _Cell(2.0)
                    _stmt_stack[-1].append(value_114)
                    value_115 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_113, value_114)
                    value_116 = value_115 == 61.0
                    value_117 = value_116
                    if not value_116:
                        value_118 = local_t2p_l14110_39ce4cd519_0.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(2.0)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_119, value_120)
                        value_122 = value_121 == 33.0
                        value_117 = value_122
                    value_111 = value_117
                if value_111:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_123 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(2.0)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_124, value_125)
                            value_127 = value_126 == 33.0
                            local_t2p_l14116_6bdd59dbc6_127 = value_127
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_131 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                value_130 = value_132
                            except PortableFault as value_133:
                                value_129 = value_133
                                value_130 = None
                            value_134 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            value_136 = (value_135._fields[1].get() if value_135._addressed & (1 << 1) else value_135._fields[1])
                            value_137 = value_136 + 3.0
                            if value_129 is not None:
                                raise value_129
                            value_130._cell(1).value = value_137
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_138 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            value_140 = (value_139._fields[7].get() if value_139._addressed & (1 << 7) else value_139._fields[7])
                            value_141 = value_140 + 1.0
                            local_t2p_l14117_f77d29fe28_141 = value_141
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_143 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_144 = value_143.get()
                            value_145 = (value_144._fields[14].get() if value_144._addressed & (1 << 14) else value_144._fields[14])
                            local_t2p_l14118_443228c756_145 = value_145
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_147 = None
                            try:
                                value_149 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_149 is None:
                                    raise PortableFault(1, None)
                                value_150 = value_149.get()
                                value_148 = value_150
                            except PortableFault as value_151:
                                value_147 = value_151
                                value_148 = None
                            if value_147 is not None:
                                raise value_147
                            value_148._cell(14).value = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_152 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_153)
                            _stmt_stack[-1].append(value_154)
                            local_t2p_l14119_28adc94da3_154 = value_154
                            _roots.scopes[-1].append(local_t2p_l14119_28adc94da3_154)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_156 = None
                            try:
                                value_158 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_158 is None:
                                    raise PortableFault(1, None)
                                value_159 = value_158.get()
                                value_157 = value_159
                            except PortableFault as value_160:
                                value_156 = value_160
                                value_157 = None
                            value_161 = local_t2p_l14118_443228c756_145
                            if value_156 is not None:
                                raise value_156
                            value_157._cell(14).value = value_161
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_162 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(41.0)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_163, value_164)
                            value_166 = not (value_165)
                            if value_166:
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell("Unterminated group")
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_168, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    _roots.operands[0].append(value_170)
                                    return value_170
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_171 = _Cell(11.0)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = local_t2p_l14116_6bdd59dbc6_127
                                    if value_172:
                                        value_173 = 1.0
                                    else:
                                        value_173 = 0.0
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = local_t2p_l14119_28adc94da3_154
                                    if value_175 is None:
                                        raise PortableFault(1, None)
                                    value_176 = value_175.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = len(value_176.cells)
                                    value_178 = int(value_177) & ((1 << 64) - 1)
                                    value_179 = float(value_178)
                                    value_180 = value_179 + 1.0
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _roots.keep(_Vector([value_171, value_174, value_181], 3))
                                    local_t2p_l14120_843d8c9aac_182 = _roots.bind(_Cell(value_182))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_184 = _roots.keep(local_t2p_l14120_843d8c9aac_182)
                                value_185 = value_184
                            local_t2p_l14121_1c8c7e76b2_185 = value_185
                            _roots.scopes[-1].append(local_t2p_l14121_1c8c7e76b2_185)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_187 = local_t2p_l14121_1c8c7e76b2_185
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = local_t2p_l14119_28adc94da3_154
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_188, value_190)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_192 = local_t2p_l14121_1c8c7e76b2_185
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            _stmt_stack[-1].append(value_193)
                            value_194 = value_193.capacity
                            try:
                                value_193.cells.append(_Cell(0.0))
                                value_195 = len(value_193.cells)
                                value_193.capacity = value_194 if value_195 <= value_194 else max(value_195, max(1, value_194 * 2))
                                if value_193.capacity != value_194:
                                    value_193.owner = object()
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
                            value_196 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_196)
                            if value_196 is None:
                                raise PortableFault(1, None)
                            value_197 = value_196.get()
                            _stmt_stack[-1].append(value_197)
                            value_198 = (value_197._fields[2].get() if value_197._addressed & (1 << 2) else value_197._fields[2])
                            value_199 = not (value_198)
                            value_200 = value_199
                            if value_199:
                                value_201 = local_t2p_l14110_39ce4cd519_0.get()
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_202)
                                value_204 = value_203 == 42.0
                                value_205 = value_204
                                if not value_204:
                                    value_206 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_207)
                                    value_209 = value_208 == 43.0
                                    value_205 = value_209
                                value_210 = value_205
                                if not value_205:
                                    value_211 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_212)
                                    value_214 = value_213 == 63.0
                                    value_210 = value_214
                                value_215 = value_210
                                if not value_210:
                                    value_216 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_217)
                                    value_219 = value_218 == 123.0
                                    value_220 = value_219
                                    if value_219:
                                        value_221 = local_t2p_l14110_39ce4cd519_0.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, value_222)
                                        value_220 = value_223
                                    value_215 = value_220
                                value_200 = value_215
                            if value_200:
                                _stmt_stack.append([])
                                try:
                                    value_224 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = local_t2p_l14121_1c8c7e76b2_185
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = local_t2p_l14117_f77d29fe28_141
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc(state, value_225, value_227, value_229)
                                    _stmt_stack[-1].append(value_230)
                                    _roots.operands[0].append(value_230)
                                    return value_230
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_231 = local_t2p_l14121_1c8c7e76b2_185
                            _roots.operands[0].append(value_231)
                            return value_231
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
                value_232 = local_t2p_l14111_95518515dd_4
                value_233 = value_232 == 40.0
                value_234 = value_233
                if value_233:
                    value_235 = local_t2p_l14110_39ce4cd519_0.get()
                    _stmt_stack[-1].append(value_235)
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = _Cell(1.0)
                    _stmt_stack[-1].append(value_237)
                    value_238 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_236, value_237)
                    value_239 = value_238 == 63.0
                    value_234 = value_239
                value_240 = value_234
                if value_234:
                    value_241 = local_t2p_l14110_39ce4cd519_0.get()
                    _stmt_stack[-1].append(value_241)
                    value_242 = _Cell(value_241)
                    _stmt_stack[-1].append(value_242)
                    value_243 = _Cell(2.0)
                    _stmt_stack[-1].append(value_243)
                    value_244 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_242, value_243)
                    value_245 = value_244 == 60.0
                    value_240 = value_245
                value_246 = value_240
                if value_240:
                    value_247 = local_t2p_l14110_39ce4cd519_0.get()
                    _stmt_stack[-1].append(value_247)
                    value_248 = _Cell(value_247)
                    _stmt_stack[-1].append(value_248)
                    value_249 = _Cell(3.0)
                    _stmt_stack[-1].append(value_249)
                    value_250 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_248, value_249)
                    value_251 = value_250 == 61.0
                    value_252 = value_251
                    if not value_251:
                        value_253 = local_t2p_l14110_39ce4cd519_0.get()
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(3.0)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_254, value_255)
                        value_257 = value_256 == 33.0
                        value_252 = value_257
                    value_246 = value_252
                if value_246:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_258 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = _Cell(3.0)
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_259, value_260)
                            value_262 = value_261 == 33.0
                            local_t2p_l14122_1e29385200_262 = value_262
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_264 = None
                            try:
                                value_266 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_266 is None:
                                    raise PortableFault(1, None)
                                value_267 = value_266.get()
                                value_265 = value_267
                            except PortableFault as value_268:
                                value_264 = value_268
                                value_265 = None
                            value_269 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_269 is None:
                                raise PortableFault(1, None)
                            value_270 = value_269.get()
                            value_271 = (value_270._fields[1].get() if value_270._addressed & (1 << 1) else value_270._fields[1])
                            value_272 = value_271 + 4.0
                            if value_264 is not None:
                                raise value_264
                            value_265._cell(1).value = value_272
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_273 = local_t2p_l14110_39ce4cd519_0.get()
                            if value_273 is None:
                                raise PortableFault(1, None)
                            value_274 = value_273.get()
                            value_275 = (value_274._fields[14].get() if value_274._addressed & (1 << 14) else value_274._fields[14])
                            local_t2p_l14123_2a56ffe34d_275 = value_275
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_277 = None
                            try:
                                value_279 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_279 is None:
                                    raise PortableFault(1, None)
                                value_280 = value_279.get()
                                value_278 = value_280
                            except PortableFault as value_281:
                                value_277 = value_281
                                value_278 = None
                            if value_277 is not None:
                                raise value_277
                            value_278._cell(14).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_282 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_283)
                            _stmt_stack[-1].append(value_284)
                            local_t2p_l14124_02486ce518_284 = value_284
                            _roots.scopes[-1].append(local_t2p_l14124_02486ce518_284)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_286 = None
                            try:
                                value_288 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_288 is None:
                                    raise PortableFault(1, None)
                                value_289 = value_288.get()
                                value_287 = value_289
                            except PortableFault as value_290:
                                value_286 = value_290
                                value_287 = None
                            value_291 = local_t2p_l14123_2a56ffe34d_275
                            if value_286 is not None:
                                raise value_286
                            value_287._cell(14).value = value_291
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_292 = local_t2p_l14110_39ce4cd519_0.get()
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(41.0)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_293, value_294)
                            value_296 = not (value_295)
                            if value_296:
                                _stmt_stack.append([])
                                try:
                                    value_297 = local_t2p_l14110_39ce4cd519_0.get()
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell("Unterminated group")
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_298, value_299)
                                    _stmt_stack[-1].append(value_300)
                                    _roots.operands[0].append(value_300)
                                    return value_300
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_301 = _Cell(15.0)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = local_t2p_l14122_1e29385200_262
                                    if value_302:
                                        value_303 = 1.0
                                    else:
                                        value_303 = 0.0
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = local_t2p_l14124_02486ce518_284
                                    if value_305 is None:
                                        raise PortableFault(1, None)
                                    value_306 = value_305.get()
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = len(value_306.cells)
                                    value_308 = int(value_307) & ((1 << 64) - 1)
                                    value_309 = float(value_308)
                                    value_310 = value_309 + 1.0
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _roots.keep(_Vector([value_301, value_304, value_311], 3))
                                    local_t2p_l14125_16d28f214e_312 = _roots.bind(_Cell(value_312))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_314 = _roots.keep(local_t2p_l14125_16d28f214e_312)
                                value_315 = value_314
                            local_t2p_l14126_2308036e45_315 = value_315
                            _roots.scopes[-1].append(local_t2p_l14126_2308036e45_315)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_317 = local_t2p_l14126_2308036e45_315
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = local_t2p_l14124_02486ce518_284
                            value_320 = _Cell(value_319)
                            _stmt_stack[-1].append(value_320)
                            value_321 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_318, value_320)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_322 = local_t2p_l14126_2308036e45_315
                            if value_322 is None:
                                raise PortableFault(1, None)
                            value_323 = value_322.get()
                            _stmt_stack[-1].append(value_323)
                            value_324 = value_323.capacity
                            try:
                                value_323.cells.append(_Cell(0.0))
                                value_325 = len(value_323.cells)
                                value_323.capacity = value_324 if value_325 <= value_324 else max(value_325, max(1, value_324 * 2))
                                if value_323.capacity != value_324:
                                    value_323.owner = object()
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
                            value_326 = local_t2p_l14126_2308036e45_315
                            _roots.operands[0].append(value_326)
                            return value_326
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
                value_327 = local_t2p_l14110_39ce4cd519_0.get()
                if value_327 is None:
                    raise PortableFault(1, None)
                value_328 = value_327.get()
                value_329 = (value_328._fields[7].get() if value_328._addressed & (1 << 7) else value_328._fields[7])
                value_330 = value_329 + 1.0
                local_t2p_l14127_ca18a8cc50_330 = value_330
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_332 = _Vector([], 0)
                        local_t2p_l14128_e57c2f3515_332 = _roots.bind(_Cell(value_332))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_334 = _roots.keep(local_t2p_l14128_e57c2f3515_332)
                    value_335 = value_334
                local_t2p_l14129_37efdb80c7_335 = _roots.bind(_Cell(value_335))
            except (_Return, _Thrown) as _stmt_error:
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
                value_337 = local_t2p_l14111_95518515dd_4
                value_338 = value_337 == 40.0
                if value_338:
                    _stmt_stack.append([])
                    try:
                        value_339 = local_t2p_l14110_39ce4cd519_0.get()
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_group_15570____213a1bec46(state, value_340)
                        _stmt_stack[-1].append(value_341)
                        local_t2p_l14129_37efdb80c7_335.value = value_341
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_342 = local_t2p_l14111_95518515dd_4
                        value_343 = value_342 == 46.0
                        if value_343:
                            try:
                                value_344 = None
                                try:
                                    value_346 = local_t2p_l14110_39ce4cd519_0.get()
                                    if value_346 is None:
                                        raise PortableFault(1, None)
                                    value_347 = value_346.get()
                                    value_345 = value_347
                                except PortableFault as value_348:
                                    value_344 = value_348
                                    value_345 = None
                                value_349 = local_t2p_l14110_39ce4cd519_0.get()
                                if value_349 is None:
                                    raise PortableFault(1, None)
                                value_350 = value_349.get()
                                value_351 = (value_350._fields[1].get() if value_350._addressed & (1 << 1) else value_350._fields[1])
                                value_352 = value_351 + 1.0
                                if value_344 is not None:
                                    raise value_344
                                value_345._cell(1).value = value_352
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
                                        value_353 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = local_t2p_l14110_39ce4cd519_0.get()
                                        _stmt_stack[-1].append(value_354)
                                        if value_354 is None:
                                            raise PortableFault(1, None)
                                        value_355 = value_354.get()
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = (value_355._fields[5].get() if value_355._addressed & (1 << 5) else value_355._fields[5])
                                        if value_356:
                                            value_357 = 1.0
                                        else:
                                            value_357 = 0.0
                                        value_358 = _Cell(value_357)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = _roots.keep(_Vector([value_353, value_358], 2))
                                        local_t2p_l14130_a8c763b3c6_359 = _roots.bind(_Cell(value_359))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_361 = _roots.keep(local_t2p_l14130_a8c763b3c6_359)
                                    value_362 = value_361
                                local_t2p_l14129_37efdb80c7_335.value = value_362
                            except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_363 = local_t2p_l14111_95518515dd_4
                                value_364 = value_363 == 91.0
                                if value_364:
                                    _stmt_stack.append([])
                                    try:
                                        value_365 = local_t2p_l14110_39ce4cd519_0.get()
                                        _stmt_stack[-1].append(value_365)
                                        if value_365 is None:
                                            raise PortableFault(1, None)
                                        value_366 = value_365.get()
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = (value_366._fields[3].get() if value_366._addressed & (1 << 3) else value_366._fields[3])
                                        if value_367:
                                            value_369 = local_t2p_l14110_39ce4cd519_0.get()
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = unit_4f482208d373.fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5(state, value_370)
                                            _stmt_stack[-1].append(value_371)
                                            value_368 = value_371
                                        else:
                                            value_372 = local_t2p_l14110_39ce4cd519_0.get()
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389(state, value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_368 = value_374
                                        local_t2p_l14129_37efdb80c7_335.value = value_368
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.statement_context:
                                        value_375 = local_t2p_l14111_95518515dd_4
                                        value_376 = value_375 == 92.0
                                        if value_376:
                                            def value_377():
                                                nonlocal local_t2p_l14111_95518515dd_4, local_t2p_l14127_ca18a8cc50_330
                                                _stmt_stack.append([])
                                                try:
                                                    value_378 = local_t2p_l14110_39ce4cd519_0.get()
                                                    _stmt_stack[-1].append(value_378)
                                                    value_379 = _Cell(value_378)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e(state, value_379)
                                                    _stmt_stack[-1].append(value_380)
                                                    local_t2p_l14129_37efdb80c7_335.value = value_380
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_377()
                                        else:
                                            def value_381():
                                                nonlocal local_t2p_l14111_95518515dd_4, local_t2p_l14127_ca18a8cc50_330
                                                with _roots.heap.statement_context:
                                                    value_382 = local_t2p_l14111_95518515dd_4
                                                    value_383 = value_382 == 42.0
                                                    value_384 = value_383
                                                    if not value_383:
                                                        value_385 = local_t2p_l14111_95518515dd_4
                                                        value_386 = value_385 == 43.0
                                                        value_384 = value_386
                                                    value_387 = value_384
                                                    if not value_384:
                                                        value_388 = local_t2p_l14111_95518515dd_4
                                                        value_389 = value_388 == 63.0
                                                        value_387 = value_389
                                                    if value_387:
                                                        with _roots.heap.statement_context:
                                                            value_390 = local_t2p_l14110_39ce4cd519_0.get()
                                                            _stmt_stack[-1].append(value_390)
                                                            value_391 = _Cell(value_390)
                                                            _stmt_stack[-1].append(value_391)
                                                            value_392 = _Cell("Nothing to repeat")
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_391, value_392)
                                                            _stmt_stack[-1].append(value_393)
                                                            _roots.operands[0].append(value_393)
                                                            return (value_393,)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_394 = local_t2p_l14111_95518515dd_4
                                                            value_395 = value_394 == 123.0
                                                            if value_395:
                                                                with _roots.heap.statement_context:
                                                                    value_396 = local_t2p_l14110_39ce4cd519_0.get()
                                                                    _stmt_stack[-1].append(value_396)
                                                                    if value_396 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_397 = value_396.get()
                                                                    _stmt_stack[-1].append(value_397)
                                                                    value_398 = (value_397._fields[2].get() if value_397._addressed & (1 << 2) else value_397._fields[2])
                                                                    value_399 = value_398
                                                                    if not value_398:
                                                                        value_400 = local_t2p_l14110_39ce4cd519_0.get()
                                                                        _stmt_stack[-1].append(value_400)
                                                                        value_401 = _Cell(value_400)
                                                                        _stmt_stack[-1].append(value_401)
                                                                        value_402 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, value_401)
                                                                        value_399 = value_402
                                                                    if value_399:
                                                                        with _roots.heap.statement_context:
                                                                            value_403 = local_t2p_l14110_39ce4cd519_0.get()
                                                                            _stmt_stack[-1].append(value_403)
                                                                            value_404 = _Cell(value_403)
                                                                            _stmt_stack[-1].append(value_404)
                                                                            value_405 = local_t2p_l14110_39ce4cd519_0.get()
                                                                            _stmt_stack[-1].append(value_405)
                                                                            if value_405 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_406 = value_405.get()
                                                                            _stmt_stack[-1].append(value_406)
                                                                            value_407 = (value_406._fields[2].get() if value_406._addressed & (1 << 2) else value_406._fields[2])
                                                                            if value_407:
                                                                                value_408 = "Lone quantifier brackets"
                                                                            else:
                                                                                value_408 = "Nothing to repeat"
                                                                            value_409 = _Cell(value_408)
                                                                            _stmt_stack[-1].append(value_409)
                                                                            value_410 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_404, value_409)
                                                                            _stmt_stack[-1].append(value_410)
                                                                            _roots.operands[0].append(value_410)
                                                                            return (value_410,)
                                                                    else:
                                                                        pass
                                                                try:
                                                                    value_411 = None
                                                                    try:
                                                                        value_413 = local_t2p_l14110_39ce4cd519_0.get()
                                                                        if value_413 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_414 = value_413.get()
                                                                        value_412 = value_414
                                                                    except PortableFault as value_415:
                                                                        value_411 = value_415
                                                                        value_412 = None
                                                                    value_416 = local_t2p_l14110_39ce4cd519_0.get()
                                                                    if value_416 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_417 = value_416.get()
                                                                    value_418 = (value_417._fields[1].get() if value_417._addressed & (1 << 1) else value_417._fields[1])
                                                                    value_419 = value_418 + 1.0
                                                                    if value_411 is not None:
                                                                        raise value_411
                                                                    value_412._cell(1).value = value_419
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_420 = local_t2p_l14110_39ce4cd519_0.get()
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = local_t2p_l14111_95518515dd_4
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, value_421, value_423)
                                                                    _stmt_stack[-1].append(value_424)
                                                                    local_t2p_l14129_37efdb80c7_335.value = value_424
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_425 = local_t2p_l14111_95518515dd_4
                                                                    value_426 = value_425 == 41.0
                                                                    if value_426:
                                                                        with _roots.heap.statement_context:
                                                                            value_427 = local_t2p_l14110_39ce4cd519_0.get()
                                                                            _stmt_stack[-1].append(value_427)
                                                                            value_428 = _Cell(value_427)
                                                                            _stmt_stack[-1].append(value_428)
                                                                            value_429 = _Cell("Unmatched ')'")
                                                                            _stmt_stack[-1].append(value_429)
                                                                            value_430 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_428, value_429)
                                                                            _stmt_stack[-1].append(value_430)
                                                                            _roots.operands[0].append(value_430)
                                                                            return (value_430,)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_431 = local_t2p_l14111_95518515dd_4
                                                                            value_432 = value_431 == 93.0
                                                                            value_433 = value_432
                                                                            if not value_432:
                                                                                value_434 = local_t2p_l14111_95518515dd_4
                                                                                value_435 = value_434 == 125.0
                                                                                value_433 = value_435
                                                                            value_436 = value_433
                                                                            if value_433:
                                                                                value_437 = local_t2p_l14110_39ce4cd519_0.get()
                                                                                _stmt_stack[-1].append(value_437)
                                                                                if value_437 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_438 = value_437.get()
                                                                                _stmt_stack[-1].append(value_438)
                                                                                value_439 = (value_438._fields[2].get() if value_438._addressed & (1 << 2) else value_438._fields[2])
                                                                                value_436 = value_439
                                                                            if value_436:
                                                                                with _roots.heap.statement_context:
                                                                                    value_440 = local_t2p_l14110_39ce4cd519_0.get()
                                                                                    _stmt_stack[-1].append(value_440)
                                                                                    value_441 = _Cell(value_440)
                                                                                    _stmt_stack[-1].append(value_441)
                                                                                    value_442 = _Cell("Lone quantifier brackets")
                                                                                    _stmt_stack[-1].append(value_442)
                                                                                    value_443 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_441, value_442)
                                                                                    _stmt_stack[-1].append(value_443)
                                                                                    _roots.operands[0].append(value_443)
                                                                                    return (value_443,)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_444 = local_t2p_l14110_39ce4cd519_0.get()
                                                                                    _stmt_stack[-1].append(value_444)
                                                                                    value_445 = _Cell(value_444)
                                                                                    _stmt_stack[-1].append(value_445)
                                                                                    value_446 = local_t2p_l14110_39ce4cd519_0.get()
                                                                                    _stmt_stack[-1].append(value_446)
                                                                                    value_447 = _Cell(value_446)
                                                                                    _stmt_stack[-1].append(value_447)
                                                                                    value_448 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_447)
                                                                                    value_449 = _Cell(value_448)
                                                                                    _stmt_stack[-1].append(value_449)
                                                                                    value_450 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, value_445, value_449)
                                                                                    _stmt_stack[-1].append(value_450)
                                                                                    local_t2p_l14129_37efdb80c7_335.value = value_450
                                            _forwarded = value_381()
                                            if _forwarded is not None:
                                                return _forwarded[0]
            _stmt_stack.append([])
            try:
                value_451 = local_t2p_l14110_39ce4cd519_0.get()
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell(value_451)
                _stmt_stack[-1].append(value_452)
                value_453 = local_t2p_l14129_37efdb80c7_335.get()
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell(value_453)
                _stmt_stack[-1].append(value_454)
                value_455 = local_t2p_l14127_ca18a8cc50_330
                value_456 = _Cell(value_455)
                _stmt_stack[-1].append(value_456)
                value_457 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc(state, value_452, value_454, value_456)
                _stmt_stack[-1].append(value_457)
                _roots.operands[0].append(value_457)
                return value_457
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2 = False
def fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2(state, local_t2p_l14230_7ddebbb33f_0, local_t2p_l14231_d631fcc52c_1):
    "Generated function: fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2"
    global _linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2 = True
    with state._heap.frame(state, (local_t2p_l14230_7ddebbb33f_0, local_t2p_l14231_d631fcc52c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14231_d631fcc52c_1.get()
                if value_3:
                    value_4 = "Invalid property name in character class"
                else:
                    value_4 = "Invalid property name"
                local_t2p_l14232_b19718b30a_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l14230_7ddebbb33f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_7)
                value_9 = value_8 == 80.0
                local_t2p_l14233_902e613360_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l14230_7ddebbb33f_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l14230_7ddebbb33f_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                value_19 = value_18 + 1.0
                if value_11 is not None:
                    raise value_11
                value_12._cell(1).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l14230_7ddebbb33f_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(123.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_21, value_22)
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l14230_7ddebbb33f_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l14232_b19718b30a_4
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l14230_7ddebbb33f_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                local_t2p_l14234_1595c4244f_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_34 = -(1.0)
                local_t2p_l14235_68e1a85124_34 = value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_36 = local_t2p_l14230_7ddebbb33f_0.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        value_39 = local_t2p_l14230_7ddebbb33f_0.get()
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        value_43 = len(value_42.cells)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = value_38 < value_45
                        value_47 = value_46
                        if value_46:
                            value_48 = local_t2p_l14230_7ddebbb33f_0.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = local_t2p_l14230_7ddebbb33f_0.get()
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                            value_55 = value_54
                            if math.isnan(value_55):
                                value_55 = 0
                            elif math.isinf(value_55):
                                value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                            else:
                                value_55 = int(value_55)
                            value_56 = int(value_55) & ((1 << 64) - 1)
                            if value_56 < 0 or value_56 >= len(value_51.cells):
                                raise PortableFault(1, None)
                            value_57 = value_51.cells[value_56].get()
                            value_58 = value_57 != 125.0
                            value_47 = value_58
                        value_59 = value_47
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_59:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l14230_7ddebbb33f_0.get()
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                            _stmt_stack[-1].append(value_62)
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l14230_7ddebbb33f_0.get()
                            _stmt_stack[-1].append(value_64)
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                            value_67 = value_66
                            if math.isnan(value_67):
                                value_67 = 0
                            elif math.isinf(value_67):
                                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                            else:
                                value_67 = int(value_67)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            if value_68 < 0 or value_68 >= len(value_63.cells):
                                raise PortableFault(1, None)
                            value_69 = value_63.cells[value_68].get()
                            value_70 = value_69 == 61.0
                            value_71 = value_70
                            if value_70:
                                value_72 = local_t2p_l14235_68e1a85124_34
                                value_73 = value_72 < 0.0
                                value_71 = value_73
                            if value_71:
                                try:
                                    value_74 = local_t2p_l14230_7ddebbb33f_0.get()
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                                    local_t2p_l14235_68e1a85124_34 = value_76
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
                            value_77 = None
                            try:
                                value_79 = local_t2p_l14230_7ddebbb33f_0.get()
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79.get()
                                value_78 = value_80
                            except PortableFault as value_81:
                                value_77 = value_81
                                value_78 = None
                            value_82 = local_t2p_l14230_7ddebbb33f_0.get()
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                            value_85 = value_84 + 1.0
                            if value_77 is not None:
                                raise value_77
                            value_78._cell(1).value = value_85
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
                value_86 = local_t2p_l14230_7ddebbb33f_0.get()
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                local_t2p_l14236_2f52a13df9_88 = value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l14230_7ddebbb33f_0.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(125.0)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_91, value_92)
                value_94 = not (value_93)
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l14230_7ddebbb33f_0.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l14232_b19718b30a_4
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_96, value_98)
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
                with _roots.heap.scope_context:
                    try:
                        value_100 = _Vector([], 0)
                        local_t2p_l14237_61bc0fbded_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l14237_61bc0fbded_100)
                    value_103 = value_102
                local_t2p_l14238_f8f4ac217d_103 = _roots.bind(_Cell(value_103))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l14235_68e1a85124_34
                value_106 = value_105 < 0.0
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l14230_7ddebbb33f_0.get()
                        _stmt_stack[-1].append(value_107)
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                        _stmt_stack[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l14234_1595c4244f_32
                        value_112 = value_111
                        if math.isnan(value_112):
                            value_112 = 0
                        elif math.isinf(value_112):
                            value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                        else:
                            value_112 = int(value_112)
                        value_113 = int(value_112) & ((1 << 64) - 1)
                        value_114 = local_t2p_l14236_2f52a13df9_88
                        value_115 = value_114
                        if math.isnan(value_115):
                            value_115 = 0
                        elif math.isinf(value_115):
                            value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                        else:
                            value_115 = int(value_115)
                        value_116 = int(value_115) & ((1 << 64) - 1)
                        if value_113 < 0 or value_116 < value_113 or value_116 > len(value_110.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_117 = _roots.keep(bytearray())
                        for value_118 in range(value_113, value_116):
                            value_119 = _roots.keep(value_110.cells[value_118].get())
                            if not (0 <= value_119 <= 65535) or int(value_119) != value_119:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_120 = int(value_119)
                            value_117.append(value_120 & 255)
                            value_117.append(value_120 >> 8)
                        try:
                            value_121 = value_117.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        local_t2p_l14239_6afcf3c265_121 = value_121
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l14239_6afcf3c265_121
                        value_124 = "gc=" + value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l14238_f8f4ac217d_103.value = value_126
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l14238_f8f4ac217d_103.get()
                        _stmt_stack[-1].append(value_127)
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = len(value_128.cells)
                        value_130 = int(value_129) & ((1 << 64) - 1)
                        value_131 = float(value_130)
                        value_132 = value_131 == 0.0
                        if value_132:
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l14239_6afcf3c265_121
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_134)
                                _stmt_stack[-1].append(value_135)
                                local_t2p_l14238_f8f4ac217d_103.value = value_135
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_136 = local_t2p_l14230_7ddebbb33f_0.get()
                        _stmt_stack[-1].append(value_136)
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                        _stmt_stack[-1].append(value_138)
                        if value_138 is None:
                            raise PortableFault(1, None)
                        value_139 = value_138.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l14234_1595c4244f_32
                        value_141 = value_140
                        if math.isnan(value_141):
                            value_141 = 0
                        elif math.isinf(value_141):
                            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
                        else:
                            value_141 = int(value_141)
                        value_142 = int(value_141) & ((1 << 64) - 1)
                        value_143 = local_t2p_l14235_68e1a85124_34
                        value_144 = value_143
                        if math.isnan(value_144):
                            value_144 = 0
                        elif math.isinf(value_144):
                            value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                        else:
                            value_144 = int(value_144)
                        value_145 = int(value_144) & ((1 << 64) - 1)
                        if value_142 < 0 or value_145 < value_142 or value_145 > len(value_139.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_146 = _roots.keep(bytearray())
                        for value_147 in range(value_142, value_145):
                            value_148 = _roots.keep(value_139.cells[value_147].get())
                            if not (0 <= value_148 <= 65535) or int(value_148) != value_148:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_149 = int(value_148)
                            value_146.append(value_149 & 255)
                            value_146.append(value_149 >> 8)
                        try:
                            value_150 = value_146.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        local_t2p_l14240_e9abb8ba4f_150 = value_150
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l14240_e9abb8ba4f_150
                        value_153 = value_152 == "Script"
                        value_154 = value_153
                        if not value_153:
                            value_155 = local_t2p_l14240_e9abb8ba4f_150
                            value_156 = value_155 == "sc"
                            value_154 = value_156
                        value_157 = value_154
                        if not value_154:
                            value_158 = local_t2p_l14240_e9abb8ba4f_150
                            value_159 = value_158 == "Script_Extensions"
                            value_157 = value_159
                        value_160 = value_157
                        if not value_157:
                            value_161 = local_t2p_l14240_e9abb8ba4f_150
                            value_162 = value_161 == "scx"
                            value_160 = value_162
                        if value_160:
                            _stmt_stack.append([])
                            try:
                                value_163 = local_t2p_l14240_e9abb8ba4f_150
                                value_164 = value_163 == "Script"
                                value_165 = value_164
                                if not value_164:
                                    value_166 = local_t2p_l14240_e9abb8ba4f_150
                                    value_167 = value_166 == "sc"
                                    value_165 = value_167
                                if value_165:
                                    value_168 = "sc="
                                else:
                                    value_168 = "scx="
                                local_t2p_l14241_eb0c1691fb_168 = value_168
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l14241_eb0c1691fb_168
                                value_171 = local_t2p_l14230_7ddebbb33f_0.get()
                                _stmt_stack[-1].append(value_171)
                                if value_171 is None:
                                    raise PortableFault(1, None)
                                value_172 = value_171.get()
                                _stmt_stack[-1].append(value_172)
                                value_173 = (value_172._fields[0].get() if value_172._addressed & (1 << 0) else value_172._fields[0])
                                _stmt_stack[-1].append(value_173)
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _stmt_stack[-1].append(value_174)
                                value_175 = local_t2p_l14235_68e1a85124_34
                                value_176 = value_175 + 1.0
                                value_177 = value_176
                                if math.isnan(value_177):
                                    value_177 = 0
                                elif math.isinf(value_177):
                                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                                else:
                                    value_177 = int(value_177)
                                value_178 = int(value_177) & ((1 << 64) - 1)
                                value_179 = local_t2p_l14236_2f52a13df9_88
                                value_180 = value_179
                                if math.isnan(value_180):
                                    value_180 = 0
                                elif math.isinf(value_180):
                                    value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                else:
                                    value_180 = int(value_180)
                                value_181 = int(value_180) & ((1 << 64) - 1)
                                if value_178 < 0 or value_181 < value_178 or value_181 > len(value_174.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_182 = _roots.keep(bytearray())
                                for value_183 in range(value_178, value_181):
                                    value_184 = _roots.keep(value_174.cells[value_183].get())
                                    if not (0 <= value_184 <= 65535) or int(value_184) != value_184:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_185 = int(value_184)
                                    value_182.append(value_185 & 255)
                                    value_182.append(value_185 >> 8)
                                try:
                                    value_186 = value_182.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_187 = value_170 + value_186
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_188)
                                _stmt_stack[-1].append(value_189)
                                local_t2p_l14238_f8f4ac217d_103.value = value_189
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_190 = local_t2p_l14240_e9abb8ba4f_150
                        value_191 = value_190 == "General_Category"
                        value_192 = value_191
                        if not value_191:
                            value_193 = local_t2p_l14240_e9abb8ba4f_150
                            value_194 = value_193 == "gc"
                            value_192 = value_194
                        if value_192:
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l14230_7ddebbb33f_0.get()
                                _stmt_stack[-1].append(value_195)
                                if value_195 is None:
                                    raise PortableFault(1, None)
                                value_196 = value_195.get()
                                _stmt_stack[-1].append(value_196)
                                value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                                _stmt_stack[-1].append(value_197)
                                if value_197 is None:
                                    raise PortableFault(1, None)
                                value_198 = value_197.get()
                                _stmt_stack[-1].append(value_198)
                                value_199 = local_t2p_l14235_68e1a85124_34
                                value_200 = value_199 + 1.0
                                value_201 = value_200
                                if math.isnan(value_201):
                                    value_201 = 0
                                elif math.isinf(value_201):
                                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                else:
                                    value_201 = int(value_201)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                value_203 = local_t2p_l14236_2f52a13df9_88
                                value_204 = value_203
                                if math.isnan(value_204):
                                    value_204 = 0
                                elif math.isinf(value_204):
                                    value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                else:
                                    value_204 = int(value_204)
                                value_205 = int(value_204) & ((1 << 64) - 1)
                                if value_202 < 0 or value_205 < value_202 or value_205 > len(value_198.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_206 = _roots.keep(bytearray())
                                for value_207 in range(value_202, value_205):
                                    value_208 = _roots.keep(value_198.cells[value_207].get())
                                    if not (0 <= value_208 <= 65535) or int(value_208) != value_208:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_209 = int(value_208)
                                    value_206.append(value_209 & 255)
                                    value_206.append(value_209 >> 8)
                                try:
                                    value_210 = value_206.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_211 = "gc=" + value_210
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_212)
                                _stmt_stack[-1].append(value_213)
                                local_t2p_l14238_f8f4ac217d_103.value = value_213
                            except (_Return, _Thrown) as _stmt_error:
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
                value_214 = local_t2p_l14238_f8f4ac217d_103.get()
                _stmt_stack[-1].append(value_214)
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214.get()
                _stmt_stack[-1].append(value_215)
                value_216 = len(value_215.cells)
                value_217 = int(value_216) & ((1 << 64) - 1)
                value_218 = float(value_217)
                value_219 = value_218 == 0.0
                if value_219:
                    _stmt_stack.append([])
                    try:
                        value_220 = local_t2p_l14230_7ddebbb33f_0.get()
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l14232_b19718b30a_4
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_221, value_223)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_225 = local_t2p_l14233_902e613360_9
                value_226 = value_225
                if value_225:
                    value_227 = local_t2p_l14230_7ddebbb33f_0.get()
                    _stmt_stack[-1].append(value_227)
                    if value_227 is None:
                        raise PortableFault(1, None)
                    value_228 = value_227.get()
                    _stmt_stack[-1].append(value_228)
                    value_229 = (value_228._fields[3].get() if value_228._addressed & (1 << 3) else value_228._fields[3])
                    value_230 = value_229
                    if value_229:
                        value_231 = local_t2p_l14230_7ddebbb33f_0.get()
                        _stmt_stack[-1].append(value_231)
                        if value_231 is None:
                            raise PortableFault(1, None)
                        value_232 = value_231.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = (value_232._fields[4].get() if value_232._addressed & (1 << 4) else value_232._fields[4])
                        value_230 = value_233
                    value_234 = not (value_230)
                    value_226 = value_234
                if value_226:
                    value_236 = local_t2p_l14238_f8f4ac217d_103.get()
                    _stmt_stack[-1].append(value_236)
                    value_237 = _Cell(value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = _Cell(1114111.0)
                    _stmt_stack[-1].append(value_238)
                    value_239 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e(state, value_237, value_238)
                    _stmt_stack[-1].append(value_239)
                    value_235 = value_239
                else:
                    value_240 = local_t2p_l14238_f8f4ac217d_103.get()
                    _stmt_stack[-1].append(value_240)
                    value_235 = value_240
                _roots.operands[0].append(value_235)
                return value_235
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389 = False
def fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389(state, local_t2p_l14303_188b3a781b_0):
    "Generated function: fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389"
    global _linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389, unit_4f482208d373, unit_74a9ef478e7d, unit_8464c6923070, unit_881de94e997a, unit_9770eb13ba5c, unit_e9a86ac3d944, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389 = True
    with state._heap.frame(state, (local_t2p_l14303_188b3a781b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l14303_188b3a781b_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l14303_188b3a781b_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l14303_188b3a781b_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(94.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_12, value_13)
                local_t2p_l14304_1e71c09be1_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_16 = _Vector([], 0)
                        local_t2p_l14305_cec815ac6b_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l14305_cec815ac6b_16)
                    value_19 = value_18
                local_t2p_l14306_94cec0a52e_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_21 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_22 = local_t2p_l14303_188b3a781b_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_23)
                                    value_25 = value_24 < 0.0
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l14304_1e71c09be1_14
                                            _stmt_stack.append([])
                                            try:
                                                value_27 = local_t2p_l14303_188b3a781b_0.get()
                                                _stmt_stack[-1].append(value_27)
                                                value_28 = _Cell(value_27)
                                                _stmt_stack[-1].append(value_28)
                                                value_29 = _Cell("Unterminated character class")
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_28, value_29)
                                                _stmt_stack[-1].append(value_30)
                                                _roots.operands[0].append(value_30)
                                                return (value_30,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_26()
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
                                    value_31 = local_t2p_l14303_188b3a781b_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(93.0)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_32, value_33)
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l14304_1e71c09be1_14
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
                                        value_35()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            local_t2p_l14307_4889977d52_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_38 = _roots.keep(local_t2p_l14307_4889977d52_36)
                                        value_39 = value_38
                                    local_t2p_l14308_1ffd7fda73_39 = _roots.bind(_Cell(value_39))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l14303_188b3a781b_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l14308_1ffd7fda73_39.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_881de94e997a.fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, value_42, value_44)
                                    local_t2p_l14309_d02487adcb_45 = value_45
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l14303_188b3a781b_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_48)
                                    value_50 = value_49 == 45.0
                                    value_51 = value_50
                                    if value_50:
                                        value_52 = local_t2p_l14303_188b3a781b_0.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_53, value_54)
                                        value_56 = value_55 != 93.0
                                        value_51 = value_56
                                    value_57 = value_51
                                    if value_51:
                                        value_58 = local_t2p_l14303_188b3a781b_0.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_59, value_60)
                                        value_62 = value_61 >= 0.0
                                        value_57 = value_62
                                    if value_57:
                                        def value_63():
                                            nonlocal local_t2p_l14304_1e71c09be1_14, local_t2p_l14309_d02487adcb_45
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_64 = None
                                                    try:
                                                        value_66 = local_t2p_l14303_188b3a781b_0.get()
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        value_65 = value_67
                                                    except PortableFault as value_68:
                                                        value_64 = value_68
                                                        value_65 = None
                                                    value_69 = local_t2p_l14303_188b3a781b_0.get()
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                                    value_72 = value_71 + 1.0
                                                    if value_64 is not None:
                                                        raise value_64
                                                    value_65._cell(1).value = value_72
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_73 = _Vector([], 0)
                                                            local_t2p_l14310_d8a1f74ab3_73 = _roots.bind(_Cell(value_73))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_75 = _roots.keep(local_t2p_l14310_d8a1f74ab3_73)
                                                        value_76 = value_75
                                                    local_t2p_l14311_d6388a40ab_76 = value_76
                                                    _roots.scopes[-1].append(local_t2p_l14311_d6388a40ab_76)
                                                _stmt_stack.append([])
                                                try:
                                                    value_78 = local_t2p_l14303_188b3a781b_0.get()
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = local_t2p_l14311_d6388a40ab_76
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = unit_881de94e997a.fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, value_79, value_81)
                                                    local_t2p_l14312_b619392541_82 = value_82
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_84 = local_t2p_l14309_d02487adcb_45
                                                    value_85 = value_84
                                                    if value_84:
                                                        value_86 = local_t2p_l14312_b619392541_82
                                                        value_85 = value_86
                                                    if value_85:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l14308_1ffd7fda73_39.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = 0.0
                                                            if math.isnan(value_89):
                                                                value_89 = 0
                                                            elif math.isinf(value_89):
                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                            else:
                                                                value_89 = int(value_89)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            if value_90 < 0 or value_90 >= len(value_88.cells):
                                                                raise PortableFault(1, None)
                                                            value_91 = value_88.cells[value_90].get()
                                                            value_92 = local_t2p_l14311_d6388a40ab_76
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = 0.0
                                                            if math.isnan(value_94):
                                                                value_94 = 0
                                                            elif math.isinf(value_94):
                                                                value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                            else:
                                                                value_94 = int(value_94)
                                                            value_95 = int(value_94) & ((1 << 64) - 1)
                                                            if value_95 < 0 or value_95 >= len(value_93.cells):
                                                                raise PortableFault(1, None)
                                                            value_96 = value_93.cells[value_95].get()
                                                            value_97 = value_91 > value_96
                                                            if value_97:
                                                                with _roots.heap.statement_context:
                                                                    value_98 = local_t2p_l14303_188b3a781b_0.get()
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = _Cell(value_98)
                                                                    _stmt_stack[-1].append(value_99)
                                                                    value_100 = _Cell("Range out of order in character class")
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_99, value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    _roots.operands[0].append(value_101)
                                                                    return (value_101,)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l14306_94cec0a52e_19.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = local_t2p_l14308_1ffd7fda73_39.get()
                                                            _stmt_stack[-1].append(value_104)
                                                            if value_104 is None:
                                                                raise PortableFault(1, None)
                                                            value_105 = value_104.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = 0.0
                                                            if math.isnan(value_106):
                                                                value_106 = 0
                                                            elif math.isinf(value_106):
                                                                value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                                            else:
                                                                value_106 = int(value_106)
                                                            value_107 = int(value_106) & ((1 << 64) - 1)
                                                            if value_107 < 0 or value_107 >= len(value_105.cells):
                                                                raise PortableFault(1, None)
                                                            value_108 = value_105.cells[value_107].get()
                                                            value_109 = value_103.capacity
                                                            try:
                                                                value_103.cells.append(_Cell(value_108))
                                                                value_110 = len(value_103.cells)
                                                                value_103.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                                                if value_103.capacity != value_109:
                                                                    value_103.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_111 = local_t2p_l14306_94cec0a52e_19.get()
                                                            _stmt_stack[-1].append(value_111)
                                                            if value_111 is None:
                                                                raise PortableFault(1, None)
                                                            value_112 = value_111.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = local_t2p_l14311_d6388a40ab_76
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_114 = value_113.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = 0.0
                                                            if math.isnan(value_115):
                                                                value_115 = 0
                                                            elif math.isinf(value_115):
                                                                value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                                            else:
                                                                value_115 = int(value_115)
                                                            value_116 = int(value_115) & ((1 << 64) - 1)
                                                            if value_116 < 0 or value_116 >= len(value_114.cells):
                                                                raise PortableFault(1, None)
                                                            value_117 = value_114.cells[value_116].get()
                                                            value_118 = value_112.capacity
                                                            try:
                                                                value_112.cells.append(_Cell(value_117))
                                                                value_119 = len(value_112.cells)
                                                                value_112.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                                                                if value_112.capacity != value_118:
                                                                    value_112.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_120 = local_t2p_l14303_188b3a781b_0.get()
                                                            _stmt_stack[-1].append(value_120)
                                                            if value_120 is None:
                                                                raise PortableFault(1, None)
                                                            value_121 = value_120.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                                                            if value_122:
                                                                with _roots.heap.statement_context:
                                                                    value_123 = local_t2p_l14303_188b3a781b_0.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _Cell(value_123)
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = _Cell("Invalid character class")
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_124, value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    _roots.operands[0].append(value_126)
                                                                    return (value_126,)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_127 = local_t2p_l14306_94cec0a52e_19.get()
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = _Cell(value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = local_t2p_l14308_1ffd7fda73_39.get()
                                                                    _stmt_stack[-1].append(value_129)
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_128, value_130)
                                                                with _roots.heap.statement_context:
                                                                    value_132 = local_t2p_l14306_94cec0a52e_19.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    if value_132 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_133 = value_132.get()
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = value_133.capacity
                                                                    try:
                                                                        value_133.cells.append(_Cell(45.0))
                                                                        value_135 = len(value_133.cells)
                                                                        value_133.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                                                        if value_133.capacity != value_134:
                                                                            value_133.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_136 = local_t2p_l14306_94cec0a52e_19.get()
                                                                    _stmt_stack[-1].append(value_136)
                                                                    if value_136 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_137 = value_136.get()
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = value_137.capacity
                                                                    try:
                                                                        value_137.cells.append(_Cell(45.0))
                                                                        value_139 = len(value_137.cells)
                                                                        value_137.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                                                                        if value_137.capacity != value_138:
                                                                            value_137.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                                with _roots.heap.statement_context:
                                                                    value_140 = local_t2p_l14306_94cec0a52e_19.get()
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = _Cell(value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = local_t2p_l14311_d6388a40ab_76
                                                                    value_143 = _Cell(value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_141, value_143)
                                        _forwarded = value_63()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_145():
                                            nonlocal local_t2p_l14304_1e71c09be1_14, local_t2p_l14309_d02487adcb_45
                                            _stmt_stack.append([])
                                            try:
                                                value_146 = local_t2p_l14306_94cec0a52e_19.get()
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = _Cell(value_146)
                                                _stmt_stack[-1].append(value_147)
                                                value_148 = local_t2p_l14308_1ffd7fda73_39.get()
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell(value_148)
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_147, value_149)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_145()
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
                value_151 = local_t2p_l14303_188b3a781b_0.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = local_t2p_l14306_94cec0a52e_19.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l14304_1e71c09be1_14
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_152, value_156, value_158)
                _stmt_stack[-1].append(value_159)
                _roots.operands[0].append(value_159)
                return value_159
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_regexp_ts_previousPosition_36803__c4a8cedcb5(state, local_t2p_l14377_9bbbce8b56_0, local_t2p_l14378_ca8d31db3f_1, local_t2p_l14379_c7e2078a45_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_previousPosition_36803__c4a8cedcb5"
    with state._heap.frame(state, (local_t2p_l14377_9bbbce8b56_0, local_t2p_l14378_ca8d31db3f_1, local_t2p_l14379_c7e2078a45_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14378_ca8d31db3f_1.get()
                value_5 = value_4 <= 0.0
                if value_5:
                    try:
                        value_6 = -(1.0)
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
            try:
                value_7 = local_t2p_l14378_ca8d31db3f_1.get()
                value_8 = value_7 - 1.0
                local_t2p_l14380_09539a2491_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l14379_c7e2078a45_2.get()
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l14380_09539a2491_8
                    value_13 = value_12 > 0.0
                    value_11 = value_13
                value_14 = value_11
                if value_11:
                    value_15 = local_t2p_l14377_9bbbce8b56_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l14380_09539a2491_8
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
                    value_21 = value_20 >= 56320.0
                    value_14 = value_21
                value_22 = value_14
                if value_14:
                    value_23 = local_t2p_l14377_9bbbce8b56_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l14380_09539a2491_8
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
                    value_29 = value_28 <= 57343.0
                    value_22 = value_29
                value_30 = value_22
                if value_22:
                    value_31 = local_t2p_l14377_9bbbce8b56_0.get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l14380_09539a2491_8
                    value_34 = value_33 - 1.0
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_32.cells):
                        raise PortableFault(1, None)
                    value_37 = value_32.cells[value_36].get()
                    value_38 = value_37 >= 55296.0
                    value_30 = value_38
                value_39 = value_30
                if value_30:
                    value_40 = local_t2p_l14377_9bbbce8b56_0.get()
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l14380_09539a2491_8
                    value_43 = value_42 - 1.0
                    value_44 = value_43
                    if math.isnan(value_44):
                        value_44 = 0
                    elif math.isinf(value_44):
                        value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                    else:
                        value_44 = int(value_44)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    if value_45 < 0 or value_45 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_46 = value_41.cells[value_45].get()
                    value_47 = value_46 <= 56319.0
                    value_39 = value_47
                if value_39:
                    try:
                        value_48 = local_t2p_l14380_09539a2491_8
                        value_49 = value_48 - 1.0
                        local_t2p_l14380_09539a2491_8 = value_49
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
                value_50 = local_t2p_l14380_09539a2491_8
                return value_50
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

_linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb = False
def fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb(state, local_t2p_l14688_01f835ed1a_0, local_t2p_l14689_c162ee1779_1):
    "Generated function: fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb"
    global _linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb, unit_51fda80c043a, unit_74a9ef478e7d, unit_8464c6923070, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb = True
    with state._heap.frame(state, (local_t2p_l14688_01f835ed1a_0, local_t2p_l14689_c162ee1779_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14688_01f835ed1a_0.get()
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
                    value_10 = local_t2p_l14688_01f835ed1a_0.get()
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
                local_t2p_l14690_53d8573ea7_16 = value_9
                _roots.scopes[-1].append(local_t2p_l14690_53d8573ea7_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l14688_01f835ed1a_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 > 1.0
                if value_23:
                    value_25 = local_t2p_l14688_01f835ed1a_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = 1.0
                    if math.isnan(value_27):
                        value_27 = 0
                    elif math.isinf(value_27):
                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                    else:
                        value_27 = int(value_27)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    if value_28 < 0 or value_28 >= len(value_26.cells):
                        raise PortableFault(1, None)
                    value_29 = value_26.cells[value_28].get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_24 = value_30
                else:
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_31)
                    value_24 = value_31
                local_t2p_l14691_bad7168edb_31 = value_24
                _roots.scopes[-1].append(local_t2p_l14691_bad7168edb_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l14690_53d8573ea7_16
                value_34 = _storage._read_tag_722c8d56560652(value_33, _roots.operands[-1])
                value_35 = value_34 == 7
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l14690_53d8573ea7_16
                    if value_37.tag != 7:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(0)
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                    _stmt_stack[-1].append(value_40)
                    value_41 = _storage._read_tag_bd2038ed2e069f(value_40, _roots.operands[-1])
                    value_42 = value_41 == 22
                    value_36 = value_42
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l14690_53d8573ea7_16
                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_8464c6923070.fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894(state, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l14691_bad7168edb_31
                        value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                        value_50 = value_49 == 0
                        if value_50:
                            value_52 = local_t2p_l14690_53d8573ea7_16
                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333(state, value_54)
                            value_51 = value_55
                        else:
                            value_56 = local_t2p_l14691_bad7168edb_31
                            value_57 = _storage._copy_722c8d56560652(value_56, False)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_58)
                            value_51 = value_59
                        value_60 = _Cell(value_51)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_47, value_60)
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
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l14689_c162ee1779_1.get()
                if value_62:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l14690_53d8573ea7_16
                            value_64 = _storage._copy_722c8d56560652(value_63, False)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("source")
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l14692_0d3fee87b7_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l14692_0d3fee87b7_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l14691_bad7168edb_31
                            value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                            value_71 = value_70 == 0
                            if value_71:
                                value_73 = local_t2p_l14690_53d8573ea7_16
                                value_74 = _storage._copy_722c8d56560652(value_73, False)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("flags")
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, value_76)
                                _stmt_stack[-1].append(value_77)
                                value_72 = value_77
                            else:
                                value_78 = local_t2p_l14691_bad7168edb_31
                                value_79 = _storage._copy_722c8d56560652(value_78, False)
                                _stmt_stack[-1].append(value_79)
                                value_72 = value_79
                            local_t2p_l14693_0e68273656_79 = value_72
                            _roots.scopes[-1].append(local_t2p_l14693_0e68273656_79)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_81 = local_t2p_l14692_0d3fee87b7_67
                            value_82 = _storage._read_tag_722c8d56560652(value_81, _roots.operands[-1])
                            value_83 = value_82 == 0
                            if value_83:
                                value_85 = ""
                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                _stmt_stack[-1].append(value_86)
                                state._heap.poll()
                                value_84 = value_86
                            else:
                                value_87 = local_t2p_l14692_0d3fee87b7_67
                                value_88 = _storage._copy_722c8d56560652(value_87, False)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_84 = value_90
                            value_91 = _Cell(value_84)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l14693_0e68273656_79
                            value_93 = _storage._read_tag_722c8d56560652(value_92, _roots.operands[-1])
                            value_94 = value_93 == 0
                            if value_94:
                                value_95 = ""
                            else:
                                value_96 = local_t2p_l14693_0e68273656_79
                                value_97 = _storage._copy_722c8d56560652(value_96, False)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_98)
                                value_95 = value_99
                            value_100 = _Cell(value_95)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_91, value_100)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l14690_53d8573ea7_16
                value_103 = _storage._read_tag_722c8d56560652(value_102, _roots.operands[-1])
                value_104 = value_103 == 0
                if value_104:
                    value_106 = ""
                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                    _stmt_stack[-1].append(value_107)
                    state._heap.poll()
                    value_105 = value_107
                else:
                    value_108 = local_t2p_l14690_53d8573ea7_16
                    value_109 = _storage._copy_722c8d56560652(value_108, False)
                    _stmt_stack[-1].append(value_109)
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_105 = value_111
                value_112 = _Cell(value_105)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l14691_bad7168edb_31
                value_114 = _storage._read_tag_722c8d56560652(value_113, _roots.operands[-1])
                value_115 = value_114 == 0
                if value_115:
                    value_116 = ""
                else:
                    value_117 = local_t2p_l14691_bad7168edb_31
                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_119)
                    value_116 = value_120
                value_121 = _Cell(value_116)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_112, value_121)
                _stmt_stack[-1].append(value_122)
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

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd(state, local_t2p_l14708_718685fe9b_0, local_t2p_l14709_dc1ed8ee0b_1, local_t2p_l14710_b780872918_2):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd"
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd, unit_5a6dc32cde16, unit_8464c6923070, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd = True
    with state._heap.frame(state, (local_t2p_l14708_718685fe9b_0, local_t2p_l14709_dc1ed8ee0b_1, local_t2p_l14710_b780872918_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14709_dc1ed8ee0b_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l14709_dc1ed8ee0b_1.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    value_10 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _reference_identity(value_9) == _reference_identity(value_10)
                    value_7 = value_11
                if value_7:
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_12)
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
                value_13 = local_t2p_l14709_dc1ed8ee0b_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 7
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l14709_dc1ed8ee0b_1.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17.tag != 7:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._read_tag_bd2038ed2e069f(value_20, _roots.operands[-1])
                    value_22 = value_21 != 22
                    value_16 = value_22
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l14708_718685fe9b_0.get()
                        value_24 = value_23 == "g"
                        if value_24:
                            value_25 = "global"
                        else:
                            value_26 = local_t2p_l14708_718685fe9b_0.get()
                            value_27 = value_26 == "i"
                            if value_27:
                                value_28 = "ignoreCase"
                            else:
                                value_29 = local_t2p_l14708_718685fe9b_0.get()
                                value_30 = value_29 == "m"
                                if value_30:
                                    value_31 = "multiline"
                                else:
                                    value_32 = local_t2p_l14708_718685fe9b_0.get()
                                    value_33 = value_32 == "s"
                                    if value_33:
                                        value_34 = "dotAll"
                                    else:
                                        value_35 = local_t2p_l14708_718685fe9b_0.get()
                                        value_36 = value_35 == "u"
                                        if value_36:
                                            value_37 = "unicode"
                                        else:
                                            value_38 = local_t2p_l14708_718685fe9b_0.get()
                                            value_39 = value_38 == "y"
                                            if value_39:
                                                value_40 = "sticky"
                                            else:
                                                value_41 = local_t2p_l14708_718685fe9b_0.get()
                                                value_42 = value_41 == "d"
                                                if value_42:
                                                    value_43 = "hasIndices"
                                                else:
                                                    value_43 = "unicodeSets"
                                                value_40 = value_43
                                            value_37 = value_40
                                        value_34 = value_37
                                    value_31 = value_34
                                value_28 = value_31
                            value_25 = value_28
                        local_t2p_l14711_6e88de808b_43 = value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l14711_6e88de808b_43
                        value_46 = value_45 + " getter called on non-RegExp object"
                        value_47 = "RegExp.prototype." + value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_48)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l14709_dc1ed8ee0b_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14708_718685fe9b_0.get()
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, value_52, value_54)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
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

def fn_t2p_rt_regexp_ts_compiledPrograms_2143___d75e4bf98c(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledPrograms_2143___d75e4bf98c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71409_6830a0b3be_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71409_6830a0b3be_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99 = False
def fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f4dd2a6380 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f4dd2a6380(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f4dd2a6380"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f4dd2a6380, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f4dd2a6380:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_f4dd2a6380 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68233_done___in_a96460d997(state)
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
