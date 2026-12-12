# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0 = False
def fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0(state, local_t2p_l7348_6759dc18f0_0, local_t2p_l7349_3a7c2b1e07_1, local_t2p_l7350_450cd1398f_2):
    "Generated function: fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0"
    global _linked_fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0, unit_73e301235121, unit_8464c6923070, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_quantified_10339____8a8f1ca2a0 = True
    with state._heap.frame(state, (local_t2p_l7348_6759dc18f0_0, local_t2p_l7349_3a7c2b1e07_1, local_t2p_l7350_450cd1398f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l7351_f1dc5ec59a_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = -(1.0)
                local_t2p_l7352_1ea92d1b6e_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7348_6759dc18f0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_8)
                local_t2p_l7353_28030c9d8f_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l7353_28030c9d8f_9
                value_12 = value_11 == 42.0
                if value_12:
                    try:
                        value_13 = None
                        try:
                            value_15 = local_t2p_l7348_6759dc18f0_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_14 = value_16
                        except PortableFault as value_17:
                            value_13 = value_17
                            value_14 = None
                        value_18 = local_t2p_l7348_6759dc18f0_0.get()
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
                        value_22 = local_t2p_l7353_28030c9d8f_9
                        value_23 = value_22 == 43.0
                        if value_23:
                            try:
                                value_24 = None
                                try:
                                    value_26 = local_t2p_l7348_6759dc18f0_0.get()
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    value_25 = value_27
                                except PortableFault as value_28:
                                    value_24 = value_28
                                    value_25 = None
                                value_29 = local_t2p_l7348_6759dc18f0_0.get()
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
                                local_t2p_l7351_f1dc5ec59a_3 = 1.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l7353_28030c9d8f_9
                                value_34 = value_33 == 63.0
                                if value_34:
                                    try:
                                        value_35 = None
                                        try:
                                            value_37 = local_t2p_l7348_6759dc18f0_0.get()
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            value_36 = value_38
                                        except PortableFault as value_39:
                                            value_35 = value_39
                                            value_36 = None
                                        value_40 = local_t2p_l7348_6759dc18f0_0.get()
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
                                        local_t2p_l7352_1ea92d1b6e_5 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l7353_28030c9d8f_9
                                        value_45 = value_44 == 123.0
                                        value_46 = value_45
                                        if value_45:
                                            value_47 = local_t2p_l7348_6759dc18f0_0.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_quantifierAhead_6927____d6ff097759(state, value_48)
                                            value_46 = value_49
                                        if value_46:
                                            def value_50():
                                                nonlocal local_t2p_l7351_f1dc5ec59a_3, local_t2p_l7352_1ea92d1b6e_5, local_t2p_l7353_28030c9d8f_9
                                                try:
                                                    value_51 = None
                                                    try:
                                                        value_53 = local_t2p_l7348_6759dc18f0_0.get()
                                                        if value_53 is None:
                                                            raise PortableFault(1, None)
                                                        value_54 = value_53.get()
                                                        value_52 = value_54
                                                    except PortableFault as value_55:
                                                        value_51 = value_55
                                                        value_52 = None
                                                    value_56 = local_t2p_l7348_6759dc18f0_0.get()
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
                                                    value_60 = local_t2p_l7348_6759dc18f0_0.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = unit_8464c6923070.fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8(state, value_61)
                                                    local_t2p_l7351_f1dc5ec59a_3 = value_62
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_63 = local_t2p_l7351_f1dc5ec59a_3
                                                    local_t2p_l7352_1ea92d1b6e_5 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l7348_6759dc18f0_0.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _Cell(44.0)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_65, value_66)
                                                    if value_67:
                                                        with _roots.heap.statement_context:
                                                            value_68 = local_t2p_l7348_6759dc18f0_0.get()
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_69)
                                                            value_71 = value_70 == 125.0
                                                            if value_71:
                                                                value_73 = -(1.0)
                                                                value_72 = value_73
                                                            else:
                                                                value_74 = local_t2p_l7348_6759dc18f0_0.get()
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = unit_8464c6923070.fn_t2p_rt_regexp_ts_number_7254____1ff0b7e3f8(state, value_75)
                                                                value_72 = value_76
                                                            local_t2p_l7352_1ea92d1b6e_5 = value_72
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l7348_6759dc18f0_0.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(125.0)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_78, value_79)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_81 = local_t2p_l7352_1ea92d1b6e_5
                                                    value_82 = value_81 >= 0.0
                                                    value_83 = value_82
                                                    if value_82:
                                                        value_84 = local_t2p_l7352_1ea92d1b6e_5
                                                        value_85 = local_t2p_l7351_f1dc5ec59a_3
                                                        value_86 = value_84 < value_85
                                                        value_83 = value_86
                                                    if value_83:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l7348_6759dc18f0_0.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = _Cell("numbers out of order in {} quantifier")
                                                            _stmt_stack[-1].append(value_89)
                                                            value_90 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_88, value_89)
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
                                                nonlocal local_t2p_l7351_f1dc5ec59a_3, local_t2p_l7352_1ea92d1b6e_5, local_t2p_l7353_28030c9d8f_9
                                                _stmt_stack.append([])
                                                try:
                                                    value_92 = local_t2p_l7349_3a7c2b1e07_1.get()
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
                value_93 = local_t2p_l7351_f1dc5ec59a_3
                value_94 = value_93 > 1000000.0
                value_95 = value_94
                if not value_94:
                    value_96 = local_t2p_l7352_1ea92d1b6e_5
                    value_97 = value_96 > 1000000.0
                    value_95 = value_97
                value_98 = value_95
                if not value_95:
                    value_99 = local_t2p_l7351_f1dc5ec59a_3
                    value_100 = local_t2p_l7349_3a7c2b1e07_1.get()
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
                        value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_108)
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
                                local_t2p_l7354_78ef34dc36_110 = _roots.bind(_Cell(value_110))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = _roots.keep(local_t2p_l7354_78ef34dc36_110)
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
                value_114 = local_t2p_l7348_6759dc18f0_0.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(63.0)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_eat_3209____e88a3bc7e6(state, value_115, value_116)
                value_118 = not (value_117)
                local_t2p_l7355_89a8c4a175_118 = value_118
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l7356_ed98d36cca_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l7356_ed98d36cca_120)
                    value_123 = value_122
                local_t2p_l7357_7b1d235be0_123 = value_123
                _roots.scopes[-1].append(local_t2p_l7357_7b1d235be0_123)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_125 = local_t2p_l7348_6759dc18f0_0.get()
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = (value_126._fields[6].get() if value_126._addressed & (1 << 6) else value_126._fields[6])
                value_128 = local_t2p_l7350_450cd1398f_2.get()
                value_129 = value_127 >= value_128
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l7357_7b1d235be0_123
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
                        value_134 = local_t2p_l7357_7b1d235be0_123
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l7350_450cd1398f_2.get()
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
                        value_140 = local_t2p_l7357_7b1d235be0_123
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l7348_6759dc18f0_0.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[6].get() if value_143._addressed & (1 << 6) else value_143._fields[6])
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
                with _roots.heap.scope_context:
                    try:
                        value_149 = _Vector([], 0)
                        local_t2p_l7358_8c89f5b4ba_149 = _roots.bind(_Cell(value_149))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = _roots.keep(local_t2p_l7358_8c89f5b4ba_149)
                    value_152 = value_151
                local_t2p_l7359_019423e2f7_152 = value_152
                _roots.scopes[-1].append(local_t2p_l7359_019423e2f7_152)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7360_09eece0748_153 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_155 = local_t2p_l7360_09eece0748_153
                            value_156 = local_t2p_l7351_f1dc5ec59a_3
                            value_157 = value_155 < value_156
                            value_158 = value_157
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_158:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l7359_019423e2f7_152
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = local_t2p_l7357_7b1d235be0_123
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_160, value_162)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l7359_019423e2f7_152
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l7349_3a7c2b1e07_1.get()
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_165, value_167)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_169 = local_t2p_l7360_09eece0748_153
                                value_170 = value_169 + 1.0
                                local_t2p_l7360_09eece0748_153 = value_170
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
                value_171 = local_t2p_l7352_1ea92d1b6e_5
                value_172 = local_t2p_l7351_f1dc5ec59a_3
                value_173 = value_171 == value_172
                if value_173:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l7348_6759dc18f0_0.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = local_t2p_l7359_019423e2f7_152
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_8464c6923070.fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2(state, value_175, value_177)
                        _stmt_stack[-1].append(value_178)
                        _roots.operands[0].append(value_178)
                        return value_178
                    except (_Return, _Thrown) as _stmt_error:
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
                value_179 = local_t2p_l7352_1ea92d1b6e_5
                value_180 = value_179 < 0.0
                if value_180:
                    with _roots.heap.scope_context:
                        try:
                            value_181 = local_t2p_l7348_6759dc18f0_0.get()
                            if value_181 is None:
                                raise PortableFault(1, None)
                            value_182 = value_181.get()
                            value_183 = (value_182._fields[8].get() if value_182._addressed & (1 << 8) else value_182._fields[8])
                            local_t2p_l7361_4333dc095d_183 = value_183
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_185 = None
                            try:
                                value_187 = local_t2p_l7348_6759dc18f0_0.get()
                                if value_187 is None:
                                    raise PortableFault(1, None)
                                value_188 = value_187.get()
                                value_186 = value_188
                            except PortableFault as value_189:
                                value_185 = value_189
                                value_186 = None
                            value_190 = local_t2p_l7348_6759dc18f0_0.get()
                            if value_190 is None:
                                raise PortableFault(1, None)
                            value_191 = value_190.get()
                            value_192 = (value_191._fields[8].get() if value_191._addressed & (1 << 8) else value_191._fields[8])
                            value_193 = value_192 + 1.0
                            if value_185 is not None:
                                raise value_185
                            value_186._cell(8).value = value_193
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_194 = _Cell(13.0)
                                    value_195 = local_t2p_l7361_4333dc095d_183
                                    value_196 = _Cell(value_195)
                                    value_197 = _Vector([value_194, value_196], 2)
                                    local_t2p_l7362_8c78583f23_197 = _roots.bind(_Cell(value_197))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_199 = _roots.keep(local_t2p_l7362_8c78583f23_197)
                                value_200 = value_199
                            local_t2p_l7363_df0aff3299_200 = value_200
                            _roots.scopes[-1].append(local_t2p_l7363_df0aff3299_200)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_202 = local_t2p_l7363_df0aff3299_200
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = local_t2p_l7357_7b1d235be0_123
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_203, value_205)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_207 = local_t2p_l7363_df0aff3299_200
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = local_t2p_l7349_3a7c2b1e07_1.get()
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(value_209)
                            _stmt_stack[-1].append(value_210)
                            value_211 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_208, value_210)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_212 = local_t2p_l7363_df0aff3299_200
                            if value_212 is None:
                                raise PortableFault(1, None)
                            value_213 = value_212.get()
                            _stmt_stack[-1].append(value_213)
                            value_214 = value_213.capacity
                            try:
                                value_213.cells.append(_Cell(14.0))
                                value_215 = len(value_213.cells)
                                value_213.capacity = value_214 if value_215 <= value_214 else max(value_215, max(1, value_214 * 2))
                                if value_213.capacity != value_214:
                                    value_213.owner = object()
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
                            value_216 = local_t2p_l7363_df0aff3299_200
                            if value_216 is None:
                                raise PortableFault(1, None)
                            value_217 = value_216.get()
                            _stmt_stack[-1].append(value_217)
                            value_218 = local_t2p_l7361_4333dc095d_183
                            value_219 = value_217.capacity
                            try:
                                value_217.cells.append(_Cell(value_218))
                                value_220 = len(value_217.cells)
                                value_217.capacity = value_219 if value_220 <= value_219 else max(value_220, max(1, value_219 * 2))
                                if value_217.capacity != value_219:
                                    value_217.owner = object()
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
                            value_221 = local_t2p_l7363_df0aff3299_200
                            if value_221 is None:
                                raise PortableFault(1, None)
                            value_222 = value_221.get()
                            value_223 = len(value_222.cells)
                            value_224 = int(value_223) & ((1 << 64) - 1)
                            value_225 = float(value_224)
                            value_226 = 3.0 + value_225
                            value_227 = value_226 + 2.0
                            local_t2p_l7364_933992775a_227 = value_227
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_229 = local_t2p_l7359_019423e2f7_152
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229.get()
                            _stmt_stack[-1].append(value_230)
                            value_231 = value_230.capacity
                            try:
                                value_230.cells.append(_Cell(4.0))
                                value_232 = len(value_230.cells)
                                value_230.capacity = value_231 if value_232 <= value_231 else max(value_232, max(1, value_231 * 2))
                                if value_230.capacity != value_231:
                                    value_230.owner = object()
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
                            value_233 = local_t2p_l7359_019423e2f7_152
                            if value_233 is None:
                                raise PortableFault(1, None)
                            value_234 = value_233.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l7355_89a8c4a175_118
                            if value_235:
                                value_236 = 3.0
                            else:
                                value_237 = local_t2p_l7364_933992775a_227
                                value_236 = value_237
                            value_238 = value_234.capacity
                            try:
                                value_234.cells.append(_Cell(value_236))
                                value_239 = len(value_234.cells)
                                value_234.capacity = value_238 if value_239 <= value_238 else max(value_239, max(1, value_238 * 2))
                                if value_234.capacity != value_238:
                                    value_234.owner = object()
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
                            value_240 = local_t2p_l7359_019423e2f7_152
                            if value_240 is None:
                                raise PortableFault(1, None)
                            value_241 = value_240.get()
                            _stmt_stack[-1].append(value_241)
                            value_242 = local_t2p_l7355_89a8c4a175_118
                            if value_242:
                                value_244 = local_t2p_l7364_933992775a_227
                                value_243 = value_244
                            else:
                                value_243 = 3.0
                            value_245 = value_241.capacity
                            try:
                                value_241.cells.append(_Cell(value_243))
                                value_246 = len(value_241.cells)
                                value_241.capacity = value_245 if value_246 <= value_245 else max(value_246, max(1, value_245 * 2))
                                if value_241.capacity != value_245:
                                    value_241.owner = object()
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
                            value_247 = local_t2p_l7359_019423e2f7_152
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = local_t2p_l7363_df0aff3299_200
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_248, value_250)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_252 = local_t2p_l7359_019423e2f7_152
                            if value_252 is None:
                                raise PortableFault(1, None)
                            value_253 = value_252.get()
                            _stmt_stack[-1].append(value_253)
                            value_254 = value_253.capacity
                            try:
                                value_253.cells.append(_Cell(5.0))
                                value_255 = len(value_253.cells)
                                value_253.capacity = value_254 if value_255 <= value_254 else max(value_255, max(1, value_254 * 2))
                                if value_253.capacity != value_254:
                                    value_253.owner = object()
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
                            value_256 = local_t2p_l7359_019423e2f7_152
                            if value_256 is None:
                                raise PortableFault(1, None)
                            value_257 = value_256.get()
                            _stmt_stack[-1].append(value_257)
                            value_258 = local_t2p_l7363_df0aff3299_200
                            if value_258 is None:
                                raise PortableFault(1, None)
                            value_259 = value_258.get()
                            _stmt_stack[-1].append(value_259)
                            value_260 = len(value_259.cells)
                            value_261 = int(value_260) & ((1 << 64) - 1)
                            value_262 = float(value_261)
                            value_263 = 3.0 + value_262
                            value_264 = -(value_263)
                            value_265 = value_257.capacity
                            try:
                                value_257.cells.append(_Cell(value_264))
                                value_266 = len(value_257.cells)
                                value_257.capacity = value_265 if value_266 <= value_265 else max(value_266, max(1, value_265 * 2))
                                if value_257.capacity != value_265:
                                    value_257.owner = object()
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
                            value_267 = local_t2p_l7348_6759dc18f0_0.get()
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell(value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = local_t2p_l7359_019423e2f7_152
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = unit_8464c6923070.fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2(state, value_268, value_270)
                            _stmt_stack[-1].append(value_271)
                            _roots.operands[0].append(value_271)
                            return value_271
                        except (_Return, _Thrown) as _stmt_error:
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
                value_272 = local_t2p_l7352_1ea92d1b6e_5
                value_273 = local_t2p_l7351_f1dc5ec59a_3
                value_274 = value_272 - value_273
                local_t2p_l7365_8b8febf27c_274 = value_274
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_276 = local_t2p_l7357_7b1d235be0_123
                if value_276 is None:
                    raise PortableFault(1, None)
                value_277 = value_276.get()
                value_278 = len(value_277.cells)
                value_279 = int(value_278) & ((1 << 64) - 1)
                value_280 = float(value_279)
                value_281 = 7.0 + value_280
                value_282 = local_t2p_l7349_3a7c2b1e07_1.get()
                if value_282 is None:
                    raise PortableFault(1, None)
                value_283 = value_282.get()
                value_284 = len(value_283.cells)
                value_285 = int(value_284) & ((1 << 64) - 1)
                value_286 = float(value_285)
                value_287 = value_281 + value_286
                local_t2p_l7366_c45425e2f0_287 = value_287
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_289 = local_t2p_l7359_019423e2f7_152
                if value_289 is None:
                    raise PortableFault(1, None)
                value_290 = value_289.get()
                _stmt_stack[-1].append(value_290)
                value_291 = len(value_290.cells)
                value_292 = int(value_291) & ((1 << 64) - 1)
                value_293 = float(value_292)
                value_294 = local_t2p_l7365_8b8febf27c_274
                value_295 = local_t2p_l7366_c45425e2f0_287
                value_296 = value_294 * value_295
                value_297 = value_293 + value_296
                value_298 = value_297 > 1000000.0
                if value_298:
                    _stmt_stack.append([])
                    try:
                        value_299 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_299)
                        _stmt_stack[-1].append(value_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_301 = _Vector([], 0)
                                local_t2p_l7367_8b2b17f090_301 = _roots.bind(_Cell(value_301))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_303 = _roots.keep(local_t2p_l7367_8b2b17f090_301)
                            value_304 = value_303
                        _roots.operands[0].append(value_304)
                        return value_304
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7368_07746fe56f_304 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_306 = local_t2p_l7368_07746fe56f_304
                            value_307 = local_t2p_l7365_8b8febf27c_274
                            value_308 = value_306 < value_307
                            value_309 = value_308
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_309:
                            break
                        try:
                            try:
                                value_310 = local_t2p_l7348_6759dc18f0_0.get()
                                if value_310 is None:
                                    raise PortableFault(1, None)
                                value_311 = value_310.get()
                                value_312 = (value_311._fields[8].get() if value_311._addressed & (1 << 8) else value_311._fields[8])
                                local_t2p_l7369_2dae9a01b8_312 = value_312
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_314 = None
                                try:
                                    value_316 = local_t2p_l7348_6759dc18f0_0.get()
                                    if value_316 is None:
                                        raise PortableFault(1, None)
                                    value_317 = value_316.get()
                                    value_315 = value_317
                                except PortableFault as value_318:
                                    value_314 = value_318
                                    value_315 = None
                                value_319 = local_t2p_l7348_6759dc18f0_0.get()
                                if value_319 is None:
                                    raise PortableFault(1, None)
                                value_320 = value_319.get()
                                value_321 = (value_320._fields[8].get() if value_320._addressed & (1 << 8) else value_320._fields[8])
                                value_322 = value_321 + 1.0
                                if value_314 is not None:
                                    raise value_314
                                value_315._cell(8).value = value_322
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_323 = local_t2p_l7365_8b8febf27c_274
                                value_324 = local_t2p_l7368_07746fe56f_304
                                value_325 = value_323 - value_324
                                value_326 = local_t2p_l7366_c45425e2f0_287
                                value_327 = value_325 * value_326
                                local_t2p_l7370_193fc2074d_327 = value_327
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_329 = local_t2p_l7359_019423e2f7_152
                                if value_329 is None:
                                    raise PortableFault(1, None)
                                value_330 = value_329.get()
                                _stmt_stack[-1].append(value_330)
                                value_331 = value_330.capacity
                                try:
                                    value_330.cells.append(_Cell(4.0))
                                    value_332 = len(value_330.cells)
                                    value_330.capacity = value_331 if value_332 <= value_331 else max(value_332, max(1, value_331 * 2))
                                    if value_330.capacity != value_331:
                                        value_330.owner = object()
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
                                value_333 = local_t2p_l7359_019423e2f7_152
                                if value_333 is None:
                                    raise PortableFault(1, None)
                                value_334 = value_333.get()
                                _stmt_stack[-1].append(value_334)
                                value_335 = local_t2p_l7355_89a8c4a175_118
                                if value_335:
                                    value_336 = 3.0
                                else:
                                    value_337 = local_t2p_l7370_193fc2074d_327
                                    value_336 = value_337
                                value_338 = value_334.capacity
                                try:
                                    value_334.cells.append(_Cell(value_336))
                                    value_339 = len(value_334.cells)
                                    value_334.capacity = value_338 if value_339 <= value_338 else max(value_339, max(1, value_338 * 2))
                                    if value_334.capacity != value_338:
                                        value_334.owner = object()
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
                                value_340 = local_t2p_l7359_019423e2f7_152
                                if value_340 is None:
                                    raise PortableFault(1, None)
                                value_341 = value_340.get()
                                _stmt_stack[-1].append(value_341)
                                value_342 = local_t2p_l7355_89a8c4a175_118
                                if value_342:
                                    value_344 = local_t2p_l7370_193fc2074d_327
                                    value_343 = value_344
                                else:
                                    value_343 = 3.0
                                value_345 = value_341.capacity
                                try:
                                    value_341.cells.append(_Cell(value_343))
                                    value_346 = len(value_341.cells)
                                    value_341.capacity = value_345 if value_346 <= value_345 else max(value_346, max(1, value_345 * 2))
                                    if value_341.capacity != value_345:
                                        value_341.owner = object()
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
                                value_347 = local_t2p_l7359_019423e2f7_152
                                if value_347 is None:
                                    raise PortableFault(1, None)
                                value_348 = value_347.get()
                                _stmt_stack[-1].append(value_348)
                                value_349 = value_348.capacity
                                try:
                                    value_348.cells.append(_Cell(13.0))
                                    value_350 = len(value_348.cells)
                                    value_348.capacity = value_349 if value_350 <= value_349 else max(value_350, max(1, value_349 * 2))
                                    if value_348.capacity != value_349:
                                        value_348.owner = object()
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
                                value_351 = local_t2p_l7359_019423e2f7_152
                                if value_351 is None:
                                    raise PortableFault(1, None)
                                value_352 = value_351.get()
                                _stmt_stack[-1].append(value_352)
                                value_353 = local_t2p_l7369_2dae9a01b8_312
                                value_354 = value_352.capacity
                                try:
                                    value_352.cells.append(_Cell(value_353))
                                    value_355 = len(value_352.cells)
                                    value_352.capacity = value_354 if value_355 <= value_354 else max(value_355, max(1, value_354 * 2))
                                    if value_352.capacity != value_354:
                                        value_352.owner = object()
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
                                value_356 = local_t2p_l7359_019423e2f7_152
                                value_357 = _Cell(value_356)
                                _stmt_stack[-1].append(value_357)
                                value_358 = local_t2p_l7357_7b1d235be0_123
                                value_359 = _Cell(value_358)
                                _stmt_stack[-1].append(value_359)
                                value_360 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_357, value_359)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_361 = local_t2p_l7359_019423e2f7_152
                                value_362 = _Cell(value_361)
                                _stmt_stack[-1].append(value_362)
                                value_363 = local_t2p_l7349_3a7c2b1e07_1.get()
                                _stmt_stack[-1].append(value_363)
                                value_364 = _Cell(value_363)
                                _stmt_stack[-1].append(value_364)
                                value_365 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_362, value_364)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_366 = local_t2p_l7359_019423e2f7_152
                                if value_366 is None:
                                    raise PortableFault(1, None)
                                value_367 = value_366.get()
                                _stmt_stack[-1].append(value_367)
                                value_368 = value_367.capacity
                                try:
                                    value_367.cells.append(_Cell(14.0))
                                    value_369 = len(value_367.cells)
                                    value_367.capacity = value_368 if value_369 <= value_368 else max(value_369, max(1, value_368 * 2))
                                    if value_367.capacity != value_368:
                                        value_367.owner = object()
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
                                value_370 = local_t2p_l7359_019423e2f7_152
                                if value_370 is None:
                                    raise PortableFault(1, None)
                                value_371 = value_370.get()
                                _stmt_stack[-1].append(value_371)
                                value_372 = local_t2p_l7369_2dae9a01b8_312
                                value_373 = value_371.capacity
                                try:
                                    value_371.cells.append(_Cell(value_372))
                                    value_374 = len(value_371.cells)
                                    value_371.capacity = value_373 if value_374 <= value_373 else max(value_374, max(1, value_373 * 2))
                                    if value_371.capacity != value_373:
                                        value_371.owner = object()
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
                                value_375 = local_t2p_l7368_07746fe56f_304
                                value_376 = value_375 + 1.0
                                local_t2p_l7368_07746fe56f_304 = value_376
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
                value_377 = local_t2p_l7348_6759dc18f0_0.get()
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = local_t2p_l7359_019423e2f7_152
                value_380 = _Cell(value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = unit_8464c6923070.fn_t2p_rt_regexp_ts_checkSize_12371____c4e3a367c2(state, value_378, value_380)
                _stmt_stack[-1].append(value_381)
                _roots.operands[0].append(value_381)
                return value_381
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f = False
def fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f(state, local_t2p_l7392_6e7fc515c2_0, local_t2p_l7393_555b81b06b_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f"
    global _linked_fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f, unit_5229676a188f, unit_73e301235121, unit_8464c6923070, unit_9770eb13ba5c, unit_e6652cdee45c, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_characterEscape_15160___57684a942f = True
    with state._heap.frame(state, (local_t2p_l7392_6e7fc515c2_0, local_t2p_l7393_555b81b06b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7392_6e7fc515c2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_4)
                local_t2p_l7394_cdda8a92a5_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7394_cdda8a92a5_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("\\ at end of pattern")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l7394_cdda8a92a5_5
                value_14 = value_13 == 116.0
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        value_20 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                        value_23 = value_22 + 1.0
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(1).value = value_23
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 9.0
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
                value_24 = local_t2p_l7394_cdda8a92a5_5
                value_25 = value_24 == 110.0
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_27 = value_29
                        except PortableFault as value_30:
                            value_26 = value_30
                            value_27 = None
                        value_31 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                        value_34 = value_33 + 1.0
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(1).value = value_34
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 10.0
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
                value_35 = local_t2p_l7394_cdda8a92a5_5
                value_36 = value_35 == 118.0
                if value_36:
                    try:
                        value_37 = None
                        try:
                            value_39 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_38 = value_40
                        except PortableFault as value_41:
                            value_37 = value_41
                            value_38 = None
                        value_42 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                        value_45 = value_44 + 1.0
                        if value_37 is not None:
                            raise value_37
                        value_38._cell(1).value = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 11.0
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
                value_46 = local_t2p_l7394_cdda8a92a5_5
                value_47 = value_46 == 102.0
                if value_47:
                    try:
                        value_48 = None
                        try:
                            value_50 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_49 = value_51
                        except PortableFault as value_52:
                            value_48 = value_52
                            value_49 = None
                        value_53 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                        value_56 = value_55 + 1.0
                        if value_48 is not None:
                            raise value_48
                        value_49._cell(1).value = value_56
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 12.0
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
                value_57 = local_t2p_l7394_cdda8a92a5_5
                value_58 = value_57 == 114.0
                if value_58:
                    try:
                        value_59 = None
                        try:
                            value_61 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_60 = value_62
                        except PortableFault as value_63:
                            value_59 = value_63
                            value_60 = None
                        value_64 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                        value_67 = value_66 + 1.0
                        if value_59 is not None:
                            raise value_59
                        value_60._cell(1).value = value_67
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 13.0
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
                value_68 = local_t2p_l7394_cdda8a92a5_5
                value_69 = value_68 == 98.0
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l7393_555b81b06b_1.get()
                    value_70 = value_71
                if value_70:
                    try:
                        value_72 = None
                        try:
                            value_74 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_73 = value_75
                        except PortableFault as value_76:
                            value_72 = value_76
                            value_73 = None
                        value_77 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                        value_80 = value_79 + 1.0
                        if value_72 is not None:
                            raise value_72
                        value_73._cell(1).value = value_80
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 8.0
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
                value_81 = local_t2p_l7394_cdda8a92a5_5
                value_82 = value_81 == 48.0
                value_83 = value_82
                if value_82:
                    value_84 = local_t2p_l7392_6e7fc515c2_0.get()
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(1.0)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_85, value_86)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_88)
                    value_90 = not (value_89)
                    value_83 = value_90
                if value_83:
                    try:
                        value_91 = None
                        try:
                            value_93 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            value_92 = value_94
                        except PortableFault as value_95:
                            value_91 = value_95
                            value_92 = None
                        value_96 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                        value_99 = value_98 + 1.0
                        if value_91 is not None:
                            raise value_91
                        value_92._cell(1).value = value_99
                    finally:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = local_t2p_l7394_cdda8a92a5_5
                value_101 = value_100 == 99.0
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(1.0)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_103, value_104)
                        local_t2p_l7395_7d4d3f795b_105 = value_105
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l7395_7d4d3f795b_105
                        value_108 = value_107 >= 65.0
                        value_109 = value_108
                        if value_108:
                            value_110 = local_t2p_l7395_7d4d3f795b_105
                            value_111 = value_110 <= 90.0
                            value_109 = value_111
                        value_112 = value_109
                        if not value_109:
                            value_113 = local_t2p_l7395_7d4d3f795b_105
                            value_114 = value_113 >= 97.0
                            value_115 = value_114
                            if value_114:
                                value_116 = local_t2p_l7395_7d4d3f795b_105
                                value_117 = value_116 <= 122.0
                                value_115 = value_117
                            value_112 = value_115
                        value_118 = value_112
                        if not value_112:
                            value_119 = local_t2p_l7392_6e7fc515c2_0.get()
                            _stmt_stack[-1].append(value_119)
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = (value_120._fields[2].get() if value_120._addressed & (1 << 2) else value_120._fields[2])
                            value_122 = not (value_121)
                            value_123 = value_122
                            if value_122:
                                value_124 = local_t2p_l7393_555b81b06b_1.get()
                                value_123 = value_124
                            value_125 = value_123
                            if value_123:
                                value_126 = local_t2p_l7395_7d4d3f795b_105
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_127)
                                value_129 = value_128
                                if not value_128:
                                    value_130 = local_t2p_l7395_7d4d3f795b_105
                                    value_131 = value_130 == 95.0
                                    value_129 = value_131
                                value_125 = value_129
                            value_118 = value_125
                        if value_118:
                            try:
                                value_132 = None
                                try:
                                    value_134 = local_t2p_l7392_6e7fc515c2_0.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_133 = value_135
                                except PortableFault as value_136:
                                    value_132 = value_136
                                    value_133 = None
                                value_137 = local_t2p_l7392_6e7fc515c2_0.get()
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                value_139 = (value_138._fields[1].get() if value_138._addressed & (1 << 1) else value_138._fields[1])
                                value_140 = value_139 + 2.0
                                if value_132 is not None:
                                    raise value_132
                                value_133._cell(1).value = value_140
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_141 = local_t2p_l7395_7d4d3f795b_105
                                if 32.0 == 0.0:
                                    value_142 = float('nan')
                                else:
                                    try:
                                        value_142 = math.fmod(value_141, 32.0)
                                    except ValueError:
                                        value_142 = float('nan')
                                return value_142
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
                        value_143 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_143)
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = (value_144._fields[2].get() if value_144._addressed & (1 << 2) else value_144._fields[2])
                        if value_145:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l7392_6e7fc515c2_0.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("Invalid unicode escape")
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_147, value_148)
                                _stmt_stack[-1].append(value_149)
                            except (_Return, _Thrown) as _stmt_error:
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                        return 92.0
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
                value_150 = local_t2p_l7394_cdda8a92a5_5
                value_151 = value_150 == 120.0
                if value_151:
                    try:
                        value_152 = None
                        try:
                            value_154 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_154 is None:
                                raise PortableFault(1, None)
                            value_155 = value_154.get()
                            value_153 = value_155
                        except PortableFault as value_156:
                            value_152 = value_156
                            value_153 = None
                        value_157 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
                        value_160 = value_159 + 1.0
                        if value_152 is not None:
                            raise value_152
                        value_153._cell(1).value = value_160
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_162)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_164)
                        value_166 = value_165
                        if value_165:
                            value_167 = local_t2p_l7392_6e7fc515c2_0.get()
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(1.0)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_168, value_169)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_isHex_3406____5c564a73d5(state, value_171)
                            value_166 = value_172
                        if value_166:
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l7392_6e7fc515c2_0.get()
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_174)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_176)
                                value_178 = value_177 * 16.0
                                value_179 = local_t2p_l7392_6e7fc515c2_0.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(1.0)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, value_180, value_181)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hexOf_3522____30f46d904e(state, value_183)
                                value_185 = value_178 + value_184
                                local_t2p_l7396_ed91c41278_185 = value_185
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_187 = None
                                try:
                                    value_189 = local_t2p_l7392_6e7fc515c2_0.get()
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    value_188 = value_190
                                except PortableFault as value_191:
                                    value_187 = value_191
                                    value_188 = None
                                value_192 = local_t2p_l7392_6e7fc515c2_0.get()
                                if value_192 is None:
                                    raise PortableFault(1, None)
                                value_193 = value_192.get()
                                value_194 = (value_193._fields[1].get() if value_193._addressed & (1 << 1) else value_193._fields[1])
                                value_195 = value_194 + 2.0
                                if value_187 is not None:
                                    raise value_187
                                value_188._cell(1).value = value_195
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_196 = local_t2p_l7396_ed91c41278_185
                                return value_196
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
                        value_197 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_197)
                        if value_197 is None:
                            raise PortableFault(1, None)
                        value_198 = value_197.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                        if value_199:
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l7392_6e7fc515c2_0.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
                            except (_Return, _Thrown) as _stmt_error:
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                        return 120.0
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
                value_204 = local_t2p_l7394_cdda8a92a5_5
                value_205 = value_204 == 117.0
                if value_205:
                    try:
                        value_206 = None
                        try:
                            value_208 = local_t2p_l7392_6e7fc515c2_0.get()
                            if value_208 is None:
                                raise PortableFault(1, None)
                            value_209 = value_208.get()
                            value_207 = value_209
                        except PortableFault as value_210:
                            value_206 = value_210
                            value_207 = None
                        value_211 = local_t2p_l7392_6e7fc515c2_0.get()
                        if value_211 is None:
                            raise PortableFault(1, None)
                        value_212 = value_211.get()
                        value_213 = (value_212._fields[1].get() if value_212._addressed & (1 << 1) else value_212._fields[1])
                        value_214 = value_213 + 1.0
                        if value_206 is not None:
                            raise value_206
                        value_207._cell(1).value = value_214
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_unicodeEscape_13759____d1d7b921e6(state, value_216)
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
                value_218 = local_t2p_l7394_cdda8a92a5_5
                value_219 = value_218 == 100.0
                value_220 = value_219
                if not value_219:
                    value_221 = local_t2p_l7394_cdda8a92a5_5
                    value_222 = value_221 == 68.0
                    value_220 = value_222
                value_223 = value_220
                if not value_220:
                    value_224 = local_t2p_l7394_cdda8a92a5_5
                    value_225 = value_224 == 119.0
                    value_223 = value_225
                value_226 = value_223
                if not value_223:
                    value_227 = local_t2p_l7394_cdda8a92a5_5
                    value_228 = value_227 == 87.0
                    value_226 = value_228
                value_229 = value_226
                if not value_226:
                    value_230 = local_t2p_l7394_cdda8a92a5_5
                    value_231 = value_230 == 115.0
                    value_229 = value_231
                value_232 = value_229
                if not value_229:
                    value_233 = local_t2p_l7394_cdda8a92a5_5
                    value_234 = value_233 == 83.0
                    value_232 = value_234
                if value_232:
                    try:
                        value_235 = -(1.0)
                        return value_235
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
                value_236 = local_t2p_l7394_cdda8a92a5_5
                value_237 = value_236 == 112.0
                value_238 = value_237
                if not value_237:
                    value_239 = local_t2p_l7394_cdda8a92a5_5
                    value_240 = value_239 == 80.0
                    value_238 = value_240
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_241)
                        if value_241 is None:
                            raise PortableFault(1, None)
                        value_242 = value_241.get()
                        _stmt_stack[-1].append(value_242)
                        value_243 = (value_242._fields[2].get() if value_242._addressed & (1 << 2) else value_242._fields[2])
                        if value_243:
                            _stmt_stack.append([])
                            try:
                                value_244 = _Cell("t2p: Unicode property escapes (\\p) are not translated yet")
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_244)
                                _stmt_stack[-1].append(value_245)
                            except (_Return, _Thrown) as _stmt_error:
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                value_246 = local_t2p_l7394_cdda8a92a5_5
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_isDigit_3332____a95b760c85(state, value_247)
                if value_248:
                    _stmt_stack.append([])
                    try:
                        value_249 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_249)
                        if value_249 is None:
                            raise PortableFault(1, None)
                        value_250 = value_249.get()
                        _stmt_stack[-1].append(value_250)
                        value_251 = (value_250._fields[2].get() if value_250._addressed & (1 << 2) else value_250._fields[2])
                        if value_251:
                            _stmt_stack.append([])
                            try:
                                value_252 = local_t2p_l7392_6e7fc515c2_0.get()
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_253, value_254)
                                _stmt_stack[-1].append(value_255)
                            except (_Return, _Thrown) as _stmt_error:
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l7397_6c708e6d0b_255 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l7398_b7680638ab_256 = 0.0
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
                                value_258 = local_t2p_l7398_b7680638ab_256
                                value_259 = value_258 < 3.0
                                value_260 = value_259
                                if value_259:
                                    value_261 = local_t2p_l7392_6e7fc515c2_0.get()
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell(value_261)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_262)
                                    value_264 = value_263 >= 48.0
                                    value_260 = value_264
                                value_265 = value_260
                                if value_260:
                                    value_266 = local_t2p_l7392_6e7fc515c2_0.get()
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_267)
                                    value_269 = value_268 <= 55.0
                                    value_265 = value_269
                                value_270 = value_265
                                if value_265:
                                    value_271 = local_t2p_l7397_6c708e6d0b_255
                                    value_272 = value_271 * 8.0
                                    value_273 = local_t2p_l7392_6e7fc515c2_0.get()
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_274)
                                    value_276 = value_275 - 48.0
                                    value_277 = value_272 + value_276
                                    value_278 = value_277 <= 255.0
                                    value_270 = value_278
                                value_279 = value_270
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_279:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_280 = local_t2p_l7397_6c708e6d0b_255
                                    value_281 = value_280 * 8.0
                                    value_282 = local_t2p_l7392_6e7fc515c2_0.get()
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_peek_3010____7c1c750ba1(state, value_283)
                                    value_285 = value_284 - 48.0
                                    value_286 = value_281 + value_285
                                    local_t2p_l7397_6c708e6d0b_255 = value_286
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_287 = None
                                    try:
                                        value_289 = local_t2p_l7392_6e7fc515c2_0.get()
                                        if value_289 is None:
                                            raise PortableFault(1, None)
                                        value_290 = value_289.get()
                                        value_288 = value_290
                                    except PortableFault as value_291:
                                        value_287 = value_291
                                        value_288 = None
                                    value_292 = local_t2p_l7392_6e7fc515c2_0.get()
                                    if value_292 is None:
                                        raise PortableFault(1, None)
                                    value_293 = value_292.get()
                                    value_294 = (value_293._fields[1].get() if value_293._addressed & (1 << 1) else value_293._fields[1])
                                    value_295 = value_294 + 1.0
                                    if value_287 is not None:
                                        raise value_287
                                    value_288._cell(1).value = value_295
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_296 = local_t2p_l7398_b7680638ab_256
                                    value_297 = value_296 + 1.0
                                    local_t2p_l7398_b7680638ab_256 = value_297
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
                        value_298 = local_t2p_l7398_b7680638ab_256
                        value_299 = value_298 == 0.0
                        if value_299:
                            try:
                                value_300 = None
                                try:
                                    value_302 = local_t2p_l7392_6e7fc515c2_0.get()
                                    if value_302 is None:
                                        raise PortableFault(1, None)
                                    value_303 = value_302.get()
                                    value_301 = value_303
                                except PortableFault as value_304:
                                    value_300 = value_304
                                    value_301 = None
                                value_305 = local_t2p_l7392_6e7fc515c2_0.get()
                                if value_305 is None:
                                    raise PortableFault(1, None)
                                value_306 = value_305.get()
                                value_307 = (value_306._fields[1].get() if value_306._addressed & (1 << 1) else value_306._fields[1])
                                value_308 = value_307 + 1.0
                                if value_300 is not None:
                                    raise value_300
                                value_301._cell(1).value = value_308
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_309 = local_t2p_l7394_cdda8a92a5_5
                                return value_309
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
                        value_310 = local_t2p_l7397_6c708e6d0b_255
                        return value_310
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
                value_311 = local_t2p_l7392_6e7fc515c2_0.get()
                _stmt_stack[-1].append(value_311)
                if value_311 is None:
                    raise PortableFault(1, None)
                value_312 = value_311.get()
                _stmt_stack[-1].append(value_312)
                value_313 = (value_312._fields[2].get() if value_312._addressed & (1 << 2) else value_312._fields[2])
                value_314 = value_313
                if value_313:
                    value_315 = local_t2p_l7394_cdda8a92a5_5
                    value_316 = _Cell(value_315)
                    _stmt_stack[-1].append(value_316)
                    value_317 = unit_5229676a188f.fn_t2p_rt_regexp_ts_isSyntaxChar_3669____c970b25a5c(state, value_316)
                    value_318 = not (value_317)
                    value_314 = value_318
                value_319 = value_314
                if value_314:
                    value_320 = local_t2p_l7393_555b81b06b_1.get()
                    value_321 = value_320
                    if value_320:
                        value_322 = local_t2p_l7394_cdda8a92a5_5
                        value_323 = value_322 == 45.0
                        value_321 = value_323
                    value_324 = not (value_321)
                    value_319 = value_324
                if value_319:
                    _stmt_stack.append([])
                    try:
                        value_325 = local_t2p_l7392_6e7fc515c2_0.get()
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell("Invalid escape")
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_syntaxError_2707____d32a9f49a7(state, value_326, value_327)
                        _stmt_stack[-1].append(value_328)
                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_329 = local_t2p_l7392_6e7fc515c2_0.get()
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = unit_5229676a188f.fn_t2p_rt_regexp_ts_sourceCodePoint_10022___0bf8d91572(state, value_330)
                return value_331
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244 = False
def fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244(state, local_t2p_l7413_1e875cf539_0, local_t2p_l7414_7590c5a8cb_1, local_t2p_l7415_630ac058fd_2):
    "Generated function: fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244"
    global _linked_fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_classCode_18520____e3fb19f244 = True
    with state._heap.frame(state, (local_t2p_l7413_1e875cf539_0, local_t2p_l7414_7590c5a8cb_1, local_t2p_l7415_630ac058fd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l7413_1e875cf539_0.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                        if value_6:
                            value_7 = 17.0
                        else:
                            value_7 = 3.0
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l7414_7590c5a8cb_1.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = len(value_10.cells)
                        value_12 = int(value_11) & ((1 << 64) - 1)
                        value_13 = float(value_12)
                        if 2.0 == 0.0:
                            value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 2.0))
                        else:
                            value_14 = value_13 / 2.0
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l7415_630ac058fd_2.get()
                        if value_16:
                            value_17 = 1.0
                        else:
                            value_17 = 0.0
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_8, value_15, value_18], 3))
                        local_t2p_l7416_bf08c81af1_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l7416_bf08c81af1_19)
                    value_22 = value_21
                local_t2p_l7417_8692db9f5a_22 = value_22
                _roots.scopes[-1].append(local_t2p_l7417_8692db9f5a_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l7417_8692db9f5a_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7414_7590c5a8cb_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_append_2897____0e4869174f(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l7417_8692db9f5a_22
                _roots.operands[0].append(value_29)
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

_linked_fn_t2p_rt_regexp_ts_widthAt_25835____127504e216 = False
def fn_t2p_rt_regexp_ts_widthAt_25835____127504e216(state, local_t2p_l7499_90ac5ddc4b_0, local_t2p_l7500_31a52f369e_1, local_t2p_l7501_8d6e1c5208_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_widthAt_25835____127504e216"
    global _linked_fn_t2p_rt_regexp_ts_widthAt_25835____127504e216, unit_74a9ef478e7d
    if not _linked_fn_t2p_rt_regexp_ts_widthAt_25835____127504e216:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        _linked_fn_t2p_rt_regexp_ts_widthAt_25835____127504e216 = True
    with state._heap.frame(state, (local_t2p_l7499_90ac5ddc4b_0, local_t2p_l7500_31a52f369e_1, local_t2p_l7501_8d6e1c5208_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7499_90ac5ddc4b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7500_31a52f369e_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7501_8d6e1c5208_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_charAt_25255____70954c752d(state, value_5, value_7, value_9)
                value_11 = value_10 > 65535.0
                if value_11:
                    value_12 = 2.0
                else:
                    value_12 = 1.0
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

_linked_fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d = False
def fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d(state, local_t2p_l7555_b56cbe6eac_0, local_t2p_l7556_f57d7c3ff0_1, local_t2p_l7557_938c8a471d_2):
    "Generated function: fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d"
    global _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d, unit_5229676a188f, unit_ba81cffc06f1
    if not _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_0 as unit_5229676a188f
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        _linked_fn_t2p_rt_regexp_ts_regExpMatchAt_32554____dcef5bf75d = True
    with state._heap.frame(state, (local_t2p_l7555_b56cbe6eac_0, local_t2p_l7556_f57d7c3ff0_1, local_t2p_l7557_938c8a471d_2,)) as _roots:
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
                                local_t2p_l7558_15e94a3028_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l7558_15e94a3028_4)
                            value_7 = value_6
                        with _roots.heap.scope_context:
                            try:
                                value_8 = _Vector([], 0)
                                local_t2p_l7559_7c3844a768_8 = _roots.bind(_Cell(value_8))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = _roots.keep(local_t2p_l7559_7c3844a768_8)
                            value_11 = value_10
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l7560_3b790ba6f7_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l7560_3b790ba6f7_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l7561_68898b129b_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l7561_68898b129b_16)
                            value_19 = value_18
                        value_20 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_26228____011ae6a533(value_7, value_11, value_15, value_19))
                        local_t2p_l7562_44f5180ace_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l7562_44f5180ace_20)
                    value_23 = value_22
                local_t2p_l7563_046567f3af_23 = value_23
                _roots.scopes[-1].append(local_t2p_l7563_046567f3af_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7564_45a719a720_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l7564_45a719a720_24
                            value_27 = local_t2p_l7555_b56cbe6eac_0.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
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
                                value_32 = local_t2p_l7563_046567f3af_23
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
                                value_39 = local_t2p_l7564_45a719a720_24
                                value_40 = value_39 + 1.0
                                local_t2p_l7564_45a719a720_24 = value_40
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
                    local_t2p_l7565_c401849972_40 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l7565_c401849972_40
                            value_43 = local_t2p_l7555_b56cbe6eac_0.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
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
                                value_48 = local_t2p_l7563_046567f3af_23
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
                                value_55 = local_t2p_l7565_c401849972_40
                                value_56 = value_55 + 1.0
                                local_t2p_l7565_c401849972_40 = value_56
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
                value_57 = local_t2p_l7555_b56cbe6eac_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7556_f57d7c3ff0_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(0.0)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l7557_938c8a471d_2.get()
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l7563_046567f3af_23
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = -(1.0)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(1.0)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5229676a188f.fn_t2p_rt_regexp_ts_execute_26785____380677002e(state, value_58, value_60, value_61, value_63, value_65, value_67, value_68)
                value_70 = value_69 < 0.0
                if value_70:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = _Vector([], 0)
                                local_t2p_l7566_cf03e2240c_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l7566_cf03e2240c_71)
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
                value_75 = local_t2p_l7563_046567f3af_23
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

_linked_fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb = False
def fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb(state, local_t2p_l7570_fa7080b290_0, local_t2p_l7571_e17f4a0b1d_1):
    "Generated function: fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb"
    global _linked_fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb, unit_851cbb19034b, unit_ac2a4879f67a, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_programOf_33592____524ca394cb = True
    with state._heap.frame(state, (local_t2p_l7570_fa7080b290_0, local_t2p_l7571_e17f4a0b1d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7570_fa7080b290_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l7570_fa7080b290_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l7572_8dc8dcf6a1_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l7572_8dc8dcf6a1_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l7572_8dc8dcf6a1_10
                            value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                            value_15 = value_14 == 22
                            if value_15:
                                try:
                                    value_16 = local_t2p_l7572_8dc8dcf6a1_10
                                    if value_16.tag != 22:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.cells[2].get()
                                    _roots.operands[0].append(value_17)
                                    return value_17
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
                value_18 = local_t2p_l7571_e17f4a0b1d_1.get()
                value_19 = "Method RegExp.prototype." + value_18
                value_20 = value_19 + " called on incompatible receiver "
                value_21 = local_t2p_l7570_fa7080b290_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_receiverText_32943____3bcc1a63a3(state, value_23)
                value_25 = value_20 + value_24
                value_26 = value_25 + ""
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_27)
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
            _stmt_stack.append([])
            try:
                value_29 = _Cell("")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015(state, value_29, value_30)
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

_linked_fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302 = False
def fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, local_t2p_l7595_0f3a4f0780_0, local_t2p_l7596_ffb7ec3159_1):
    "Generated function: fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302"
    global _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302, unit_5a6dc32cde16, unit_851cbb19034b, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302 = True
    with state._heap.frame(state, (local_t2p_l7595_0f3a4f0780_0, local_t2p_l7596_ffb7ec3159_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7595_0f3a4f0780_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7596_ffb7ec3159_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_compileRegExp_22207____e0316ef015(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7597_fc0fde4588_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7597_fc0fde4588_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpGlobal_55033____9464ad82e2(state)
                _stmt_stack[-1].append(value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7595_0f3a4f0780_0.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7596_ffb7ec3159_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_canonicalFlags_36284____c58919097c(state, value_17)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7597_fc0fde4588_7
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(22, [value_15, value_19, value_21])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_13, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = value_24
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_25,))
                _stmt_stack[-1].append(value_26)
                local_t2p_l7598_fe9c852689_26 = value_26
                _roots.scopes[-1].append(local_t2p_l7598_fe9c852689_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l7598_fe9c852689_26
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 6
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l7598_fe9c852689_26
                        if value_31.tag != 6:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_34)
                        value_35 = 0.0
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_33, value_34, value_37, value_38, value_39, value_40)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l7598_fe9c852689_26
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[0].append(value_43)
                return value_43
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

_linked_fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1 = False
def fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1(state, local_t2p_l7657_59a4f121de_0, local_t2p_l7658_9f0c26111e_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1"
    global _linked_fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_regexp_ts_regExpToString_40737____38badbc8d1 = True
    with state._heap.frame(state, (local_t2p_l7657_59a4f121de_0, local_t2p_l7658_9f0c26111e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7657_59a4f121de_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("source")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_8)
                value_10 = "/" + value_9
                value_11 = value_10 + "/"
                value_12 = local_t2p_l7657_59a4f121de_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("flags")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_17)
                value_19 = value_11 + value_18
                value_20 = value_19 + ""
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_21,))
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

def fn_t2p_rt_regexp_ts_compiledSources_1873____39f0753ce4(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledSources_1873____39f0753ce4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45818_f5f6bb9a76_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45818_f5f6bb9a76_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf = False
def fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf, unit_74a9ef478e7d
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        _linked_fn_t2p_rt_regexp_ts_t2p_top_55624_done___in_3b7a794acf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_t2p_top_55624____ec6229afc2(state)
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
