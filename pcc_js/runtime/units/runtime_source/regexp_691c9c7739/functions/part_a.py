# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc = False
def fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc(state, local_t2p_l14134_c48181ca25_0, local_t2p_l14135_33c643f548_1, local_t2p_l14136_09b09007aa_2):
    "Generated function: fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc"
    global _linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc, unit_4f482208d373, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_978244ecfe9e, unit_e9a86ac3d944, unit_ea7d341df42a, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc = True
    with state._heap.frame(state, (local_t2p_l14134_c48181ca25_0, local_t2p_l14135_33c643f548_1, local_t2p_l14136_09b09007aa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l14137_b49641e1ed_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = -(1.0)
                local_t2p_l14138_4678b12d4c_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l14134_c48181ca25_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_8)
                local_t2p_l14139_fbd6726b06_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l14139_fbd6726b06_9
                value_12 = value_11 == 42.0
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l14134_c48181ca25_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_14 = value_16
                        except PortableFault as value_17:
                            value_13 = value_17
                            value_14 = None
                        value_18 = local_t2p_l14134_c48181ca25_0.get()
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                        value_21 = value_20 + 1.0
                        if value_13 is not None:
                            raise value_13
                        value_14._cell(1).value = value_21
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l14139_fbd6726b06_9
                        value_23 = value_22 == 43.0
                        if value_23:
                            try:
                                value_24 = None
                                try:
                                    value_26 = local_t2p_l14134_c48181ca25_0.get()
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    value_25 = value_27
                                except PortableFault as value_28:
                                    value_24 = value_28
                                    value_25 = None
                                value_29 = local_t2p_l14134_c48181ca25_0.get()
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                value_32 = value_31 + 1.0
                                if value_24 is not None:
                                    raise value_24
                                value_25._cell(1).value = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l14137_b49641e1ed_3 = 1.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l14139_fbd6726b06_9
                                value_34 = value_33 == 63.0
                                if value_34:
                                    try:
                                        value_35 = None
                                        try:
                                            value_37 = local_t2p_l14134_c48181ca25_0.get()
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            value_36 = value_38
                                        except PortableFault as value_39:
                                            value_35 = value_39
                                            value_36 = None
                                        value_40 = local_t2p_l14134_c48181ca25_0.get()
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                        value_43 = value_42 + 1.0
                                        if value_35 is not None:
                                            raise value_35
                                        value_36._cell(1).value = value_43
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        local_t2p_l14138_4678b12d4c_5 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l14139_fbd6726b06_9
                                        value_45 = value_44 == 123.0
                                        value_46 = value_45
                                        if value_45:
                                            value_47 = local_t2p_l14134_c48181ca25_0.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, value_48)
                                            value_46 = value_49
                                        if value_46:
                                            def value_50():
                                                nonlocal local_t2p_l14137_b49641e1ed_3, local_t2p_l14138_4678b12d4c_5, local_t2p_l14139_fbd6726b06_9
                                                try:
                                                    value_51 = None
                                                    try:
                                                        value_53 = local_t2p_l14134_c48181ca25_0.get()
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        value_52 = value_54
                                                    except PortableFault as value_55:
                                                        value_51 = value_55
                                                        value_52 = None
                                                    value_56 = local_t2p_l14134_c48181ca25_0.get()
                                                    if value_56 is None:
                                                        raise PortableFault(1, None)
                                                    value_57 = value_56.get()
                                                    value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                                    value_59 = value_58 + 1.0
                                                    if value_51 is not None:
                                                        raise value_51
                                                    value_52._cell(1).value = value_59
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_60 = local_t2p_l14134_c48181ca25_0.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = unit_4f482208d373.fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, value_61)
                                                    local_t2p_l14137_b49641e1ed_3 = value_62
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_63 = local_t2p_l14137_b49641e1ed_3
                                                    local_t2p_l14138_4678b12d4c_5 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l14134_c48181ca25_0.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _Cell(44.0)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_65, value_66)
                                                    if value_67:
                                                        with _roots.heap.statement_context:
                                                            value_68 = local_t2p_l14134_c48181ca25_0.get()
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_69)
                                                            value_71 = value_70 == 125.0
                                                            if value_71:
                                                                value_73 = -(1.0)
                                                                value_72 = value_73
                                                            else:
                                                                value_74 = local_t2p_l14134_c48181ca25_0.get()
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = unit_4f482208d373.fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, value_75)
                                                                value_72 = value_76
                                                            local_t2p_l14138_4678b12d4c_5 = value_72
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l14134_c48181ca25_0.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(125.0)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_78, value_79)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_81 = local_t2p_l14138_4678b12d4c_5
                                                    value_82 = value_81 >= 0.0
                                                    value_83 = value_82
                                                    if value_82:
                                                        value_84 = local_t2p_l14138_4678b12d4c_5
                                                        value_85 = local_t2p_l14137_b49641e1ed_3
                                                        value_86 = value_84 < value_85
                                                        value_83 = value_86
                                                    if value_83:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l14134_c48181ca25_0.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = _Cell("numbers out of order in {} quantifier")
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_88, value_89)
                                                            _stmt_stack[-1].append(value_90)
                                                            _roots.operands[0].append(value_90)
                                                            return (value_90,)
                                                    else:
                                                        pass
                                            _forwarded = value_50()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            def value_91():
                                                nonlocal local_t2p_l14137_b49641e1ed_3, local_t2p_l14138_4678b12d4c_5, local_t2p_l14139_fbd6726b06_9
                                                _stmt_stack.append([])
                                                try:
                                                    value_92 = local_t2p_l14135_33c643f548_1.get()
                                                    _stmt_stack[-1].append(value_92)
                                                    _roots.operands[0].append(value_92)
                                                    return (value_92,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_91()
                                            if _forwarded is not None:
                                                return _forwarded[0]
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l14137_b49641e1ed_3
                value_94 = value_93 > 1000000.0
                value_95 = value_94
                if not value_94:
                    value_96 = local_t2p_l14138_4678b12d4c_5
                    value_97 = value_96 > 1000000.0
                    value_95 = value_97
                value_98 = value_95
                if not value_95:
                    value_99 = local_t2p_l14137_b49641e1ed_3
                    value_100 = local_t2p_l14135_33c643f548_1.get()
                    _stmt_stack[-1].append(value_100)
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = len(value_101.cells)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    value_104 = float(value_103)
                    value_105 = value_104 + 3.0
                    value_106 = value_99 * value_105
                    value_107 = value_106 > 1000000.0
                    value_98 = value_107
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_108 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_108)
                        _stmt_stack[-1].append(value_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_110 = _Vector([], 0)
                                local_t2p_l14140_d5c0a96192_110 = _roots.bind(_Cell(value_110))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = _roots.keep(local_t2p_l14140_d5c0a96192_110)
                            value_113 = value_112
                        _roots.operands[0].append(value_113)
                        return value_113
                    except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l14134_c48181ca25_0.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(63.0)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_115, value_116)
                value_118 = not (value_117)
                local_t2p_l14141_23cea77dfb_118 = value_118
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_120 = _Vector([], 0)
                        local_t2p_l14142_57d1df0157_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l14142_57d1df0157_120)
                    value_123 = value_122
                local_t2p_l14143_203d8c2a10_123 = value_123
                _roots.scopes[-1].append(local_t2p_l14143_203d8c2a10_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_125 = local_t2p_l14134_c48181ca25_0.get()
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = (value_126._fields[7].get() if value_126._addressed & (1 << 7) else value_126._fields[7])
                value_128 = local_t2p_l14136_09b09007aa_2.get()
                value_129 = value_127 >= value_128
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l14143_203d8c2a10_123
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = value_131.capacity
                        try:
                            value_131.cells.append(_Cell(12.0))
                            value_133 = len(value_131.cells)
                            value_131.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                            if value_131.capacity != value_132:
                                value_131.owner = object()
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
                        value_134 = local_t2p_l14143_203d8c2a10_123
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l14136_09b09007aa_2.get()
                        value_137 = value_136 * 2.0
                        value_138 = value_135.capacity
                        try:
                            value_135.cells.append(_Cell(value_137))
                            value_139 = len(value_135.cells)
                            value_135.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                            if value_135.capacity != value_138:
                                value_135.owner = object()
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
                        value_140 = local_t2p_l14143_203d8c2a10_123
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l14134_c48181ca25_0.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[7].get() if value_143._addressed & (1 << 7) else value_143._fields[7])
                        value_145 = value_144 + 1.0
                        value_146 = value_145 * 2.0
                        value_147 = value_141.capacity
                        try:
                            value_141.cells.append(_Cell(value_146))
                            value_148 = len(value_141.cells)
                            value_141.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                            if value_141.capacity != value_147:
                                value_141.owner = object()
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
            _stmt_stack.append([])
            try:
                value_149 = local_t2p_l14138_4678b12d4c_5
                value_150 = value_149 < 0.0
                if value_150:
                    value_152 = local_t2p_l14137_b49641e1ed_3
                    value_151 = value_152
                else:
                    value_153 = local_t2p_l14138_4678b12d4c_5
                    value_151 = value_153
                value_154 = value_151 > 1.0
                value_155 = value_154
                if value_154:
                    value_156 = local_t2p_l14138_4678b12d4c_5
                    value_157 = value_156 < 0.0
                    if value_157:
                        value_159 = local_t2p_l14137_b49641e1ed_3
                        value_158 = value_159
                    else:
                        value_160 = local_t2p_l14138_4678b12d4c_5
                        value_158 = value_160
                    value_161 = local_t2p_l14135_33c643f548_1.get()
                    _stmt_stack[-1].append(value_161)
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161.get()
                    _stmt_stack[-1].append(value_162)
                    value_163 = len(value_162.cells)
                    value_164 = int(value_163) & ((1 << 64) - 1)
                    value_165 = float(value_164)
                    value_166 = local_t2p_l14143_203d8c2a10_123
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166.get()
                    _stmt_stack[-1].append(value_167)
                    value_168 = len(value_167.cells)
                    value_169 = int(value_168) & ((1 << 64) - 1)
                    value_170 = float(value_169)
                    value_171 = value_165 + value_170
                    value_172 = value_171 + 7.0
                    value_173 = value_158 * value_172
                    value_174 = value_173 > 128.0
                    value_155 = value_174
                if value_155:
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l14134_c48181ca25_0.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l14135_33c643f548_1.get()
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = local_t2p_l14143_203d8c2a10_123
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l14137_b49641e1ed_3
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = local_t2p_l14138_4678b12d4c_5
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l14141_23cea77dfb_118
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_counted_13850____5612539677(state, value_176, value_178, value_180, value_182, value_184, value_186)
                        _stmt_stack[-1].append(value_187)
                        _roots.operands[0].append(value_187)
                        return value_187
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_188 = _Vector([], 0)
                        local_t2p_l14144_df1468ea37_188 = _roots.bind(_Cell(value_188))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_190 = _roots.keep(local_t2p_l14144_df1468ea37_188)
                    value_191 = value_190
                local_t2p_l14145_efbe487847_191 = value_191
                _roots.scopes[-1].append(local_t2p_l14145_efbe487847_191)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14146_2dace994a7_192 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_194 = local_t2p_l14146_2dace994a7_192
                            value_195 = local_t2p_l14137_b49641e1ed_3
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
                                value_198 = local_t2p_l14145_efbe487847_191
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = local_t2p_l14143_203d8c2a10_123
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_199, value_201)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_203 = local_t2p_l14145_efbe487847_191
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l14135_33c643f548_1.get()
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_204, value_206)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_208 = local_t2p_l14146_2dace994a7_192
                                value_209 = value_208 + 1.0
                                local_t2p_l14146_2dace994a7_192 = value_209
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
                value_210 = local_t2p_l14138_4678b12d4c_5
                value_211 = local_t2p_l14137_b49641e1ed_3
                value_212 = value_210 == value_211
                if value_212:
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l14134_c48181ca25_0.get()
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = local_t2p_l14145_efbe487847_191
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_214, value_216)
                        _stmt_stack[-1].append(value_217)
                        _roots.operands[0].append(value_217)
                        return value_217
                    except (_Return, _Thrown) as _stmt_error:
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
                value_218 = local_t2p_l14138_4678b12d4c_5
                value_219 = value_218 < 0.0
                if value_219:
                    with _roots.heap.scope_context:
                        try:
                            value_220 = local_t2p_l14134_c48181ca25_0.get()
                            if value_220 is None:
                                raise PortableFault(1, None)
                            value_221 = value_220.get()
                            value_222 = (value_221._fields[9].get() if value_221._addressed & (1 << 9) else value_221._fields[9])
                            local_t2p_l14147_bc1ef47927_222 = value_222
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_224 = None
                            try:
                                value_226 = local_t2p_l14134_c48181ca25_0.get()
                                if value_226 is None:
                                    raise PortableFault(1, None)
                                value_227 = value_226.get()
                                value_225 = value_227
                            except PortableFault as value_228:
                                value_224 = value_228
                                value_225 = None
                            value_229 = local_t2p_l14134_c48181ca25_0.get()
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229.get()
                            value_231 = (value_230._fields[9].get() if value_230._addressed & (1 << 9) else value_230._fields[9])
                            value_232 = value_231 + 1.0
                            if value_224 is not None:
                                raise value_224
                            value_225._cell(9).value = value_232
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_233 = _Cell(13.0)
                                    value_234 = local_t2p_l14147_bc1ef47927_222
                                    value_235 = _Cell(value_234)
                                    value_236 = _Vector([value_233, value_235], 2)
                                    local_t2p_l14148_c0b9f60c96_236 = _roots.bind(_Cell(value_236))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_238 = _roots.keep(local_t2p_l14148_c0b9f60c96_236)
                                value_239 = value_238
                            local_t2p_l14149_3eb706fcc4_239 = value_239
                            _roots.scopes[-1].append(local_t2p_l14149_3eb706fcc4_239)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_241 = local_t2p_l14149_3eb706fcc4_239
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = local_t2p_l14143_203d8c2a10_123
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_242, value_244)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_246 = local_t2p_l14149_3eb706fcc4_239
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l14135_33c643f548_1.get()
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_247, value_249)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_251 = local_t2p_l14149_3eb706fcc4_239
                            if value_251 is None:
                                raise PortableFault(1, None)
                            value_252 = value_251.get()
                            _stmt_stack[-1].append(value_252)
                            value_253 = value_252.capacity
                            try:
                                value_252.cells.append(_Cell(14.0))
                                value_254 = len(value_252.cells)
                                value_252.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
                                if value_252.capacity != value_253:
                                    value_252.owner = object()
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
                            value_255 = local_t2p_l14149_3eb706fcc4_239
                            if value_255 is None:
                                raise PortableFault(1, None)
                            value_256 = value_255.get()
                            _stmt_stack[-1].append(value_256)
                            value_257 = local_t2p_l14147_bc1ef47927_222
                            value_258 = value_256.capacity
                            try:
                                value_256.cells.append(_Cell(value_257))
                                value_259 = len(value_256.cells)
                                value_256.capacity = value_258 if value_259 <= value_258 else max(value_259, max(1, value_258 * 2))
                                if value_256.capacity != value_258:
                                    value_256.owner = object()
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
                            value_260 = local_t2p_l14149_3eb706fcc4_239
                            if value_260 is None:
                                raise PortableFault(1, None)
                            value_261 = value_260.get()
                            value_262 = len(value_261.cells)
                            value_263 = int(value_262) & ((1 << 64) - 1)
                            value_264 = float(value_263)
                            value_265 = 3.0 + value_264
                            value_266 = value_265 + 2.0
                            local_t2p_l14150_3a20eec245_266 = value_266
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_268 = local_t2p_l14145_efbe487847_191
                            if value_268 is None:
                                raise PortableFault(1, None)
                            value_269 = value_268.get()
                            _stmt_stack[-1].append(value_269)
                            value_270 = value_269.capacity
                            try:
                                value_269.cells.append(_Cell(4.0))
                                value_271 = len(value_269.cells)
                                value_269.capacity = value_270 if value_271 <= value_270 else max(value_271, max(1, value_270 * 2))
                                if value_269.capacity != value_270:
                                    value_269.owner = object()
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
                            value_272 = local_t2p_l14145_efbe487847_191
                            if value_272 is None:
                                raise PortableFault(1, None)
                            value_273 = value_272.get()
                            _stmt_stack[-1].append(value_273)
                            value_274 = local_t2p_l14141_23cea77dfb_118
                            if value_274:
                                value_275 = 3.0
                            else:
                                value_276 = local_t2p_l14150_3a20eec245_266
                                value_275 = value_276
                            value_277 = value_273.capacity
                            try:
                                value_273.cells.append(_Cell(value_275))
                                value_278 = len(value_273.cells)
                                value_273.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                                if value_273.capacity != value_277:
                                    value_273.owner = object()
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
                            value_279 = local_t2p_l14145_efbe487847_191
                            if value_279 is None:
                                raise PortableFault(1, None)
                            value_280 = value_279.get()
                            _stmt_stack[-1].append(value_280)
                            value_281 = local_t2p_l14141_23cea77dfb_118
                            if value_281:
                                value_283 = local_t2p_l14150_3a20eec245_266
                                value_282 = value_283
                            else:
                                value_282 = 3.0
                            value_284 = value_280.capacity
                            try:
                                value_280.cells.append(_Cell(value_282))
                                value_285 = len(value_280.cells)
                                value_280.capacity = value_284 if value_285 <= value_284 else max(value_285, max(1, value_284 * 2))
                                if value_280.capacity != value_284:
                                    value_280.owner = object()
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
                            value_286 = local_t2p_l14145_efbe487847_191
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = local_t2p_l14149_3eb706fcc4_239
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_287, value_289)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_291 = local_t2p_l14145_efbe487847_191
                            if value_291 is None:
                                raise PortableFault(1, None)
                            value_292 = value_291.get()
                            _stmt_stack[-1].append(value_292)
                            value_293 = value_292.capacity
                            try:
                                value_292.cells.append(_Cell(5.0))
                                value_294 = len(value_292.cells)
                                value_292.capacity = value_293 if value_294 <= value_293 else max(value_294, max(1, value_293 * 2))
                                if value_292.capacity != value_293:
                                    value_292.owner = object()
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
                            value_295 = local_t2p_l14145_efbe487847_191
                            if value_295 is None:
                                raise PortableFault(1, None)
                            value_296 = value_295.get()
                            _stmt_stack[-1].append(value_296)
                            value_297 = local_t2p_l14149_3eb706fcc4_239
                            if value_297 is None:
                                raise PortableFault(1, None)
                            value_298 = value_297.get()
                            _stmt_stack[-1].append(value_298)
                            value_299 = len(value_298.cells)
                            value_300 = int(value_299) & ((1 << 64) - 1)
                            value_301 = float(value_300)
                            value_302 = 3.0 + value_301
                            value_303 = -(value_302)
                            value_304 = value_296.capacity
                            try:
                                value_296.cells.append(_Cell(value_303))
                                value_305 = len(value_296.cells)
                                value_296.capacity = value_304 if value_305 <= value_304 else max(value_305, max(1, value_304 * 2))
                                if value_296.capacity != value_304:
                                    value_296.owner = object()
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
                            value_306 = local_t2p_l14134_c48181ca25_0.get()
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = local_t2p_l14145_efbe487847_191
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_307, value_309)
                            _stmt_stack[-1].append(value_310)
                            _roots.operands[0].append(value_310)
                            return value_310
                        except (_Return, _Thrown) as _stmt_error:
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
                value_311 = local_t2p_l14138_4678b12d4c_5
                value_312 = local_t2p_l14137_b49641e1ed_3
                value_313 = value_311 - value_312
                local_t2p_l14151_c4b4ec005b_313 = value_313
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_315 = local_t2p_l14143_203d8c2a10_123
                if value_315 is None:
                    raise PortableFault(1, None)
                value_316 = value_315.get()
                value_317 = len(value_316.cells)
                value_318 = int(value_317) & ((1 << 64) - 1)
                value_319 = float(value_318)
                value_320 = 7.0 + value_319
                value_321 = local_t2p_l14135_33c643f548_1.get()
                if value_321 is None:
                    raise PortableFault(1, None)
                value_322 = value_321.get()
                value_323 = len(value_322.cells)
                value_324 = int(value_323) & ((1 << 64) - 1)
                value_325 = float(value_324)
                value_326 = value_320 + value_325
                local_t2p_l14152_99f3783729_326 = value_326
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_328 = local_t2p_l14145_efbe487847_191
                if value_328 is None:
                    raise PortableFault(1, None)
                value_329 = value_328.get()
                _stmt_stack[-1].append(value_329)
                value_330 = len(value_329.cells)
                value_331 = int(value_330) & ((1 << 64) - 1)
                value_332 = float(value_331)
                value_333 = local_t2p_l14151_c4b4ec005b_313
                value_334 = local_t2p_l14152_99f3783729_326
                value_335 = value_333 * value_334
                value_336 = value_332 + value_335
                value_337 = value_336 > 1000000.0
                if value_337:
                    _stmt_stack.append([])
                    try:
                        value_338 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_338)
                        _stmt_stack[-1].append(value_339)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_340 = _Vector([], 0)
                                local_t2p_l14153_4d8da36cb7_340 = _roots.bind(_Cell(value_340))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_342 = _roots.keep(local_t2p_l14153_4d8da36cb7_340)
                            value_343 = value_342
                        _roots.operands[0].append(value_343)
                        return value_343
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l14154_dfe6e15202_343 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_345 = local_t2p_l14154_dfe6e15202_343
                            value_346 = local_t2p_l14151_c4b4ec005b_313
                            value_347 = value_345 < value_346
                            value_348 = value_347
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_348:
                            break
                        try:
                            try:
                                value_349 = local_t2p_l14134_c48181ca25_0.get()
                                if value_349 is None:
                                    raise PortableFault(1, None)
                                value_350 = value_349.get()
                                value_351 = (value_350._fields[9].get() if value_350._addressed & (1 << 9) else value_350._fields[9])
                                local_t2p_l14155_1161312b1e_351 = value_351
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_353 = None
                                try:
                                    value_355 = local_t2p_l14134_c48181ca25_0.get()
                                    if value_355 is None:
                                        raise PortableFault(1, None)
                                    value_356 = value_355.get()
                                    value_354 = value_356
                                except PortableFault as value_357:
                                    value_353 = value_357
                                    value_354 = None
                                value_358 = local_t2p_l14134_c48181ca25_0.get()
                                if value_358 is None:
                                    raise PortableFault(1, None)
                                value_359 = value_358.get()
                                value_360 = (value_359._fields[9].get() if value_359._addressed & (1 << 9) else value_359._fields[9])
                                value_361 = value_360 + 1.0
                                if value_353 is not None:
                                    raise value_353
                                value_354._cell(9).value = value_361
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_362 = local_t2p_l14151_c4b4ec005b_313
                                value_363 = local_t2p_l14154_dfe6e15202_343
                                value_364 = value_362 - value_363
                                value_365 = local_t2p_l14152_99f3783729_326
                                value_366 = value_364 * value_365
                                local_t2p_l14156_25eee7d844_366 = value_366
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_368 = local_t2p_l14145_efbe487847_191
                                if value_368 is None:
                                    raise PortableFault(1, None)
                                value_369 = value_368.get()
                                _stmt_stack[-1].append(value_369)
                                value_370 = value_369.capacity
                                try:
                                    value_369.cells.append(_Cell(4.0))
                                    value_371 = len(value_369.cells)
                                    value_369.capacity = value_370 if value_371 <= value_370 else max(value_371, max(1, value_370 * 2))
                                    if value_369.capacity != value_370:
                                        value_369.owner = object()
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
                                value_372 = local_t2p_l14145_efbe487847_191
                                if value_372 is None:
                                    raise PortableFault(1, None)
                                value_373 = value_372.get()
                                _stmt_stack[-1].append(value_373)
                                value_374 = local_t2p_l14141_23cea77dfb_118
                                if value_374:
                                    value_375 = 3.0
                                else:
                                    value_376 = local_t2p_l14156_25eee7d844_366
                                    value_375 = value_376
                                value_377 = value_373.capacity
                                try:
                                    value_373.cells.append(_Cell(value_375))
                                    value_378 = len(value_373.cells)
                                    value_373.capacity = value_377 if value_378 <= value_377 else max(value_378, max(1, value_377 * 2))
                                    if value_373.capacity != value_377:
                                        value_373.owner = object()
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
                                value_379 = local_t2p_l14145_efbe487847_191
                                if value_379 is None:
                                    raise PortableFault(1, None)
                                value_380 = value_379.get()
                                _stmt_stack[-1].append(value_380)
                                value_381 = local_t2p_l14141_23cea77dfb_118
                                if value_381:
                                    value_383 = local_t2p_l14156_25eee7d844_366
                                    value_382 = value_383
                                else:
                                    value_382 = 3.0
                                value_384 = value_380.capacity
                                try:
                                    value_380.cells.append(_Cell(value_382))
                                    value_385 = len(value_380.cells)
                                    value_380.capacity = value_384 if value_385 <= value_384 else max(value_385, max(1, value_384 * 2))
                                    if value_380.capacity != value_384:
                                        value_380.owner = object()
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
                                value_386 = local_t2p_l14145_efbe487847_191
                                if value_386 is None:
                                    raise PortableFault(1, None)
                                value_387 = value_386.get()
                                _stmt_stack[-1].append(value_387)
                                value_388 = value_387.capacity
                                try:
                                    value_387.cells.append(_Cell(13.0))
                                    value_389 = len(value_387.cells)
                                    value_387.capacity = value_388 if value_389 <= value_388 else max(value_389, max(1, value_388 * 2))
                                    if value_387.capacity != value_388:
                                        value_387.owner = object()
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
                                value_390 = local_t2p_l14145_efbe487847_191
                                if value_390 is None:
                                    raise PortableFault(1, None)
                                value_391 = value_390.get()
                                _stmt_stack[-1].append(value_391)
                                value_392 = local_t2p_l14155_1161312b1e_351
                                value_393 = value_391.capacity
                                try:
                                    value_391.cells.append(_Cell(value_392))
                                    value_394 = len(value_391.cells)
                                    value_391.capacity = value_393 if value_394 <= value_393 else max(value_394, max(1, value_393 * 2))
                                    if value_391.capacity != value_393:
                                        value_391.owner = object()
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
                                value_395 = local_t2p_l14145_efbe487847_191
                                value_396 = _Cell(value_395)
                                _stmt_stack[-1].append(value_396)
                                value_397 = local_t2p_l14143_203d8c2a10_123
                                value_398 = _Cell(value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_396, value_398)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_400 = local_t2p_l14145_efbe487847_191
                                value_401 = _Cell(value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = local_t2p_l14135_33c643f548_1.get()
                                _stmt_stack[-1].append(value_402)
                                value_403 = _Cell(value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_401, value_403)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_405 = local_t2p_l14145_efbe487847_191
                                if value_405 is None:
                                    raise PortableFault(1, None)
                                value_406 = value_405.get()
                                _stmt_stack[-1].append(value_406)
                                value_407 = value_406.capacity
                                try:
                                    value_406.cells.append(_Cell(14.0))
                                    value_408 = len(value_406.cells)
                                    value_406.capacity = value_407 if value_408 <= value_407 else max(value_408, max(1, value_407 * 2))
                                    if value_406.capacity != value_407:
                                        value_406.owner = object()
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
                                value_409 = local_t2p_l14145_efbe487847_191
                                if value_409 is None:
                                    raise PortableFault(1, None)
                                value_410 = value_409.get()
                                _stmt_stack[-1].append(value_410)
                                value_411 = local_t2p_l14155_1161312b1e_351
                                value_412 = value_410.capacity
                                try:
                                    value_410.cells.append(_Cell(value_411))
                                    value_413 = len(value_410.cells)
                                    value_410.capacity = value_412 if value_413 <= value_412 else max(value_413, max(1, value_412 * 2))
                                    if value_410.capacity != value_412:
                                        value_410.owner = object()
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
                                value_414 = local_t2p_l14154_dfe6e15202_343
                                value_415 = value_414 + 1.0
                                local_t2p_l14154_dfe6e15202_343 = value_415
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
                value_416 = local_t2p_l14134_c48181ca25_0.get()
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = local_t2p_l14145_efbe487847_191
                value_419 = _Cell(value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_417, value_419)
                _stmt_stack[-1].append(value_420)
                _roots.operands[0].append(value_420)
                return value_420
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410(state, local_t2p_l14362_a389b01627_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14362_a389b01627_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l14362_a389b01627_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14362_a389b01627_0.get()
                value_9 = value_8 >= 65.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l14362_a389b01627_0.get()
                    value_12 = value_11 <= 90.0
                    value_10 = value_12
                value_7 = value_10
            value_13 = value_7
            if not value_7:
                value_14 = local_t2p_l14362_a389b01627_0.get()
                value_15 = value_14 == 95.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l14362_a389b01627_0.get()
                value_18 = value_17 >= 97.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l14362_a389b01627_0.get()
                    value_21 = value_20 <= 122.0
                    value_19 = value_21
                value_16 = value_19
            _leaf_result = value_16
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14362_a389b01627_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6 = False
def fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6, unit_232313f05355, unit_4fb770ef35bb, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("exec")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(1.0)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke(argument0, argument1):
                        return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_3()
                    return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718.value = _storage._store_722c8d56560652(state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718.value, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410 = False
def fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410 = True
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
                value_3 = _Cell("global")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get global")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("g")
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

_linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c = False
def fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c(state):
    "Generated function: fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c"
    global _linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b = False
def fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2b11491ada = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2b11491ada(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2b11491ada"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2b11491ada, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2b11491ada:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2b11491ada = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_legacyFoldRows_2260___i_ba265547d0(state)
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
