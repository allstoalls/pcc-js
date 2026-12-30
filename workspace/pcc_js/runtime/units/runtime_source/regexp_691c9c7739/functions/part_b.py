# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_group_15540____47839d3ca2 = False
def fn_t2p_rt_regexp_ts_group_15540____47839d3ca2(state, local_t2p_l132_5f21fb8a24_0):
    "Generated function: fn_t2p_rt_regexp_ts_group_15540____47839d3ca2"
    global _linked_fn_t2p_rt_regexp_ts_group_15540____47839d3ca2, unit_4f482208d373, unit_74a9ef478e7d, unit_881de94e997a, unit_db2dacd70e19, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_group_15540____47839d3ca2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_group_15540____47839d3ca2 = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l132_5f21fb8a24_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l132_5f21fb8a24_0.get()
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
            with _roots.heap.statement_context:
                value_11 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(63.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_12, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l132_5f21fb8a24_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(58.0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_16, value_17)
                        if value_18:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l132_5f21fb8a24_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    local_t2p_l133_93c8fd8dd5_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_21)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l132_5f21fb8a24_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(41.0)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_24, value_25)
                                    value_27 = not (value_26)
                                    if value_27:
                                        def value_28():
                                            _stmt_stack.append([])
                                            try:
                                                value_29 = local_t2p_l132_5f21fb8a24_0.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = _Cell("Unterminated group")
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_30, value_31)
                                                _stmt_stack[-1].append(value_32)
                                                _roots.operands[0].append(value_32)
                                                return (value_32,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_28()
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
                                    value_33 = local_t2p_l133_93c8fd8dd5_21
                                    _roots.operands[0].append(value_33)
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
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l132_5f21fb8a24_0.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_35)
                        local_t2p_l134_a802cd0be7_36 = value_36
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l134_a802cd0be7_36
                        value_39 = value_38 == 105.0
                        value_40 = value_39
                        if not value_39:
                            value_41 = local_t2p_l134_a802cd0be7_36
                            value_42 = value_41 == 109.0
                            value_40 = value_42
                        value_43 = value_40
                        if not value_40:
                            value_44 = local_t2p_l134_a802cd0be7_36
                            value_45 = value_44 == 115.0
                            value_43 = value_45
                        value_46 = value_43
                        if not value_43:
                            value_47 = local_t2p_l134_a802cd0be7_36
                            value_48 = value_47 == 45.0
                            value_46 = value_48
                        if value_46:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l132_5f21fb8a24_0.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_modifierGroup_14532____f22b18f63c(state, value_50)
                                _stmt_stack[-1].append(value_51)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l132_5f21fb8a24_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(60.0)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_53, value_54)
                        if value_55:
                            try:
                                value_56 = local_t2p_l132_5f21fb8a24_0.get()
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                local_t2p_l135_096085a258_58 = value_58
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_60 = local_t2p_l132_5f21fb8a24_0.get()
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                        value_63 = local_t2p_l132_5f21fb8a24_0.get()
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        value_67 = len(value_66.cells)
                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                        value_69 = float(value_68)
                                        value_70 = value_62 < value_69
                                        value_71 = value_70
                                        if value_70:
                                            value_72 = local_t2p_l132_5f21fb8a24_0.get()
                                            if value_72 is None:
                                                raise PortableFault(1, None)
                                            value_73 = value_72.get()
                                            value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                            if value_74 is None:
                                                raise PortableFault(1, None)
                                            value_75 = value_74.get()
                                            value_76 = local_t2p_l132_5f21fb8a24_0.get()
                                            if value_76 is None:
                                                raise PortableFault(1, None)
                                            value_77 = value_76.get()
                                            value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                            value_79 = value_78
                                            if math.isnan(value_79):
                                                value_79 = 0
                                            elif math.isinf(value_79):
                                                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                            else:
                                                value_79 = int(value_79)
                                            value_80 = int(value_79) & ((1 << 64) - 1)
                                            if value_80 < 0 or value_80 >= len(value_75.cells):
                                                raise PortableFault(1, None)
                                            value_81 = value_75.cells[value_80].get()
                                            value_82 = value_81 != 62.0
                                            value_71 = value_82
                                        value_83 = value_71
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_83:
                                        break
                                    try:
                                        def value_84():
                                            nonlocal local_t2p_l134_a802cd0be7_36, local_t2p_l135_096085a258_58
                                            try:
                                                value_85 = None
                                                try:
                                                    value_87 = local_t2p_l132_5f21fb8a24_0.get()
                                                    if value_87 is None:
                                                        raise PortableFault(1, None)
                                                    value_88 = value_87.get()
                                                    value_86 = value_88
                                                except PortableFault as value_89:
                                                    value_85 = value_89
                                                    value_86 = None
                                                value_90 = local_t2p_l132_5f21fb8a24_0.get()
                                                if value_90 is None:
                                                    raise PortableFault(1, None)
                                                value_91 = value_90.get()
                                                value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                                value_93 = value_92 + 1.0
                                                if value_85 is not None:
                                                    raise value_85
                                                value_86._cell(1).value = value_93
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_84()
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
                                value_94 = local_t2p_l132_5f21fb8a24_0.get()
                                _stmt_stack[-1].append(value_94)
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                value_97 = local_t2p_l132_5f21fb8a24_0.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = len(value_100.cells)
                                value_102 = int(value_101) & ((1 << 64) - 1)
                                value_103 = float(value_102)
                                value_104 = value_96 >= value_103
                                value_105 = value_104
                                if not value_104:
                                    value_106 = local_t2p_l132_5f21fb8a24_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    if value_106 is None:
                                        raise PortableFault(1, None)
                                    value_107 = value_106.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                    value_109 = local_t2p_l135_096085a258_58
                                    value_110 = value_108 == value_109
                                    value_105 = value_110
                                if value_105:
                                    _stmt_stack.append([])
                                    try:
                                        value_111 = local_t2p_l132_5f21fb8a24_0.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell("Invalid capture group name")
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_112, value_113)
                                        _stmt_stack[-1].append(value_114)
                                        _roots.operands[0].append(value_114)
                                        return value_114
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_115 = None
                                try:
                                    value_117 = local_t2p_l132_5f21fb8a24_0.get()
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_116 = value_118
                                except PortableFault as value_119:
                                    value_115 = value_119
                                    value_116 = None
                                value_120 = local_t2p_l132_5f21fb8a24_0.get()
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                                value_123 = value_122 + 1.0
                                if value_115 is not None:
                                    raise value_115
                                value_116._cell(1).value = value_123
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_124 = local_t2p_l132_5f21fb8a24_0.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell("Invalid group")
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_125, value_126)
                                _stmt_stack[-1].append(value_127)
                                _roots.operands[0].append(value_127)
                                return value_127
                            except (_Return, _Thrown) as _stmt_error:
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
                value_128 = None
                try:
                    value_130 = local_t2p_l132_5f21fb8a24_0.get()
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130.get()
                    value_129 = value_131
                except PortableFault as value_132:
                    value_128 = value_132
                    value_129 = None
                value_133 = local_t2p_l132_5f21fb8a24_0.get()
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133.get()
                value_135 = (value_134._fields[7].get() if value_134._addressed & (1 << 7) else value_134._fields[7])
                value_136 = value_135 + 1.0
                if value_128 is not None:
                    raise value_128
                value_129._cell(7).value = value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_137 = local_t2p_l132_5f21fb8a24_0.get()
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                value_139 = (value_138._fields[7].get() if value_138._addressed & (1 << 7) else value_138._fields[7])
                local_t2p_l136_ae846fa7aa_139 = value_139
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6777____fb86740e31(state, value_142)
                _stmt_stack[-1].append(value_143)
                local_t2p_l137_81d478ef98_143 = value_143
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(41.0)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_146, value_147)
                value_149 = not (value_148)
                if value_149:
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l132_5f21fb8a24_0.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("Unterminated group")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
                        _roots.operands[0].append(value_153)
                        return value_153
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_154 = _Cell(6.0)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l136_ae846fa7aa_139
                        value_156 = value_155 * 2.0
                        value_157 = local_t2p_l132_5f21fb8a24_0.get()
                        _stmt_stack[-1].append(value_157)
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = (value_158._fields[14].get() if value_158._addressed & (1 << 14) else value_158._fields[14])
                        if value_159:
                            value_160 = 1.0
                        else:
                            value_160 = 0.0
                        value_161 = value_156 + value_160
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _roots.keep(_Vector([value_154, value_162], 2))
                        local_t2p_l138_ca7e7b6362_163 = _roots.bind(_Cell(value_163))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = _roots.keep(local_t2p_l138_ca7e7b6362_163)
                    value_166 = value_165
                local_t2p_l139_5521bc3a57_166 = value_166
                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l139_5521bc3a57_166
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l137_81d478ef98_143
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_169, value_171)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_173 = local_t2p_l139_5521bc3a57_166
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173.get()
                _stmt_stack[-1].append(value_174)
                value_175 = value_174.capacity
                try:
                    value_174.cells.append(_Cell(6.0))
                    value_176 = len(value_174.cells)
                    value_174.capacity = value_175 if value_176 <= value_175 else max(value_176, max(1, value_175 * 2))
                    if value_174.capacity != value_175:
                        value_174.owner = object()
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
                value_177 = local_t2p_l139_5521bc3a57_166
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l136_ae846fa7aa_139
                value_180 = value_179 * 2.0
                value_181 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_181)
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181.get()
                _stmt_stack[-1].append(value_182)
                value_183 = (value_182._fields[14].get() if value_182._addressed & (1 << 14) else value_182._fields[14])
                if value_183:
                    value_184 = 0.0
                else:
                    value_184 = 1.0
                value_185 = value_180 + value_184
                value_186 = value_178.capacity
                try:
                    value_178.cells.append(_Cell(value_185))
                    value_187 = len(value_178.cells)
                    value_178.capacity = value_186 if value_187 <= value_186 else max(value_187, max(1, value_186 * 2))
                    if value_178.capacity != value_186:
                        value_178.owner = object()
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
                value_188 = local_t2p_l139_5521bc3a57_166
                _roots.operands[0].append(value_188)
                return value_188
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

def fn_t2p_rt_regexp_ts_literal_16506____45a8afff05(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1):
    "Generated function: fn_t2p_rt_regexp_ts_literal_16506____45a8afff05"
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l140_e536a2cffc_0.get()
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
                                value_10 = local_t2p_l141_870182163f_1.get()
                                value_11 = _Cell(value_10)
                                value_12 = local_t2p_l141_870182163f_1.get()
                                value_13 = _Cell(value_12)
                                value_14 = _Vector([value_7, value_8, value_9, value_11, value_13], 5)
                                local_t2p_l142_7614050236_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l142_7614050236_14)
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
                value_18 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = not (value_20)
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l141_870182163f_1.get()
                    value_24 = value_23 > 65535.0
                    value_22 = value_24
                if value_22:
                    try:
                        value_25 = local_t2p_l141_870182163f_1.get()
                        value_26 = value_25 - 65536.0
                        local_t2p_l143_6d81c35155_26 = value_26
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
                                value_29 = local_t2p_l143_6d81c35155_26
                                value_30 = local_t2p_l143_6d81c35155_26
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
                                value_37 = local_t2p_l143_6d81c35155_26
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
                                local_t2p_l144_afba9a0f90_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l144_afba9a0f90_41)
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
                        value_46 = local_t2p_l141_870182163f_1.get()
                        value_47 = _Cell(value_46)
                        value_48 = _Vector([value_45, value_47], 2)
                        local_t2p_l145_0cd52f4c23_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l145_0cd52f4c23_48)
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

_linked_fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182 = False
def fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182(state, local_t2p_l146_e0c98ecf34_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182"
    global _linked_fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182, unit_74a9ef478e7d, unit_881de94e997a, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_unicodeEscape_16859____719d3d0182 = True
    with state._heap.frame(state, (local_t2p_l146_e0c98ecf34_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(123.0)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_7, value_8)
                    value_5 = value_9
                if value_5:
                    try:
                        local_t2p_l147_f90dc91665_9 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = local_t2p_l146_e0c98ecf34_0.get()
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                        local_t2p_l148_6d4368a803_13 = value_13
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
                                value_15 = local_t2p_l146_e0c98ecf34_0.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_16)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_18)
                                value_20 = value_19
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_20:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l147_f90dc91665_9
                                    value_22 = value_21 * 16.0
                                    value_23 = local_t2p_l146_e0c98ecf34_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_24)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_26)
                                    value_28 = value_22 + value_27
                                    local_t2p_l147_f90dc91665_9 = value_28
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_29 = None
                                    try:
                                        value_31 = local_t2p_l146_e0c98ecf34_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_30 = value_32
                                    except PortableFault as value_33:
                                        value_29 = value_33
                                        value_30 = None
                                    value_34 = local_t2p_l146_e0c98ecf34_0.get()
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                    value_37 = value_36 + 1.0
                                    if value_29 is not None:
                                        raise value_29
                                    value_30._cell(1).value = value_37
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l147_f90dc91665_9
                                    value_39 = value_38 > 1114111.0
                                    if value_39:
                                        def value_40():
                                            nonlocal local_t2p_l147_f90dc91665_9, local_t2p_l148_6d4368a803_13
                                            with _roots.heap.statement_context:
                                                value_41 = local_t2p_l146_e0c98ecf34_0.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell("Invalid Unicode escape")
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_42, value_43)
                                                _stmt_stack[-1].append(value_44)
                                            with _roots.heap.statement_context:
                                                return (0.0,)
                                        _forwarded = value_40()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l146_e0c98ecf34_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                        value_48 = local_t2p_l148_6d4368a803_13
                        value_49 = value_47 == value_48
                        value_50 = value_49
                        if not value_49:
                            value_51 = local_t2p_l146_e0c98ecf34_0.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(125.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_881de94e997a.fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_52, value_53)
                            value_55 = not (value_54)
                            value_50 = value_55
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l146_e0c98ecf34_0.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("Invalid Unicode escape")
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_60 = local_t2p_l147_f90dc91665_9
                        return value_60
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
                value_61 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_62)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_64)
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(1.0)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_68, value_69)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_71)
                    value_66 = value_72
                value_73 = value_66
                if value_66:
                    value_74 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(2.0)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_75, value_76)
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_78)
                    value_73 = value_79
                value_80 = value_73
                if value_73:
                    value_81 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(3.0)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_82, value_83)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_85)
                    value_80 = value_86
                value_87 = not (value_80)
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l146_e0c98ecf34_0.get()
                        _stmt_stack[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[2].get() if value_89._addressed & (1 << 2) else value_89._fields[2])
                        if value_90:
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l146_e0c98ecf34_0.get()
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell("Invalid Unicode escape")
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_92, value_93)
                                _stmt_stack[-1].append(value_94)
                            except (_Return, _Thrown) as _stmt_error:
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
                        return 117.0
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
                value_95 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_96)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_98)
                value_100 = value_99 * 4096.0
                value_101 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(1.0)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_102, value_103)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_105)
                value_107 = value_106 * 256.0
                value_108 = value_100 + value_107
                value_109 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(2.0)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_110, value_111)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_113)
                value_115 = value_114 * 16.0
                value_116 = value_108 + value_115
                value_117 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(3.0)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_118, value_119)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_121)
                value_123 = value_116 + value_122
                local_t2p_l149_a3697c3e83_123 = value_123
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = None
                try:
                    value_127 = local_t2p_l146_e0c98ecf34_0.get()
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127.get()
                    value_126 = value_128
                except PortableFault as value_129:
                    value_125 = value_129
                    value_126 = None
                value_130 = local_t2p_l146_e0c98ecf34_0.get()
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130.get()
                value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                value_133 = value_132 + 4.0
                if value_125 is not None:
                    raise value_125
                value_126._cell(1).value = value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_134)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134.get()
                _stmt_stack[-1].append(value_135)
                value_136 = (value_135._fields[2].get() if value_135._addressed & (1 << 2) else value_135._fields[2])
                value_137 = value_136
                if value_136:
                    value_138 = local_t2p_l149_a3697c3e83_123
                    value_139 = value_138 >= 55296.0
                    value_137 = value_139
                value_140 = value_137
                if value_137:
                    value_141 = local_t2p_l149_a3697c3e83_123
                    value_142 = value_141 <= 56319.0
                    value_140 = value_142
                value_143 = value_140
                if value_140:
                    value_144 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_144)
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_145)
                    value_147 = value_146 == 92.0
                    value_143 = value_147
                value_148 = value_143
                if value_143:
                    value_149 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_149)
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = _Cell(1.0)
                    _stmt_stack[-1].append(value_151)
                    value_152 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_150, value_151)
                    value_153 = value_152 == 117.0
                    value_148 = value_153
                value_154 = value_148
                if value_148:
                    value_155 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_155)
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = _Cell(2.0)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_156, value_157)
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_159)
                    value_154 = value_160
                value_161 = value_154
                if value_154:
                    value_162 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell(3.0)
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_163, value_164)
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_166)
                    value_161 = value_167
                value_168 = value_161
                if value_161:
                    value_169 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_169)
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = _Cell(4.0)
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_170, value_171)
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_173)
                    value_168 = value_174
                value_175 = value_168
                if value_168:
                    value_176 = local_t2p_l146_e0c98ecf34_0.get()
                    _stmt_stack[-1].append(value_176)
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = _Cell(5.0)
                    _stmt_stack[-1].append(value_178)
                    value_179 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_177, value_178)
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_isHex_4064____639d6fa32a(state, value_180)
                    value_175 = value_181
                if value_175:
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l146_e0c98ecf34_0.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(2.0)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_183, value_184)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_186)
                        value_188 = value_187 * 4096.0
                        value_189 = local_t2p_l146_e0c98ecf34_0.get()
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(3.0)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_190, value_191)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_193)
                        value_195 = value_194 * 256.0
                        value_196 = value_188 + value_195
                        value_197 = local_t2p_l146_e0c98ecf34_0.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(4.0)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_198, value_199)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_201)
                        value_203 = value_202 * 16.0
                        value_204 = value_196 + value_203
                        value_205 = local_t2p_l146_e0c98ecf34_0.get()
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(5.0)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_206, value_207)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_hexOf_4180____b8eedbaf56(state, value_209)
                        value_211 = value_204 + value_210
                        local_t2p_l150_e87f8ce08f_211 = value_211
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l150_e87f8ce08f_211
                        value_214 = value_213 >= 56320.0
                        value_215 = value_214
                        if value_214:
                            value_216 = local_t2p_l150_e87f8ce08f_211
                            value_217 = value_216 <= 57343.0
                            value_215 = value_217
                        if value_215:
                            try:
                                value_218 = None
                                try:
                                    value_220 = local_t2p_l146_e0c98ecf34_0.get()
                                    if value_220 is None:
                                        raise PortableFault(1, None)
                                    value_221 = value_220.get()
                                    value_219 = value_221
                                except PortableFault as value_222:
                                    value_218 = value_222
                                    value_219 = None
                                value_223 = local_t2p_l146_e0c98ecf34_0.get()
                                if value_223 is None:
                                    raise PortableFault(1, None)
                                value_224 = value_223.get()
                                value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                                value_226 = value_225 + 6.0
                                if value_218 is not None:
                                    raise value_218
                                value_219._cell(1).value = value_226
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_227 = local_t2p_l149_a3697c3e83_123
                                value_228 = value_227 - 55296.0
                                value_229 = value_228 * 1024.0
                                value_230 = local_t2p_l150_e87f8ce08f_211
                                value_231 = value_230 - 56320.0
                                value_232 = value_229 + value_231
                                value_233 = value_232 + 65536.0
                                return value_233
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
                value_234 = local_t2p_l149_a3697c3e83_123
                return value_234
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

def fn_t2p_rt_regexp_ts_setPunctuator_26025____48a6ccb8b7(state, local_t2p_l217_b4ca42f6f8_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_setPunctuator_26025____48a6ccb8b7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l217_b4ca42f6f8_0.get()
            value_3 = value_2 == 33.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l217_b4ca42f6f8_0.get()
                value_6 = value_5 == 35.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l217_b4ca42f6f8_0.get()
                value_9 = value_8 == 37.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l217_b4ca42f6f8_0.get()
                value_12 = value_11 == 38.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l217_b4ca42f6f8_0.get()
                value_15 = value_14 == 44.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l217_b4ca42f6f8_0.get()
                value_18 = value_17 == 45.0
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l217_b4ca42f6f8_0.get()
                value_21 = value_20 == 58.0
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l217_b4ca42f6f8_0.get()
                value_24 = value_23 == 59.0
                value_22 = value_24
            value_25 = value_22
            if not value_22:
                value_26 = local_t2p_l217_b4ca42f6f8_0.get()
                value_27 = value_26 == 60.0
                value_25 = value_27
            value_28 = value_25
            if not value_25:
                value_29 = local_t2p_l217_b4ca42f6f8_0.get()
                value_30 = value_29 == 61.0
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l217_b4ca42f6f8_0.get()
                value_33 = value_32 == 62.0
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l217_b4ca42f6f8_0.get()
                value_36 = value_35 == 64.0
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l217_b4ca42f6f8_0.get()
                value_39 = value_38 == 96.0
                value_37 = value_39
            value_40 = value_37
            if not value_37:
                value_41 = local_t2p_l217_b4ca42f6f8_0.get()
                value_42 = value_41 == 126.0
                value_40 = value_42
            _leaf_result = value_40
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l217_b4ca42f6f8_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5 = False
def fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5(state, local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2):
    "Generated function: fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5"
    global _linked_fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5 = True
    with state._heap.frame(state, (local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l221_d6c300ab65_0.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                        if value_6:
                            value_7 = 15.0
                        else:
                            value_7 = 11.0
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l223_5ab93ccfa9_2.get()
                        if value_9:
                            value_10 = 1.0
                        else:
                            value_10 = 0.0
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l222_6f0d581dde_1.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = value_16 + 1.0
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_8, value_11, value_18], 3))
                        local_t2p_l224_cf6aece5de_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l224_cf6aece5de_19)
                    value_22 = value_21
                local_t2p_l225_a8efe57cb0_22 = value_22
                _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l225_a8efe57cb0_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l222_6f0d581dde_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l225_a8efe57cb0_22
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = value_30.capacity
                try:
                    value_30.cells.append(_Cell(0.0))
                    value_32 = len(value_30.cells)
                    value_30.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_30.capacity != value_31:
                        value_30.owner = object()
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
                value_33 = local_t2p_l225_a8efe57cb0_22
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339 = False
def fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339(state, local_t2p_l305_b60955803d_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339"
    global _linked_fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339, unit_232313f05355
    if not _linked_fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339 = True
    with state._heap.frame(state, (local_t2p_l305_b60955803d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l305_b60955803d_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e(state, value_3, value_4)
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

_linked_fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d = False
def fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d(state, local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1, local_t2p_l330_a7a556d2e6_2, local_t2p_l331_04a0b96ad3_3, local_t2p_l332_2e8e5cea2c_4, local_t2p_l333_c4a0bbdee7_5, local_t2p_l334_b526001ead_6) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d"
    global _linked_fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d, unit_4fb770ef35bb, unit_5a6dc32cde16, unit_74a9ef478e7d, unit_8464c6923070, unit_ba81cffc06f1, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739 import types as unit_ba81cffc06f1
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d = True
    with state._heap.frame(state, (local_t2p_l328_670452ffce_0, local_t2p_l329_66e44cccec_1, local_t2p_l330_a7a556d2e6_2, local_t2p_l331_04a0b96ad3_3, local_t2p_l332_2e8e5cea2c_4, local_t2p_l333_c4a0bbdee7_5, local_t2p_l334_b526001ead_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l328_670452ffce_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                local_t2p_l335_a902c26e78_10 = _roots.bind(_Cell(value_10))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l329_66e44cccec_1.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                local_t2p_l336_38fbb941ca_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l328_670452ffce_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                local_t2p_l337_e2a8cb9c5b_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = local_t2p_l330_a7a556d2e6_2.get()
                local_t2p_l338_73e917c1d2_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_24 = local_t2p_l331_04a0b96ad3_3.get()
                local_t2p_l339_697156627f_24 = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l335_a902c26e78_10.get()
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                value_29 = local_t2p_l338_73e917c1d2_22
                                value_30 = value_29
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
                                local_t2p_l340_8671252379_32 = value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l334_b526001ead_6.get()
                                value_35 = value_34 > 0.0
                                if value_35:
                                    value_37 = local_t2p_l339_697156627f_24
                                    value_36 = value_37
                                else:
                                    value_38 = local_t2p_l329_66e44cccec_1.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l339_697156627f_24
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l337_e2a8cb9c5b_20
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_previousPosition_35225__2c1494f0e0(state, value_39, value_41, value_43)
                                    value_36 = value_44
                                local_t2p_l341_e05c5baa67_44 = value_36
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l342_b343c6b969_45 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_47 = local_t2p_l340_8671252379_32
                                value_48 = value_47 == 0.0
                                if value_48:
                                    try:
                                        value_49 = local_t2p_l339_697156627f_24
                                        return value_49
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l340_8671252379_32
                                        value_51 = value_50 == 1.0
                                        if value_51:
                                            def value_52():
                                                nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                with _roots.heap.statement_context:
                                                    value_53 = local_t2p_l341_e05c5baa67_44
                                                    value_54 = value_53 >= 0.0
                                                    value_55 = value_54
                                                    if value_54:
                                                        value_56 = local_t2p_l341_e05c5baa67_44
                                                        value_57 = local_t2p_l336_38fbb941ca_16
                                                        value_58 = value_56 < value_57
                                                        value_55 = value_58
                                                    value_59 = value_55
                                                    if value_55:
                                                        value_60 = local_t2p_l329_66e44cccec_1.get()
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = local_t2p_l341_e05c5baa67_44
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l337_e2a8cb9c5b_20
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, value_61, value_63, value_65)
                                                        value_67 = local_t2p_l335_a902c26e78_10.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l338_73e917c1d2_22
                                                        value_70 = value_69 + 1.0
                                                        value_71 = value_70
                                                        if math.isnan(value_71):
                                                            value_71 = 0
                                                        elif math.isinf(value_71):
                                                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                                        else:
                                                            value_71 = int(value_71)
                                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                                        if value_72 < 0 or value_72 >= len(value_68.cells):
                                                            raise PortableFault(1, None)
                                                        value_73 = value_68.cells[value_72].get()
                                                        value_74 = value_66 == value_73
                                                        value_59 = value_74
                                                    if value_59:
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l334_b526001ead_6.get()
                                                            value_76 = value_75 > 0.0
                                                            if value_76:
                                                                value_78 = local_t2p_l339_697156627f_24
                                                                value_79 = local_t2p_l329_66e44cccec_1.get()
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = _Cell(value_79)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = local_t2p_l341_e05c5baa67_44
                                                                value_82 = _Cell(value_81)
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = local_t2p_l337_e2a8cb9c5b_20
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, value_80, value_82, value_84)
                                                                value_86 = value_78 + value_85
                                                                value_77 = value_86
                                                            else:
                                                                value_87 = local_t2p_l341_e05c5baa67_44
                                                                value_77 = value_87
                                                            local_t2p_l339_697156627f_24 = value_77
                                                        try:
                                                            value_88 = local_t2p_l338_73e917c1d2_22
                                                            value_89 = value_88 + 2.0
                                                            local_t2p_l338_73e917c1d2_22 = value_89
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        try:
                                                            local_t2p_l342_b343c6b969_45 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                            value_52()
                                        else:
                                            def value_90():
                                                nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                with _roots.heap.statement_context:
                                                    value_91 = local_t2p_l340_8671252379_32
                                                    value_92 = value_91 == 2.0
                                                    if value_92:
                                                        with _roots.heap.statement_context:
                                                            value_93 = local_t2p_l341_e05c5baa67_44
                                                            value_94 = value_93 >= 0.0
                                                            value_95 = value_94
                                                            if value_94:
                                                                value_96 = local_t2p_l341_e05c5baa67_44
                                                                value_97 = local_t2p_l336_38fbb941ca_16
                                                                value_98 = value_96 < value_97
                                                                value_95 = value_98
                                                            value_99 = value_95
                                                            if value_95:
                                                                value_100 = local_t2p_l335_a902c26e78_10.get()
                                                                _stmt_stack[-1].append(value_100)
                                                                if value_100 is None:
                                                                    raise PortableFault(1, None)
                                                                value_101 = value_100.get()
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = local_t2p_l338_73e917c1d2_22
                                                                value_103 = value_102 + 1.0
                                                                value_104 = value_103
                                                                if math.isnan(value_104):
                                                                    value_104 = 0
                                                                elif math.isinf(value_104):
                                                                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                                                else:
                                                                    value_104 = int(value_104)
                                                                value_105 = int(value_104) & ((1 << 64) - 1)
                                                                if value_105 < 0 or value_105 >= len(value_101.cells):
                                                                    raise PortableFault(1, None)
                                                                value_106 = value_101.cells[value_105].get()
                                                                value_107 = value_106 == 1.0
                                                                value_108 = value_107
                                                                if not value_107:
                                                                    value_109 = local_t2p_l329_66e44cccec_1.get()
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = _Cell(value_109)
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = local_t2p_l341_e05c5baa67_44
                                                                    value_112 = _Cell(value_111)
                                                                    _stmt_stack[-1].append(value_112)
                                                                    value_113 = local_t2p_l337_e2a8cb9c5b_20
                                                                    value_114 = _Cell(value_113)
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, value_110, value_112, value_114)
                                                                    value_116 = _Cell(value_115)
                                                                    _stmt_stack[-1].append(value_116)
                                                                    value_117 = unit_8464c6923070.fn_t2p_rt_regexp_ts_isLineTerminator_33912__7d8aec1ab7(state, value_116)
                                                                    value_118 = not (value_117)
                                                                    value_108 = value_118
                                                                value_99 = value_108
                                                            if value_99:
                                                                with _roots.heap.statement_context:
                                                                    value_119 = local_t2p_l334_b526001ead_6.get()
                                                                    value_120 = value_119 > 0.0
                                                                    if value_120:
                                                                        value_122 = local_t2p_l339_697156627f_24
                                                                        value_123 = local_t2p_l329_66e44cccec_1.get()
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = _Cell(value_123)
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = local_t2p_l341_e05c5baa67_44
                                                                        value_126 = _Cell(value_125)
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = local_t2p_l337_e2a8cb9c5b_20
                                                                        value_128 = _Cell(value_127)
                                                                        _stmt_stack[-1].append(value_128)
                                                                        value_129 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, value_124, value_126, value_128)
                                                                        value_130 = value_122 + value_129
                                                                        value_121 = value_130
                                                                    else:
                                                                        value_131 = local_t2p_l341_e05c5baa67_44
                                                                        value_121 = value_131
                                                                    local_t2p_l339_697156627f_24 = value_121
                                                                try:
                                                                    value_132 = local_t2p_l338_73e917c1d2_22
                                                                    value_133 = value_132 + 2.0
                                                                    local_t2p_l338_73e917c1d2_22 = value_133
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                try:
                                                                    local_t2p_l342_b343c6b969_45 = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_134 = local_t2p_l340_8671252379_32
                                                            value_135 = value_134 == 3.0
                                                            value_136 = value_135
                                                            if not value_135:
                                                                value_137 = local_t2p_l340_8671252379_32
                                                                value_138 = value_137 == 17.0
                                                                value_136 = value_138
                                                            if value_136:
                                                                with _roots.heap.statement_context:
                                                                    value_139 = local_t2p_l341_e05c5baa67_44
                                                                    value_140 = value_139 < 0.0
                                                                    value_141 = value_140
                                                                    if not value_140:
                                                                        value_142 = local_t2p_l341_e05c5baa67_44
                                                                        value_143 = local_t2p_l336_38fbb941ca_16
                                                                        value_144 = value_142 >= value_143
                                                                        value_141 = value_144
                                                                    if value_141:
                                                                        try:
                                                                            local_t2p_l342_b343c6b969_45 = False
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_145 = local_t2p_l329_66e44cccec_1.get()
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = _Cell(value_145)
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = local_t2p_l341_e05c5baa67_44
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = local_t2p_l337_e2a8cb9c5b_20
                                                                            value_150 = _Cell(value_149)
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, value_146, value_148, value_150)
                                                                            local_t2p_l343_a5205c3b57_151 = value_151
                                                                        with _roots.heap.statement_context:
                                                                            value_153 = local_t2p_l335_a902c26e78_10.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = _Cell(value_153)
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = local_t2p_l338_73e917c1d2_22
                                                                            value_156 = _Cell(value_155)
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = local_t2p_l335_a902c26e78_10.get()
                                                                            _stmt_stack[-1].append(value_157)
                                                                            if value_157 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_158 = value_157.get()
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = local_t2p_l338_73e917c1d2_22
                                                                            value_160 = value_159 + 1.0
                                                                            value_161 = value_160
                                                                            if math.isnan(value_161):
                                                                                value_161 = 0
                                                                            elif math.isinf(value_161):
                                                                                value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                                                                            else:
                                                                                value_161 = int(value_161)
                                                                            value_162 = int(value_161) & ((1 << 64) - 1)
                                                                            if value_162 < 0 or value_162 >= len(value_158.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_163 = value_158.cells[value_162].get()
                                                                            value_164 = _Cell(value_163)
                                                                            _stmt_stack[-1].append(value_164)
                                                                            value_165 = local_t2p_l343_a5205c3b57_151
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9(state, value_154, value_156, value_164, value_166)
                                                                            local_t2p_l344_14dfc5db96_167 = value_167
                                                                        with _roots.heap.statement_context:
                                                                            value_169 = local_t2p_l344_14dfc5db96_167
                                                                            value_170 = not (value_169)
                                                                            value_171 = value_170
                                                                            if value_170:
                                                                                value_172 = local_t2p_l340_8671252379_32
                                                                                value_173 = value_172 == 17.0
                                                                                value_171 = value_173
                                                                            if value_171:
                                                                                with _roots.heap.statement_context:
                                                                                    value_174 = local_t2p_l343_a5205c3b57_151
                                                                                    value_175 = _Cell(value_174)
                                                                                    _stmt_stack[-1].append(value_175)
                                                                                    value_176 = local_t2p_l337_e2a8cb9c5b_20
                                                                                    value_177 = _Cell(value_176)
                                                                                    _stmt_stack[-1].append(value_177)
                                                                                    value_178 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_175, value_177)
                                                                                    local_t2p_l345_3f7dd99a61_178 = value_178
                                                                                with _roots.heap.statement_context:
                                                                                    value_180 = local_t2p_l345_3f7dd99a61_178
                                                                                    value_181 = _Cell(value_180)
                                                                                    _stmt_stack[-1].append(value_181)
                                                                                    value_182 = fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339(state, value_181)
                                                                                    local_t2p_l346_6915abd1f2_182 = value_182
                                                                                with _roots.heap.statement_context:
                                                                                    value_184 = local_t2p_l345_3f7dd99a61_178
                                                                                    value_185 = _Cell(value_184)
                                                                                    _stmt_stack[-1].append(value_185)
                                                                                    value_186 = unit_8464c6923070.fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e(state, value_185)
                                                                                    local_t2p_l347_8684e3be51_186 = value_186
                                                                                with _roots.heap.statement_context:
                                                                                    value_188 = local_t2p_l335_a902c26e78_10.get()
                                                                                    _stmt_stack[-1].append(value_188)
                                                                                    value_189 = _Cell(value_188)
                                                                                    _stmt_stack[-1].append(value_189)
                                                                                    value_190 = local_t2p_l338_73e917c1d2_22
                                                                                    value_191 = _Cell(value_190)
                                                                                    _stmt_stack[-1].append(value_191)
                                                                                    value_192 = local_t2p_l335_a902c26e78_10.get()
                                                                                    _stmt_stack[-1].append(value_192)
                                                                                    if value_192 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_193 = value_192.get()
                                                                                    _stmt_stack[-1].append(value_193)
                                                                                    value_194 = local_t2p_l338_73e917c1d2_22
                                                                                    value_195 = value_194 + 1.0
                                                                                    value_196 = value_195
                                                                                    if math.isnan(value_196):
                                                                                        value_196 = 0
                                                                                    elif math.isinf(value_196):
                                                                                        value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                                                                    else:
                                                                                        value_196 = int(value_196)
                                                                                    value_197 = int(value_196) & ((1 << 64) - 1)
                                                                                    if value_197 < 0 or value_197 >= len(value_193.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_198 = value_193.cells[value_197].get()
                                                                                    value_199 = _Cell(value_198)
                                                                                    _stmt_stack[-1].append(value_199)
                                                                                    value_200 = local_t2p_l345_3f7dd99a61_178
                                                                                    value_201 = _Cell(value_200)
                                                                                    _stmt_stack[-1].append(value_201)
                                                                                    value_202 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9(state, value_189, value_191, value_199, value_201)
                                                                                    local_t2p_l344_14dfc5db96_167 = value_202
                                                                                with _roots.heap.statement_context:
                                                                                    value_203 = local_t2p_l344_14dfc5db96_167
                                                                                    value_204 = not (value_203)
                                                                                    value_205 = value_204
                                                                                    if value_204:
                                                                                        value_206 = local_t2p_l346_6915abd1f2_182
                                                                                        value_207 = _Cell(value_206)
                                                                                        _stmt_stack[-1].append(value_207)
                                                                                        value_208 = local_t2p_l337_e2a8cb9c5b_20
                                                                                        value_209 = _Cell(value_208)
                                                                                        _stmt_stack[-1].append(value_209)
                                                                                        value_210 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_207, value_209)
                                                                                        value_211 = local_t2p_l345_3f7dd99a61_178
                                                                                        value_212 = value_210 == value_211
                                                                                        value_205 = value_212
                                                                                    if value_205:
                                                                                        def value_213():
                                                                                            nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l343_a5205c3b57_151, local_t2p_l344_14dfc5db96_167, local_t2p_l345_3f7dd99a61_178, local_t2p_l346_6915abd1f2_182, local_t2p_l347_8684e3be51_186
                                                                                            with _roots.heap.statement_context:
                                                                                                value_214 = local_t2p_l335_a902c26e78_10.get()
                                                                                                _stmt_stack[-1].append(value_214)
                                                                                                value_215 = _Cell(value_214)
                                                                                                _stmt_stack[-1].append(value_215)
                                                                                                value_216 = local_t2p_l338_73e917c1d2_22
                                                                                                value_217 = _Cell(value_216)
                                                                                                _stmt_stack[-1].append(value_217)
                                                                                                value_218 = local_t2p_l335_a902c26e78_10.get()
                                                                                                _stmt_stack[-1].append(value_218)
                                                                                                if value_218 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_219 = value_218.get()
                                                                                                _stmt_stack[-1].append(value_219)
                                                                                                value_220 = local_t2p_l338_73e917c1d2_22
                                                                                                value_221 = value_220 + 1.0
                                                                                                value_222 = value_221
                                                                                                if math.isnan(value_222):
                                                                                                    value_222 = 0
                                                                                                elif math.isinf(value_222):
                                                                                                    value_222 = ((1 << 64) - 1) if value_222 > 0 else 0
                                                                                                else:
                                                                                                    value_222 = int(value_222)
                                                                                                value_223 = int(value_222) & ((1 << 64) - 1)
                                                                                                if value_223 < 0 or value_223 >= len(value_219.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_224 = value_219.cells[value_223].get()
                                                                                                value_225 = _Cell(value_224)
                                                                                                _stmt_stack[-1].append(value_225)
                                                                                                value_226 = local_t2p_l346_6915abd1f2_182
                                                                                                value_227 = _Cell(value_226)
                                                                                                _stmt_stack[-1].append(value_227)
                                                                                                value_228 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9(state, value_215, value_217, value_225, value_227)
                                                                                                local_t2p_l344_14dfc5db96_167 = value_228
                                                                                        value_213()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    value_229 = local_t2p_l344_14dfc5db96_167
                                                                                    value_230 = not (value_229)
                                                                                    value_231 = value_230
                                                                                    if value_230:
                                                                                        value_232 = local_t2p_l347_8684e3be51_186
                                                                                        value_233 = _Cell(value_232)
                                                                                        _stmt_stack[-1].append(value_233)
                                                                                        value_234 = local_t2p_l337_e2a8cb9c5b_20
                                                                                        value_235 = _Cell(value_234)
                                                                                        _stmt_stack[-1].append(value_235)
                                                                                        value_236 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_233, value_235)
                                                                                        value_237 = local_t2p_l345_3f7dd99a61_178
                                                                                        value_238 = value_236 == value_237
                                                                                        value_231 = value_238
                                                                                    if value_231:
                                                                                        def value_239():
                                                                                            nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l343_a5205c3b57_151, local_t2p_l344_14dfc5db96_167, local_t2p_l345_3f7dd99a61_178, local_t2p_l346_6915abd1f2_182, local_t2p_l347_8684e3be51_186
                                                                                            with _roots.heap.statement_context:
                                                                                                value_240 = local_t2p_l335_a902c26e78_10.get()
                                                                                                _stmt_stack[-1].append(value_240)
                                                                                                value_241 = _Cell(value_240)
                                                                                                _stmt_stack[-1].append(value_241)
                                                                                                value_242 = local_t2p_l338_73e917c1d2_22
                                                                                                value_243 = _Cell(value_242)
                                                                                                _stmt_stack[-1].append(value_243)
                                                                                                value_244 = local_t2p_l335_a902c26e78_10.get()
                                                                                                _stmt_stack[-1].append(value_244)
                                                                                                if value_244 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_245 = value_244.get()
                                                                                                _stmt_stack[-1].append(value_245)
                                                                                                value_246 = local_t2p_l338_73e917c1d2_22
                                                                                                value_247 = value_246 + 1.0
                                                                                                value_248 = value_247
                                                                                                if math.isnan(value_248):
                                                                                                    value_248 = 0
                                                                                                elif math.isinf(value_248):
                                                                                                    value_248 = ((1 << 64) - 1) if value_248 > 0 else 0
                                                                                                else:
                                                                                                    value_248 = int(value_248)
                                                                                                value_249 = int(value_248) & ((1 << 64) - 1)
                                                                                                if value_249 < 0 or value_249 >= len(value_245.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_250 = value_245.cells[value_249].get()
                                                                                                value_251 = _Cell(value_250)
                                                                                                _stmt_stack[-1].append(value_251)
                                                                                                value_252 = local_t2p_l347_8684e3be51_186
                                                                                                value_253 = _Cell(value_252)
                                                                                                _stmt_stack[-1].append(value_253)
                                                                                                value_254 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9(state, value_241, value_243, value_251, value_253)
                                                                                                local_t2p_l344_14dfc5db96_167 = value_254
                                                                                        value_239()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        local_t2p_l348_5ae7dcd2e8_254 = 0.0
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_256 = local_t2p_l348_5ae7dcd2e8_254
                                                                                                value_257 = state.global_t2p_rt_regexp_ts_caseAliases_2179____ac7f1b23b9.get()
                                                                                                if value_257 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_258 = value_257.get()
                                                                                                value_259 = len(value_258.cells)
                                                                                                value_260 = int(value_259) & ((1 << 64) - 1)
                                                                                                value_261 = float(value_260)
                                                                                                value_262 = value_256 < value_261
                                                                                                value_263 = value_262
                                                                                                if value_262:
                                                                                                    value_264 = local_t2p_l344_14dfc5db96_167
                                                                                                    value_265 = not (value_264)
                                                                                                    value_263 = value_265
                                                                                                value_266 = value_263
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            if not value_266:
                                                                                                break
                                                                                            try:
                                                                                                def value_267():
                                                                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l343_a5205c3b57_151, local_t2p_l344_14dfc5db96_167, local_t2p_l345_3f7dd99a61_178, local_t2p_l346_6915abd1f2_182, local_t2p_l347_8684e3be51_186, local_t2p_l348_5ae7dcd2e8_254
                                                                                                    try:
                                                                                                        value_268 = state.global_t2p_rt_regexp_ts_caseAliases_2179____ac7f1b23b9.get()
                                                                                                        if value_268 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_269 = value_268.get()
                                                                                                        value_270 = local_t2p_l348_5ae7dcd2e8_254
                                                                                                        value_271 = value_270
                                                                                                        if math.isnan(value_271):
                                                                                                            value_271 = 0
                                                                                                        elif math.isinf(value_271):
                                                                                                            value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                                                                                                        else:
                                                                                                            value_271 = int(value_271)
                                                                                                        value_272 = int(value_271) & ((1 << 64) - 1)
                                                                                                        if value_272 < 0 or value_272 >= len(value_269.cells):
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_273 = value_269.cells[value_272].get()
                                                                                                        local_t2p_l349_5e2d6d5316_273 = value_273
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_275 = local_t2p_l349_5e2d6d5316_273
                                                                                                        value_276 = _Cell(value_275)
                                                                                                        _stmt_stack[-1].append(value_276)
                                                                                                        value_277 = local_t2p_l337_e2a8cb9c5b_20
                                                                                                        value_278 = _Cell(value_277)
                                                                                                        _stmt_stack[-1].append(value_278)
                                                                                                        value_279 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_276, value_278)
                                                                                                        value_280 = local_t2p_l345_3f7dd99a61_178
                                                                                                        value_281 = value_279 == value_280
                                                                                                        if value_281:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_282 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                _stmt_stack[-1].append(value_282)
                                                                                                                value_283 = _Cell(value_282)
                                                                                                                _stmt_stack[-1].append(value_283)
                                                                                                                value_284 = local_t2p_l338_73e917c1d2_22
                                                                                                                value_285 = _Cell(value_284)
                                                                                                                _stmt_stack[-1].append(value_285)
                                                                                                                value_286 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                _stmt_stack[-1].append(value_286)
                                                                                                                if value_286 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_287 = value_286.get()
                                                                                                                _stmt_stack[-1].append(value_287)
                                                                                                                value_288 = local_t2p_l338_73e917c1d2_22
                                                                                                                value_289 = value_288 + 1.0
                                                                                                                value_290 = value_289
                                                                                                                if math.isnan(value_290):
                                                                                                                    value_290 = 0
                                                                                                                elif math.isinf(value_290):
                                                                                                                    value_290 = ((1 << 64) - 1) if value_290 > 0 else 0
                                                                                                                else:
                                                                                                                    value_290 = int(value_290)
                                                                                                                value_291 = int(value_290) & ((1 << 64) - 1)
                                                                                                                if value_291 < 0 or value_291 >= len(value_287.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_292 = value_287.cells[value_291].get()
                                                                                                                value_293 = _Cell(value_292)
                                                                                                                _stmt_stack[-1].append(value_293)
                                                                                                                value_294 = local_t2p_l349_5e2d6d5316_273
                                                                                                                value_295 = _Cell(value_294)
                                                                                                                _stmt_stack[-1].append(value_295)
                                                                                                                value_296 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_inRanges_35712____a79d68a4b9(state, value_283, value_285, value_293, value_295)
                                                                                                                local_t2p_l344_14dfc5db96_167 = value_296
                                                                                                        else:
                                                                                                            pass
                                                                                                value_267()
                                                                                            except _Continue:
                                                                                                pass
                                                                                            except _Break:
                                                                                                break
                                                                                            try:
                                                                                                def value_297():
                                                                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l343_a5205c3b57_151, local_t2p_l344_14dfc5db96_167, local_t2p_l345_3f7dd99a61_178, local_t2p_l346_6915abd1f2_182, local_t2p_l347_8684e3be51_186, local_t2p_l348_5ae7dcd2e8_254
                                                                                                    try:
                                                                                                        value_298 = local_t2p_l348_5ae7dcd2e8_254
                                                                                                        value_299 = value_298 + 1.0
                                                                                                        local_t2p_l348_5ae7dcd2e8_254 = value_299
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_297()
                                                                                            except _Continue:
                                                                                                continue
                                                                                            except _Break:
                                                                                                break
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_300 = local_t2p_l344_14dfc5db96_167
                                                                            value_301 = local_t2p_l335_a902c26e78_10.get()
                                                                            _stmt_stack[-1].append(value_301)
                                                                            if value_301 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_302 = value_301.get()
                                                                            _stmt_stack[-1].append(value_302)
                                                                            value_303 = local_t2p_l338_73e917c1d2_22
                                                                            value_304 = value_303 + 2.0
                                                                            value_305 = value_304
                                                                            if math.isnan(value_305):
                                                                                value_305 = 0
                                                                            elif math.isinf(value_305):
                                                                                value_305 = ((1 << 64) - 1) if value_305 > 0 else 0
                                                                            else:
                                                                                value_305 = int(value_305)
                                                                            value_306 = int(value_305) & ((1 << 64) - 1)
                                                                            if value_306 < 0 or value_306 >= len(value_302.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_307 = value_302.cells[value_306].get()
                                                                            value_308 = value_307 == 1.0
                                                                            value_309 = value_300 != value_308
                                                                            if value_309:
                                                                                with _roots.heap.statement_context:
                                                                                    value_310 = local_t2p_l334_b526001ead_6.get()
                                                                                    value_311 = value_310 > 0.0
                                                                                    if value_311:
                                                                                        value_313 = local_t2p_l339_697156627f_24
                                                                                        value_314 = local_t2p_l329_66e44cccec_1.get()
                                                                                        _stmt_stack[-1].append(value_314)
                                                                                        value_315 = _Cell(value_314)
                                                                                        _stmt_stack[-1].append(value_315)
                                                                                        value_316 = local_t2p_l341_e05c5baa67_44
                                                                                        value_317 = _Cell(value_316)
                                                                                        _stmt_stack[-1].append(value_317)
                                                                                        value_318 = local_t2p_l337_e2a8cb9c5b_20
                                                                                        value_319 = _Cell(value_318)
                                                                                        _stmt_stack[-1].append(value_319)
                                                                                        value_320 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, value_315, value_317, value_319)
                                                                                        value_321 = value_313 + value_320
                                                                                        value_312 = value_321
                                                                                    else:
                                                                                        value_322 = local_t2p_l341_e05c5baa67_44
                                                                                        value_312 = value_322
                                                                                    local_t2p_l339_697156627f_24 = value_312
                                                                                try:
                                                                                    value_323 = local_t2p_l338_73e917c1d2_22
                                                                                    value_324 = local_t2p_l335_a902c26e78_10.get()
                                                                                    if value_324 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_325 = value_324.get()
                                                                                    value_326 = local_t2p_l338_73e917c1d2_22
                                                                                    value_327 = value_326 + 1.0
                                                                                    value_328 = value_327
                                                                                    if math.isnan(value_328):
                                                                                        value_328 = 0
                                                                                    elif math.isinf(value_328):
                                                                                        value_328 = ((1 << 64) - 1) if value_328 > 0 else 0
                                                                                    else:
                                                                                        value_328 = int(value_328)
                                                                                    value_329 = int(value_328) & ((1 << 64) - 1)
                                                                                    if value_329 < 0 or value_329 >= len(value_325.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_330 = value_325.cells[value_329].get()
                                                                                    value_331 = 2.0 * value_330
                                                                                    value_332 = 3.0 + value_331
                                                                                    value_333 = value_323 + value_332
                                                                                    local_t2p_l338_73e917c1d2_22 = value_333
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                try:
                                                                                    local_t2p_l342_b343c6b969_45 = False
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_334 = local_t2p_l340_8671252379_32
                                                                    value_335 = value_334 == 4.0
                                                                    if value_335:
                                                                        with _roots.heap.statement_context:
                                                                            value_336 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                            _stmt_stack[-1].append(value_336)
                                                                            if value_336 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_337 = value_336.get()
                                                                            _stmt_stack[-1].append(value_337)
                                                                            value_338 = (value_337._fields[2].get() if value_337._addressed & (1 << 2) else value_337._fields[2])
                                                                            _stmt_stack[-1].append(value_338)
                                                                            if value_338 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_339 = value_338.get()
                                                                            _stmt_stack[-1].append(value_339)
                                                                            value_340 = local_t2p_l338_73e917c1d2_22
                                                                            value_341 = local_t2p_l335_a902c26e78_10.get()
                                                                            _stmt_stack[-1].append(value_341)
                                                                            if value_341 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_342 = value_341.get()
                                                                            _stmt_stack[-1].append(value_342)
                                                                            value_343 = local_t2p_l338_73e917c1d2_22
                                                                            value_344 = value_343 + 2.0
                                                                            value_345 = value_344
                                                                            if math.isnan(value_345):
                                                                                value_345 = 0
                                                                            elif math.isinf(value_345):
                                                                                value_345 = ((1 << 64) - 1) if value_345 > 0 else 0
                                                                            else:
                                                                                value_345 = int(value_345)
                                                                            value_346 = int(value_345) & ((1 << 64) - 1)
                                                                            if value_346 < 0 or value_346 >= len(value_342.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_347 = value_342.cells[value_346].get()
                                                                            value_348 = value_340 + value_347
                                                                            value_349 = value_339.capacity
                                                                            try:
                                                                                value_339.cells.append(_Cell(value_348))
                                                                                value_350 = len(value_339.cells)
                                                                                value_339.capacity = value_349 if value_350 <= value_349 else max(value_350, max(1, value_349 * 2))
                                                                                if value_339.capacity != value_349:
                                                                                    value_339.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        with _roots.heap.statement_context:
                                                                            value_351 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                            _stmt_stack[-1].append(value_351)
                                                                            if value_351 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_352 = value_351.get()
                                                                            _stmt_stack[-1].append(value_352)
                                                                            value_353 = (value_352._fields[2].get() if value_352._addressed & (1 << 2) else value_352._fields[2])
                                                                            _stmt_stack[-1].append(value_353)
                                                                            if value_353 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_354 = value_353.get()
                                                                            _stmt_stack[-1].append(value_354)
                                                                            value_355 = local_t2p_l339_697156627f_24
                                                                            value_356 = value_354.capacity
                                                                            try:
                                                                                value_354.cells.append(_Cell(value_355))
                                                                                value_357 = len(value_354.cells)
                                                                                value_354.capacity = value_356 if value_357 <= value_356 else max(value_357, max(1, value_356 * 2))
                                                                                if value_354.capacity != value_356:
                                                                                    value_354.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        with _roots.heap.statement_context:
                                                                            value_358 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                            _stmt_stack[-1].append(value_358)
                                                                            if value_358 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_359 = value_358.get()
                                                                            _stmt_stack[-1].append(value_359)
                                                                            value_360 = (value_359._fields[2].get() if value_359._addressed & (1 << 2) else value_359._fields[2])
                                                                            _stmt_stack[-1].append(value_360)
                                                                            if value_360 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_361 = value_360.get()
                                                                            _stmt_stack[-1].append(value_361)
                                                                            value_362 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                            _stmt_stack[-1].append(value_362)
                                                                            if value_362 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_363 = value_362.get()
                                                                            _stmt_stack[-1].append(value_363)
                                                                            value_364 = (value_363._fields[3].get() if value_363._addressed & (1 << 3) else value_363._fields[3])
                                                                            _stmt_stack[-1].append(value_364)
                                                                            if value_364 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_365 = value_364.get()
                                                                            _stmt_stack[-1].append(value_365)
                                                                            value_366 = len(value_365.cells)
                                                                            value_367 = int(value_366) & ((1 << 64) - 1)
                                                                            value_368 = float(value_367)
                                                                            value_369 = value_361.capacity
                                                                            try:
                                                                                value_361.cells.append(_Cell(value_368))
                                                                                value_370 = len(value_361.cells)
                                                                                value_361.capacity = value_369 if value_370 <= value_369 else max(value_370, max(1, value_369 * 2))
                                                                                if value_361.capacity != value_369:
                                                                                    value_361.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                        try:
                                                                            value_371 = local_t2p_l338_73e917c1d2_22
                                                                            value_372 = local_t2p_l335_a902c26e78_10.get()
                                                                            if value_372 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_373 = value_372.get()
                                                                            value_374 = local_t2p_l338_73e917c1d2_22
                                                                            value_375 = value_374 + 1.0
                                                                            value_376 = value_375
                                                                            if math.isnan(value_376):
                                                                                value_376 = 0
                                                                            elif math.isinf(value_376):
                                                                                value_376 = ((1 << 64) - 1) if value_376 > 0 else 0
                                                                            else:
                                                                                value_376 = int(value_376)
                                                                            value_377 = int(value_376) & ((1 << 64) - 1)
                                                                            if value_377 < 0 or value_377 >= len(value_373.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_378 = value_373.cells[value_377].get()
                                                                            value_379 = value_371 + value_378
                                                                            local_t2p_l338_73e917c1d2_22 = value_379
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_380 = local_t2p_l340_8671252379_32
                                                                            value_381 = value_380 == 5.0
                                                                            if value_381:
                                                                                try:
                                                                                    value_382 = local_t2p_l338_73e917c1d2_22
                                                                                    value_383 = local_t2p_l335_a902c26e78_10.get()
                                                                                    if value_383 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_384 = value_383.get()
                                                                                    value_385 = local_t2p_l338_73e917c1d2_22
                                                                                    value_386 = value_385 + 1.0
                                                                                    value_387 = value_386
                                                                                    if math.isnan(value_387):
                                                                                        value_387 = 0
                                                                                    elif math.isinf(value_387):
                                                                                        value_387 = ((1 << 64) - 1) if value_387 > 0 else 0
                                                                                    else:
                                                                                        value_387 = int(value_387)
                                                                                    value_388 = int(value_387) & ((1 << 64) - 1)
                                                                                    if value_388 < 0 or value_388 >= len(value_384.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_389 = value_384.cells[value_388].get()
                                                                                    value_390 = value_382 + value_389
                                                                                    local_t2p_l338_73e917c1d2_22 = value_390
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    value_391 = local_t2p_l340_8671252379_32
                                                                                    value_392 = value_391 == 6.0
                                                                                    if value_392:
                                                                                        def value_393():
                                                                                            nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                            with _roots.heap.statement_context:
                                                                                                value_394 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                _stmt_stack[-1].append(value_394)
                                                                                                value_395 = _Cell(value_394)
                                                                                                _stmt_stack[-1].append(value_395)
                                                                                                value_396 = local_t2p_l335_a902c26e78_10.get()
                                                                                                _stmt_stack[-1].append(value_396)
                                                                                                if value_396 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_397 = value_396.get()
                                                                                                _stmt_stack[-1].append(value_397)
                                                                                                value_398 = local_t2p_l338_73e917c1d2_22
                                                                                                value_399 = value_398 + 1.0
                                                                                                value_400 = value_399
                                                                                                if math.isnan(value_400):
                                                                                                    value_400 = 0
                                                                                                elif math.isinf(value_400):
                                                                                                    value_400 = ((1 << 64) - 1) if value_400 > 0 else 0
                                                                                                else:
                                                                                                    value_400 = int(value_400)
                                                                                                value_401 = int(value_400) & ((1 << 64) - 1)
                                                                                                if value_401 < 0 or value_401 >= len(value_397.cells):
                                                                                                    raise PortableFault(1, None)
                                                                                                value_402 = value_397.cells[value_401].get()
                                                                                                value_403 = _Cell(value_402)
                                                                                                _stmt_stack[-1].append(value_403)
                                                                                                value_404 = local_t2p_l339_697156627f_24
                                                                                                value_405 = _Cell(value_404)
                                                                                                _stmt_stack[-1].append(value_405)
                                                                                                value_406 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, value_395, value_403, value_405)
                                                                                            try:
                                                                                                value_407 = local_t2p_l338_73e917c1d2_22
                                                                                                value_408 = value_407 + 2.0
                                                                                                local_t2p_l338_73e917c1d2_22 = value_408
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                        value_393()
                                                                                    else:
                                                                                        def value_409():
                                                                                            nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                            with _roots.heap.statement_context:
                                                                                                value_410 = local_t2p_l340_8671252379_32
                                                                                                value_411 = value_410 == 7.0
                                                                                                if value_411:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_412 = local_t2p_l339_697156627f_24
                                                                                                        value_413 = value_412 == 0.0
                                                                                                        value_414 = value_413
                                                                                                        if not value_413:
                                                                                                            value_415 = local_t2p_l335_a902c26e78_10.get()
                                                                                                            _stmt_stack[-1].append(value_415)
                                                                                                            if value_415 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_416 = value_415.get()
                                                                                                            _stmt_stack[-1].append(value_416)
                                                                                                            value_417 = local_t2p_l338_73e917c1d2_22
                                                                                                            value_418 = value_417 + 1.0
                                                                                                            value_419 = value_418
                                                                                                            if math.isnan(value_419):
                                                                                                                value_419 = 0
                                                                                                            elif math.isinf(value_419):
                                                                                                                value_419 = ((1 << 64) - 1) if value_419 > 0 else 0
                                                                                                            else:
                                                                                                                value_419 = int(value_419)
                                                                                                            value_420 = int(value_419) & ((1 << 64) - 1)
                                                                                                            if value_420 < 0 or value_420 >= len(value_416.cells):
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_421 = value_416.cells[value_420].get()
                                                                                                            value_422 = value_421 == 1.0
                                                                                                            value_423 = value_422
                                                                                                            if value_422:
                                                                                                                value_424 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                _stmt_stack[-1].append(value_424)
                                                                                                                if value_424 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_425 = value_424.get()
                                                                                                                _stmt_stack[-1].append(value_425)
                                                                                                                value_426 = local_t2p_l339_697156627f_24
                                                                                                                value_427 = value_426 - 1.0
                                                                                                                value_428 = value_427
                                                                                                                if math.isnan(value_428):
                                                                                                                    value_428 = 0
                                                                                                                elif math.isinf(value_428):
                                                                                                                    value_428 = ((1 << 64) - 1) if value_428 > 0 else 0
                                                                                                                else:
                                                                                                                    value_428 = int(value_428)
                                                                                                                value_429 = int(value_428) & ((1 << 64) - 1)
                                                                                                                if value_429 < 0 or value_429 >= len(value_425.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_430 = value_425.cells[value_429].get()
                                                                                                                value_431 = _Cell(value_430)
                                                                                                                _stmt_stack[-1].append(value_431)
                                                                                                                value_432 = unit_8464c6923070.fn_t2p_rt_regexp_ts_isLineTerminator_33912__7d8aec1ab7(state, value_431)
                                                                                                                value_423 = value_432
                                                                                                            value_414 = value_423
                                                                                                        if value_414:
                                                                                                            try:
                                                                                                                value_433 = local_t2p_l338_73e917c1d2_22
                                                                                                                value_434 = value_433 + 2.0
                                                                                                                local_t2p_l338_73e917c1d2_22 = value_434
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                        else:
                                                                                                            try:
                                                                                                                local_t2p_l342_b343c6b969_45 = False
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                else:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_435 = local_t2p_l340_8671252379_32
                                                                                                        value_436 = value_435 == 8.0
                                                                                                        if value_436:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_437 = local_t2p_l339_697156627f_24
                                                                                                                value_438 = local_t2p_l336_38fbb941ca_16
                                                                                                                value_439 = value_437 >= value_438
                                                                                                                value_440 = value_439
                                                                                                                if not value_439:
                                                                                                                    value_441 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                    _stmt_stack[-1].append(value_441)
                                                                                                                    if value_441 is None:
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_442 = value_441.get()
                                                                                                                    _stmt_stack[-1].append(value_442)
                                                                                                                    value_443 = local_t2p_l338_73e917c1d2_22
                                                                                                                    value_444 = value_443 + 1.0
                                                                                                                    value_445 = value_444
                                                                                                                    if math.isnan(value_445):
                                                                                                                        value_445 = 0
                                                                                                                    elif math.isinf(value_445):
                                                                                                                        value_445 = ((1 << 64) - 1) if value_445 > 0 else 0
                                                                                                                    else:
                                                                                                                        value_445 = int(value_445)
                                                                                                                    value_446 = int(value_445) & ((1 << 64) - 1)
                                                                                                                    if value_446 < 0 or value_446 >= len(value_442.cells):
                                                                                                                        raise PortableFault(1, None)
                                                                                                                    value_447 = value_442.cells[value_446].get()
                                                                                                                    value_448 = value_447 == 1.0
                                                                                                                    value_449 = value_448
                                                                                                                    if value_448:
                                                                                                                        value_450 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                        _stmt_stack[-1].append(value_450)
                                                                                                                        if value_450 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_451 = value_450.get()
                                                                                                                        _stmt_stack[-1].append(value_451)
                                                                                                                        value_452 = local_t2p_l339_697156627f_24
                                                                                                                        value_453 = value_452
                                                                                                                        if math.isnan(value_453):
                                                                                                                            value_453 = 0
                                                                                                                        elif math.isinf(value_453):
                                                                                                                            value_453 = ((1 << 64) - 1) if value_453 > 0 else 0
                                                                                                                        else:
                                                                                                                            value_453 = int(value_453)
                                                                                                                        value_454 = int(value_453) & ((1 << 64) - 1)
                                                                                                                        if value_454 < 0 or value_454 >= len(value_451.cells):
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_455 = value_451.cells[value_454].get()
                                                                                                                        value_456 = _Cell(value_455)
                                                                                                                        _stmt_stack[-1].append(value_456)
                                                                                                                        value_457 = unit_8464c6923070.fn_t2p_rt_regexp_ts_isLineTerminator_33912__7d8aec1ab7(state, value_456)
                                                                                                                        value_449 = value_457
                                                                                                                    value_440 = value_449
                                                                                                                if value_440:
                                                                                                                    try:
                                                                                                                        value_458 = local_t2p_l338_73e917c1d2_22
                                                                                                                        value_459 = value_458 + 2.0
                                                                                                                        local_t2p_l338_73e917c1d2_22 = value_459
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                                else:
                                                                                                                    try:
                                                                                                                        local_t2p_l342_b343c6b969_45 = False
                                                                                                                    finally:
                                                                                                                        if _stmt_heap.tables:
                                                                                                                            _stmt_heap.work += 1
                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                _stmt_heap.collect()
                                                                                                        else:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_460 = local_t2p_l340_8671252379_32
                                                                                                                value_461 = value_460 == 9.0
                                                                                                                if value_461:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_462 = local_t2p_l339_697156627f_24
                                                                                                                        value_463 = value_462 > 0.0
                                                                                                                        value_464 = value_463
                                                                                                                        if value_463:
                                                                                                                            value_465 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                            _stmt_stack[-1].append(value_465)
                                                                                                                            if value_465 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_466 = value_465.get()
                                                                                                                            _stmt_stack[-1].append(value_466)
                                                                                                                            value_467 = local_t2p_l338_73e917c1d2_22
                                                                                                                            value_468 = value_467 + 2.0
                                                                                                                            value_469 = value_468
                                                                                                                            if math.isnan(value_469):
                                                                                                                                value_469 = 0
                                                                                                                            elif math.isinf(value_469):
                                                                                                                                value_469 = ((1 << 64) - 1) if value_469 > 0 else 0
                                                                                                                            else:
                                                                                                                                value_469 = int(value_469)
                                                                                                                            value_470 = int(value_469) & ((1 << 64) - 1)
                                                                                                                            if value_470 < 0 or value_470 >= len(value_466.cells):
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_471 = value_466.cells[value_470].get()
                                                                                                                            value_472 = value_471 == 1.0
                                                                                                                            if value_472:
                                                                                                                                value_474 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                _stmt_stack[-1].append(value_474)
                                                                                                                                if value_474 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_475 = value_474.get()
                                                                                                                                _stmt_stack[-1].append(value_475)
                                                                                                                                value_476 = local_t2p_l339_697156627f_24
                                                                                                                                value_477 = value_476 - 1.0
                                                                                                                                value_478 = value_477
                                                                                                                                if math.isnan(value_478):
                                                                                                                                    value_478 = 0
                                                                                                                                elif math.isinf(value_478):
                                                                                                                                    value_478 = ((1 << 64) - 1) if value_478 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_478 = int(value_478)
                                                                                                                                value_479 = int(value_478) & ((1 << 64) - 1)
                                                                                                                                if value_479 < 0 or value_479 >= len(value_475.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_480 = value_475.cells[value_479].get()
                                                                                                                                value_481 = _Cell(value_480)
                                                                                                                                _stmt_stack[-1].append(value_481)
                                                                                                                                value_482 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_482)
                                                                                                                                value_483 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_481, value_482)
                                                                                                                                value_473 = value_483
                                                                                                                            else:
                                                                                                                                value_484 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                _stmt_stack[-1].append(value_484)
                                                                                                                                if value_484 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_485 = value_484.get()
                                                                                                                                _stmt_stack[-1].append(value_485)
                                                                                                                                value_486 = local_t2p_l339_697156627f_24
                                                                                                                                value_487 = value_486 - 1.0
                                                                                                                                value_488 = value_487
                                                                                                                                if math.isnan(value_488):
                                                                                                                                    value_488 = 0
                                                                                                                                elif math.isinf(value_488):
                                                                                                                                    value_488 = ((1 << 64) - 1) if value_488 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_488 = int(value_488)
                                                                                                                                value_489 = int(value_488) & ((1 << 64) - 1)
                                                                                                                                if value_489 < 0 or value_489 >= len(value_485.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_490 = value_485.cells[value_489].get()
                                                                                                                                value_473 = value_490
                                                                                                                            value_491 = _Cell(value_473)
                                                                                                                            _stmt_stack[-1].append(value_491)
                                                                                                                            value_492 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_isWordChar_34029____2824c6b018(state, value_491)
                                                                                                                            value_464 = value_492
                                                                                                                        local_t2p_l350_8dda48208b_492 = value_464
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_494 = local_t2p_l339_697156627f_24
                                                                                                                        value_495 = local_t2p_l336_38fbb941ca_16
                                                                                                                        value_496 = value_494 < value_495
                                                                                                                        value_497 = value_496
                                                                                                                        if value_496:
                                                                                                                            value_498 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                            _stmt_stack[-1].append(value_498)
                                                                                                                            if value_498 is None:
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_499 = value_498.get()
                                                                                                                            _stmt_stack[-1].append(value_499)
                                                                                                                            value_500 = local_t2p_l338_73e917c1d2_22
                                                                                                                            value_501 = value_500 + 2.0
                                                                                                                            value_502 = value_501
                                                                                                                            if math.isnan(value_502):
                                                                                                                                value_502 = 0
                                                                                                                            elif math.isinf(value_502):
                                                                                                                                value_502 = ((1 << 64) - 1) if value_502 > 0 else 0
                                                                                                                            else:
                                                                                                                                value_502 = int(value_502)
                                                                                                                            value_503 = int(value_502) & ((1 << 64) - 1)
                                                                                                                            if value_503 < 0 or value_503 >= len(value_499.cells):
                                                                                                                                raise PortableFault(1, None)
                                                                                                                            value_504 = value_499.cells[value_503].get()
                                                                                                                            value_505 = value_504 == 1.0
                                                                                                                            if value_505:
                                                                                                                                value_507 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                _stmt_stack[-1].append(value_507)
                                                                                                                                if value_507 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_508 = value_507.get()
                                                                                                                                _stmt_stack[-1].append(value_508)
                                                                                                                                value_509 = local_t2p_l339_697156627f_24
                                                                                                                                value_510 = value_509
                                                                                                                                if math.isnan(value_510):
                                                                                                                                    value_510 = 0
                                                                                                                                elif math.isinf(value_510):
                                                                                                                                    value_510 = ((1 << 64) - 1) if value_510 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_510 = int(value_510)
                                                                                                                                value_511 = int(value_510) & ((1 << 64) - 1)
                                                                                                                                if value_511 < 0 or value_511 >= len(value_508.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_512 = value_508.cells[value_511].get()
                                                                                                                                value_513 = _Cell(value_512)
                                                                                                                                _stmt_stack[-1].append(value_513)
                                                                                                                                value_514 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_514)
                                                                                                                                value_515 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_513, value_514)
                                                                                                                                value_506 = value_515
                                                                                                                            else:
                                                                                                                                value_516 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                _stmt_stack[-1].append(value_516)
                                                                                                                                if value_516 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_517 = value_516.get()
                                                                                                                                _stmt_stack[-1].append(value_517)
                                                                                                                                value_518 = local_t2p_l339_697156627f_24
                                                                                                                                value_519 = value_518
                                                                                                                                if math.isnan(value_519):
                                                                                                                                    value_519 = 0
                                                                                                                                elif math.isinf(value_519):
                                                                                                                                    value_519 = ((1 << 64) - 1) if value_519 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_519 = int(value_519)
                                                                                                                                value_520 = int(value_519) & ((1 << 64) - 1)
                                                                                                                                if value_520 < 0 or value_520 >= len(value_517.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_521 = value_517.cells[value_520].get()
                                                                                                                                value_506 = value_521
                                                                                                                            value_522 = _Cell(value_506)
                                                                                                                            _stmt_stack[-1].append(value_522)
                                                                                                                            value_523 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_isWordChar_34029____2824c6b018(state, value_522)
                                                                                                                            value_497 = value_523
                                                                                                                        local_t2p_l351_b2d5fd1391_523 = value_497
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_525 = local_t2p_l350_8dda48208b_492
                                                                                                                        value_526 = local_t2p_l351_b2d5fd1391_523
                                                                                                                        value_527 = value_525 != value_526
                                                                                                                        value_528 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                        _stmt_stack[-1].append(value_528)
                                                                                                                        if value_528 is None:
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_529 = value_528.get()
                                                                                                                        _stmt_stack[-1].append(value_529)
                                                                                                                        value_530 = local_t2p_l338_73e917c1d2_22
                                                                                                                        value_531 = value_530 + 1.0
                                                                                                                        value_532 = value_531
                                                                                                                        if math.isnan(value_532):
                                                                                                                            value_532 = 0
                                                                                                                        elif math.isinf(value_532):
                                                                                                                            value_532 = ((1 << 64) - 1) if value_532 > 0 else 0
                                                                                                                        else:
                                                                                                                            value_532 = int(value_532)
                                                                                                                        value_533 = int(value_532) & ((1 << 64) - 1)
                                                                                                                        if value_533 < 0 or value_533 >= len(value_529.cells):
                                                                                                                            raise PortableFault(1, None)
                                                                                                                        value_534 = value_529.cells[value_533].get()
                                                                                                                        value_535 = value_534 == 1.0
                                                                                                                        value_536 = value_527 != value_535
                                                                                                                        if value_536:
                                                                                                                            try:
                                                                                                                                value_537 = local_t2p_l338_73e917c1d2_22
                                                                                                                                value_538 = value_537 + 3.0
                                                                                                                                local_t2p_l338_73e917c1d2_22 = value_538
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                        else:
                                                                                                                            try:
                                                                                                                                local_t2p_l342_b343c6b969_45 = False
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                else:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_539 = local_t2p_l340_8671252379_32
                                                                                                                        value_540 = value_539 == 10.0
                                                                                                                        value_541 = value_540
                                                                                                                        if not value_540:
                                                                                                                            value_542 = local_t2p_l340_8671252379_32
                                                                                                                            value_543 = value_542 == 18.0
                                                                                                                            value_541 = value_543
                                                                                                                        if value_541:
                                                                                                                            try:
                                                                                                                                value_544 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                if value_544 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_545 = value_544.get()
                                                                                                                                value_546 = (value_545._fields[0].get() if value_545._addressed & (1 << 0) else value_545._fields[0])
                                                                                                                                if value_546 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_547 = value_546.get()
                                                                                                                                value_548 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                if value_548 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_549 = value_548.get()
                                                                                                                                value_550 = local_t2p_l338_73e917c1d2_22
                                                                                                                                value_551 = value_550 + 1.0
                                                                                                                                value_552 = value_551
                                                                                                                                if math.isnan(value_552):
                                                                                                                                    value_552 = 0
                                                                                                                                elif math.isinf(value_552):
                                                                                                                                    value_552 = ((1 << 64) - 1) if value_552 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_552 = int(value_552)
                                                                                                                                value_553 = int(value_552) & ((1 << 64) - 1)
                                                                                                                                if value_553 < 0 or value_553 >= len(value_549.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_554 = value_549.cells[value_553].get()
                                                                                                                                value_555 = value_554 * 2.0
                                                                                                                                value_556 = value_555
                                                                                                                                if math.isnan(value_556):
                                                                                                                                    value_556 = 0
                                                                                                                                elif math.isinf(value_556):
                                                                                                                                    value_556 = ((1 << 64) - 1) if value_556 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_556 = int(value_556)
                                                                                                                                value_557 = int(value_556) & ((1 << 64) - 1)
                                                                                                                                if value_557 < 0 or value_557 >= len(value_547.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_558 = value_547.cells[value_557].get()
                                                                                                                                local_t2p_l352_a99d0414e6_558 = value_558
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                            try:
                                                                                                                                value_560 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                if value_560 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_561 = value_560.get()
                                                                                                                                value_562 = (value_561._fields[0].get() if value_561._addressed & (1 << 0) else value_561._fields[0])
                                                                                                                                if value_562 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_563 = value_562.get()
                                                                                                                                value_564 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                if value_564 is None:
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_565 = value_564.get()
                                                                                                                                value_566 = local_t2p_l338_73e917c1d2_22
                                                                                                                                value_567 = value_566 + 1.0
                                                                                                                                value_568 = value_567
                                                                                                                                if math.isnan(value_568):
                                                                                                                                    value_568 = 0
                                                                                                                                elif math.isinf(value_568):
                                                                                                                                    value_568 = ((1 << 64) - 1) if value_568 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_568 = int(value_568)
                                                                                                                                value_569 = int(value_568) & ((1 << 64) - 1)
                                                                                                                                if value_569 < 0 or value_569 >= len(value_565.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_570 = value_565.cells[value_569].get()
                                                                                                                                value_571 = value_570 * 2.0
                                                                                                                                value_572 = value_571 + 1.0
                                                                                                                                value_573 = value_572
                                                                                                                                if math.isnan(value_573):
                                                                                                                                    value_573 = 0
                                                                                                                                elif math.isinf(value_573):
                                                                                                                                    value_573 = ((1 << 64) - 1) if value_573 > 0 else 0
                                                                                                                                else:
                                                                                                                                    value_573 = int(value_573)
                                                                                                                                value_574 = int(value_573) & ((1 << 64) - 1)
                                                                                                                                if value_574 < 0 or value_574 >= len(value_563.cells):
                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                value_575 = value_563.cells[value_574].get()
                                                                                                                                local_t2p_l353_e7ab0aad91_575 = value_575
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_577 = local_t2p_l352_a99d0414e6_558
                                                                                                                                value_578 = value_577 < 0.0
                                                                                                                                value_579 = value_578
                                                                                                                                if not value_578:
                                                                                                                                    value_580 = local_t2p_l353_e7ab0aad91_575
                                                                                                                                    value_581 = value_580 < 0.0
                                                                                                                                    value_579 = value_581
                                                                                                                                if value_579:
                                                                                                                                    def value_582():
                                                                                                                                        nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l352_a99d0414e6_558, local_t2p_l353_e7ab0aad91_575
                                                                                                                                        try:
                                                                                                                                            value_583 = local_t2p_l338_73e917c1d2_22
                                                                                                                                            value_584 = value_583 + 2.0
                                                                                                                                            local_t2p_l338_73e917c1d2_22 = value_584
                                                                                                                                        finally:
                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                    value_582()
                                                                                                                                else:
                                                                                                                                    def value_585():
                                                                                                                                        nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l352_a99d0414e6_558, local_t2p_l353_e7ab0aad91_575
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_586 = local_t2p_l334_b526001ead_6.get()
                                                                                                                                            value_587 = value_586 > 0.0
                                                                                                                                            if value_587:
                                                                                                                                                value_589 = local_t2p_l339_697156627f_24
                                                                                                                                                value_590 = local_t2p_l353_e7ab0aad91_575
                                                                                                                                                value_591 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                value_592 = value_590 - value_591
                                                                                                                                                value_593 = value_589 + value_592
                                                                                                                                                value_588 = value_593
                                                                                                                                            else:
                                                                                                                                                value_594 = local_t2p_l339_697156627f_24
                                                                                                                                                value_588 = value_594
                                                                                                                                            value_595 = local_t2p_l336_38fbb941ca_16
                                                                                                                                            value_596 = value_588 > value_595
                                                                                                                                            value_597 = value_596
                                                                                                                                            if not value_596:
                                                                                                                                                value_598 = local_t2p_l334_b526001ead_6.get()
                                                                                                                                                value_599 = value_598 < 0.0
                                                                                                                                                value_600 = value_599
                                                                                                                                                if value_599:
                                                                                                                                                    value_601 = local_t2p_l339_697156627f_24
                                                                                                                                                    value_602 = local_t2p_l353_e7ab0aad91_575
                                                                                                                                                    value_603 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                    value_604 = value_602 - value_603
                                                                                                                                                    value_605 = value_601 - value_604
                                                                                                                                                    value_606 = value_605 < 0.0
                                                                                                                                                    value_600 = value_606
                                                                                                                                                value_597 = value_600
                                                                                                                                            if value_597:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                            else:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l354_3cc7795cc5_606 = True
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    value_608 = local_t2p_l334_b526001ead_6.get()
                                                                                                                                                    value_609 = value_608 > 0.0
                                                                                                                                                    if value_609:
                                                                                                                                                        value_611 = local_t2p_l339_697156627f_24
                                                                                                                                                        value_610 = value_611
                                                                                                                                                    else:
                                                                                                                                                        value_612 = local_t2p_l339_697156627f_24
                                                                                                                                                        value_613 = local_t2p_l353_e7ab0aad91_575
                                                                                                                                                        value_614 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                        value_615 = value_613 - value_614
                                                                                                                                                        value_616 = value_612 - value_615
                                                                                                                                                        value_610 = value_616
                                                                                                                                                    local_t2p_l355_f589554cb5_616 = value_610
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l356_bd67c8ae33_617 = 0.0
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    while True:
                                                                                                                                                        try:
                                                                                                                                                            value_619 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                            value_620 = local_t2p_l353_e7ab0aad91_575
                                                                                                                                                            value_621 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                            value_622 = value_620 - value_621
                                                                                                                                                            value_623 = value_619 < value_622
                                                                                                                                                            value_624 = value_623
                                                                                                                                                            if value_623:
                                                                                                                                                                value_625 = local_t2p_l354_3cc7795cc5_606
                                                                                                                                                                value_624 = value_625
                                                                                                                                                            value_626 = value_624
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        if not value_626:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_627 = local_t2p_l340_8671252379_32
                                                                                                                                                                value_628 = value_627 == 18.0
                                                                                                                                                                value_629 = value_628
                                                                                                                                                                if value_628:
                                                                                                                                                                    value_630 = local_t2p_l337_e2a8cb9c5b_20
                                                                                                                                                                    value_629 = value_630
                                                                                                                                                                if value_629:
                                                                                                                                                                    value_632 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_632)
                                                                                                                                                                    value_633 = _Cell(value_632)
                                                                                                                                                                    _stmt_stack[-1].append(value_633)
                                                                                                                                                                    value_634 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                                    value_635 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                                    value_636 = value_634 + value_635
                                                                                                                                                                    value_637 = _Cell(value_636)
                                                                                                                                                                    _stmt_stack[-1].append(value_637)
                                                                                                                                                                    value_638 = _Cell(True)
                                                                                                                                                                    _stmt_stack[-1].append(value_638)
                                                                                                                                                                    value_639 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, value_633, value_637, value_638)
                                                                                                                                                                    value_631 = value_639
                                                                                                                                                                else:
                                                                                                                                                                    value_640 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_640)
                                                                                                                                                                    if value_640 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_641 = value_640.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_641)
                                                                                                                                                                    value_642 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                                    value_643 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                                    value_644 = value_642 + value_643
                                                                                                                                                                    value_645 = value_644
                                                                                                                                                                    if math.isnan(value_645):
                                                                                                                                                                        value_645 = 0
                                                                                                                                                                    elif math.isinf(value_645):
                                                                                                                                                                        value_645 = ((1 << 64) - 1) if value_645 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_645 = int(value_645)
                                                                                                                                                                    value_646 = int(value_645) & ((1 << 64) - 1)
                                                                                                                                                                    if value_646 < 0 or value_646 >= len(value_641.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_647 = value_641.cells[value_646].get()
                                                                                                                                                                    value_631 = value_647
                                                                                                                                                                local_t2p_l357_942e417ea2_647 = value_631
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_649 = local_t2p_l340_8671252379_32
                                                                                                                                                                value_650 = value_649 == 18.0
                                                                                                                                                                value_651 = value_650
                                                                                                                                                                if value_650:
                                                                                                                                                                    value_652 = local_t2p_l337_e2a8cb9c5b_20
                                                                                                                                                                    value_651 = value_652
                                                                                                                                                                if value_651:
                                                                                                                                                                    value_654 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_654)
                                                                                                                                                                    value_655 = _Cell(value_654)
                                                                                                                                                                    _stmt_stack[-1].append(value_655)
                                                                                                                                                                    value_656 = local_t2p_l355_f589554cb5_616
                                                                                                                                                                    value_657 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                                    value_658 = value_656 + value_657
                                                                                                                                                                    value_659 = _Cell(value_658)
                                                                                                                                                                    _stmt_stack[-1].append(value_659)
                                                                                                                                                                    value_660 = _Cell(True)
                                                                                                                                                                    _stmt_stack[-1].append(value_660)
                                                                                                                                                                    value_661 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_charAt_34919____f622439dee(state, value_655, value_659, value_660)
                                                                                                                                                                    value_653 = value_661
                                                                                                                                                                else:
                                                                                                                                                                    value_662 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_662)
                                                                                                                                                                    if value_662 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_663 = value_662.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_663)
                                                                                                                                                                    value_664 = local_t2p_l355_f589554cb5_616
                                                                                                                                                                    value_665 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                                    value_666 = value_664 + value_665
                                                                                                                                                                    value_667 = value_666
                                                                                                                                                                    if math.isnan(value_667):
                                                                                                                                                                        value_667 = 0
                                                                                                                                                                    elif math.isinf(value_667):
                                                                                                                                                                        value_667 = ((1 << 64) - 1) if value_667 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_667 = int(value_667)
                                                                                                                                                                    value_668 = int(value_667) & ((1 << 64) - 1)
                                                                                                                                                                    if value_668 < 0 or value_668 >= len(value_663.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_669 = value_663.cells[value_668].get()
                                                                                                                                                                    value_653 = value_669
                                                                                                                                                                local_t2p_l358_0a0b7adb78_669 = value_653
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_671 = local_t2p_l357_942e417ea2_647
                                                                                                                                                                value_672 = local_t2p_l358_0a0b7adb78_669
                                                                                                                                                                value_673 = value_671 != value_672
                                                                                                                                                                value_674 = value_673
                                                                                                                                                                if value_673:
                                                                                                                                                                    value_675 = local_t2p_l340_8671252379_32
                                                                                                                                                                    value_676 = value_675 == 10.0
                                                                                                                                                                    value_677 = value_676
                                                                                                                                                                    if not value_676:
                                                                                                                                                                        value_678 = local_t2p_l357_942e417ea2_647
                                                                                                                                                                        value_679 = _Cell(value_678)
                                                                                                                                                                        _stmt_stack[-1].append(value_679)
                                                                                                                                                                        value_680 = local_t2p_l337_e2a8cb9c5b_20
                                                                                                                                                                        value_681 = _Cell(value_680)
                                                                                                                                                                        _stmt_stack[-1].append(value_681)
                                                                                                                                                                        value_682 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_679, value_681)
                                                                                                                                                                        value_683 = local_t2p_l358_0a0b7adb78_669
                                                                                                                                                                        value_684 = _Cell(value_683)
                                                                                                                                                                        _stmt_stack[-1].append(value_684)
                                                                                                                                                                        value_685 = local_t2p_l337_e2a8cb9c5b_20
                                                                                                                                                                        value_686 = _Cell(value_685)
                                                                                                                                                                        _stmt_stack[-1].append(value_686)
                                                                                                                                                                        value_687 = unit_8464c6923070.fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, value_684, value_686)
                                                                                                                                                                        value_688 = value_682 != value_687
                                                                                                                                                                        value_677 = value_688
                                                                                                                                                                    value_674 = value_677
                                                                                                                                                                if value_674:
                                                                                                                                                                    try:
                                                                                                                                                                        local_t2p_l354_3cc7795cc5_606 = False
                                                                                                                                                                    finally:
                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                else:
                                                                                                                                                                    pass
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_689 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                                value_690 = local_t2p_l340_8671252379_32
                                                                                                                                                                value_691 = value_690 == 18.0
                                                                                                                                                                value_692 = value_691
                                                                                                                                                                if value_691:
                                                                                                                                                                    value_693 = local_t2p_l337_e2a8cb9c5b_20
                                                                                                                                                                    value_692 = value_693
                                                                                                                                                                if value_692:
                                                                                                                                                                    value_695 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_695)
                                                                                                                                                                    value_696 = _Cell(value_695)
                                                                                                                                                                    _stmt_stack[-1].append(value_696)
                                                                                                                                                                    value_697 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                                    value_698 = local_t2p_l356_bd67c8ae33_617
                                                                                                                                                                    value_699 = value_697 + value_698
                                                                                                                                                                    value_700 = _Cell(value_699)
                                                                                                                                                                    _stmt_stack[-1].append(value_700)
                                                                                                                                                                    value_701 = _Cell(True)
                                                                                                                                                                    _stmt_stack[-1].append(value_701)
                                                                                                                                                                    value_702 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_widthAt_35499____70f307863f(state, value_696, value_700, value_701)
                                                                                                                                                                    value_694 = value_702
                                                                                                                                                                else:
                                                                                                                                                                    value_694 = 1.0
                                                                                                                                                                value_703 = value_689 + value_694
                                                                                                                                                                local_t2p_l356_bd67c8ae33_617 = value_703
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
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    value_704 = local_t2p_l354_3cc7795cc5_606
                                                                                                                                                    if value_704:
                                                                                                                                                        try:
                                                                                                                                                            value_705 = local_t2p_l339_697156627f_24
                                                                                                                                                            value_706 = local_t2p_l334_b526001ead_6.get()
                                                                                                                                                            value_707 = local_t2p_l353_e7ab0aad91_575
                                                                                                                                                            value_708 = local_t2p_l352_a99d0414e6_558
                                                                                                                                                            value_709 = value_707 - value_708
                                                                                                                                                            value_710 = value_706 * value_709
                                                                                                                                                            value_711 = value_705 + value_710
                                                                                                                                                            local_t2p_l339_697156627f_24 = value_711
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        try:
                                                                                                                                                            value_712 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                            value_713 = value_712 + 2.0
                                                                                                                                                            local_t2p_l338_73e917c1d2_22 = value_713
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                    else:
                                                                                                                                                        try:
                                                                                                                                                            local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                    value_585()
                                                                                                                        else:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_714 = local_t2p_l340_8671252379_32
                                                                                                                                value_715 = value_714 == 11.0
                                                                                                                                value_716 = value_715
                                                                                                                                if not value_715:
                                                                                                                                    value_717 = local_t2p_l340_8671252379_32
                                                                                                                                    value_718 = value_717 == 15.0
                                                                                                                                    value_716 = value_718
                                                                                                                                if value_716:
                                                                                                                                    def value_719():
                                                                                                                                        nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_720 = _Vector([], 0)
                                                                                                                                                                local_t2p_l359_4d42653e51_720 = _roots.bind(_Cell(value_720))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_722 = _roots.keep(local_t2p_l359_4d42653e51_720)
                                                                                                                                                            value_723 = value_722
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_724 = _Vector([], 0)
                                                                                                                                                                local_t2p_l360_0fb3d2e78f_724 = _roots.bind(_Cell(value_724))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_726 = _roots.keep(local_t2p_l360_0fb3d2e78f_724)
                                                                                                                                                            value_727 = value_726
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_728 = _Vector([], 0)
                                                                                                                                                                local_t2p_l361_5f6d7b4964_728 = _roots.bind(_Cell(value_728))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_730 = _roots.keep(local_t2p_l361_5f6d7b4964_728)
                                                                                                                                                            value_731 = value_730
                                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                                            try:
                                                                                                                                                                value_732 = _Vector([], 0)
                                                                                                                                                                local_t2p_l362_879b73cb89_732 = _roots.bind(_Cell(value_732))
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            value_734 = _roots.keep(local_t2p_l362_879b73cb89_732)
                                                                                                                                                            value_735 = value_734
                                                                                                                                                        value_736 = _roots.keep(unit_ba81cffc06f1.Type_t2p_rt_regexp_ts_Run_36113____7d4ec2a97b(value_723, value_727, value_731, value_735))
                                                                                                                                                        local_t2p_l363_609a962c3d_736 = _roots.bind(_Cell(value_736))
                                                                                                                                                    value_738 = _roots.keep(local_t2p_l363_609a962c3d_736)
                                                                                                                                                    value_739 = value_738
                                                                                                                                                local_t2p_l364_986e6144f4_739 = _roots.bind(_Cell(value_739))
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l365_dc11485d25_740 = 0.0
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    while True:
                                                                                                                                                        try:
                                                                                                                                                            value_742 = local_t2p_l365_dc11485d25_740
                                                                                                                                                            value_743 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                            if value_743 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_744 = value_743.get()
                                                                                                                                                            value_745 = (value_744._fields[0].get() if value_744._addressed & (1 << 0) else value_744._fields[0])
                                                                                                                                                            if value_745 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_746 = value_745.get()
                                                                                                                                                            value_747 = len(value_746.cells)
                                                                                                                                                            value_748 = int(value_747) & ((1 << 64) - 1)
                                                                                                                                                            value_749 = float(value_748)
                                                                                                                                                            value_750 = value_742 < value_749
                                                                                                                                                            value_751 = value_750
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        if not value_751:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_752 = local_t2p_l364_986e6144f4_739.get()
                                                                                                                                                                _stmt_stack[-1].append(value_752)
                                                                                                                                                                if value_752 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_753 = value_752.get()
                                                                                                                                                                _stmt_stack[-1].append(value_753)
                                                                                                                                                                value_754 = (value_753._fields[0].get() if value_753._addressed & (1 << 0) else value_753._fields[0])
                                                                                                                                                                _stmt_stack[-1].append(value_754)
                                                                                                                                                                if value_754 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_755 = value_754.get()
                                                                                                                                                                _stmt_stack[-1].append(value_755)
                                                                                                                                                                value_756 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                _stmt_stack[-1].append(value_756)
                                                                                                                                                                if value_756 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_757 = value_756.get()
                                                                                                                                                                _stmt_stack[-1].append(value_757)
                                                                                                                                                                value_758 = (value_757._fields[0].get() if value_757._addressed & (1 << 0) else value_757._fields[0])
                                                                                                                                                                _stmt_stack[-1].append(value_758)
                                                                                                                                                                if value_758 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_759 = value_758.get()
                                                                                                                                                                _stmt_stack[-1].append(value_759)
                                                                                                                                                                value_760 = local_t2p_l365_dc11485d25_740
                                                                                                                                                                value_761 = value_760
                                                                                                                                                                if math.isnan(value_761):
                                                                                                                                                                    value_761 = 0
                                                                                                                                                                elif math.isinf(value_761):
                                                                                                                                                                    value_761 = ((1 << 64) - 1) if value_761 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_761 = int(value_761)
                                                                                                                                                                value_762 = int(value_761) & ((1 << 64) - 1)
                                                                                                                                                                if value_762 < 0 or value_762 >= len(value_759.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_763 = value_759.cells[value_762].get()
                                                                                                                                                                value_764 = value_755.capacity
                                                                                                                                                                try:
                                                                                                                                                                    value_755.cells.append(_Cell(value_763))
                                                                                                                                                                    value_765 = len(value_755.cells)
                                                                                                                                                                    value_755.capacity = value_764 if value_765 <= value_764 else max(value_765, max(1, value_764 * 2))
                                                                                                                                                                    if value_755.capacity != value_764:
                                                                                                                                                                        value_755.owner = object()
                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                        except _Continue:
                                                                                                                                                            pass
                                                                                                                                                        except _Break:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            try:
                                                                                                                                                                value_766 = local_t2p_l365_dc11485d25_740
                                                                                                                                                                value_767 = value_766 + 1.0
                                                                                                                                                                local_t2p_l365_dc11485d25_740 = value_767
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                        except _Continue:
                                                                                                                                                            continue
                                                                                                                                                        except _Break:
                                                                                                                                                            break
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                try:
                                                                                                                                                    local_t2p_l366_a68c10f84e_767 = 0.0
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    while True:
                                                                                                                                                        try:
                                                                                                                                                            value_769 = local_t2p_l366_a68c10f84e_767
                                                                                                                                                            value_770 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                            if value_770 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_771 = value_770.get()
                                                                                                                                                            value_772 = (value_771._fields[1].get() if value_771._addressed & (1 << 1) else value_771._fields[1])
                                                                                                                                                            if value_772 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_773 = value_772.get()
                                                                                                                                                            value_774 = len(value_773.cells)
                                                                                                                                                            value_775 = int(value_774) & ((1 << 64) - 1)
                                                                                                                                                            value_776 = float(value_775)
                                                                                                                                                            value_777 = value_769 < value_776
                                                                                                                                                            value_778 = value_777
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                        if not value_778:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                value_779 = local_t2p_l364_986e6144f4_739.get()
                                                                                                                                                                _stmt_stack[-1].append(value_779)
                                                                                                                                                                if value_779 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_780 = value_779.get()
                                                                                                                                                                _stmt_stack[-1].append(value_780)
                                                                                                                                                                value_781 = (value_780._fields[1].get() if value_780._addressed & (1 << 1) else value_780._fields[1])
                                                                                                                                                                _stmt_stack[-1].append(value_781)
                                                                                                                                                                if value_781 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_782 = value_781.get()
                                                                                                                                                                _stmt_stack[-1].append(value_782)
                                                                                                                                                                value_783 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                _stmt_stack[-1].append(value_783)
                                                                                                                                                                if value_783 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_784 = value_783.get()
                                                                                                                                                                _stmt_stack[-1].append(value_784)
                                                                                                                                                                value_785 = (value_784._fields[1].get() if value_784._addressed & (1 << 1) else value_784._fields[1])
                                                                                                                                                                _stmt_stack[-1].append(value_785)
                                                                                                                                                                if value_785 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_786 = value_785.get()
                                                                                                                                                                _stmt_stack[-1].append(value_786)
                                                                                                                                                                value_787 = local_t2p_l366_a68c10f84e_767
                                                                                                                                                                value_788 = value_787
                                                                                                                                                                if math.isnan(value_788):
                                                                                                                                                                    value_788 = 0
                                                                                                                                                                elif math.isinf(value_788):
                                                                                                                                                                    value_788 = ((1 << 64) - 1) if value_788 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_788 = int(value_788)
                                                                                                                                                                value_789 = int(value_788) & ((1 << 64) - 1)
                                                                                                                                                                if value_789 < 0 or value_789 >= len(value_786.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_790 = value_786.cells[value_789].get()
                                                                                                                                                                value_791 = value_782.capacity
                                                                                                                                                                try:
                                                                                                                                                                    value_782.cells.append(_Cell(value_790))
                                                                                                                                                                    value_792 = len(value_782.cells)
                                                                                                                                                                    value_782.capacity = value_791 if value_792 <= value_791 else max(value_792, max(1, value_791 * 2))
                                                                                                                                                                    if value_782.capacity != value_791:
                                                                                                                                                                        value_782.owner = object()
                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                        except _Continue:
                                                                                                                                                            pass
                                                                                                                                                        except _Break:
                                                                                                                                                            break
                                                                                                                                                        try:
                                                                                                                                                            try:
                                                                                                                                                                value_793 = local_t2p_l366_a68c10f84e_767
                                                                                                                                                                value_794 = value_793 + 1.0
                                                                                                                                                                local_t2p_l366_a68c10f84e_767 = value_794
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
                                                                                                                                                local_t2p_l367_14d9630820_794 = False
                                                                                                                                            finally:
                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                value_796 = local_t2p_l328_670452ffce_0.get()
                                                                                                                                                _stmt_stack[-1].append(value_796)
                                                                                                                                                value_797 = _Cell(value_796)
                                                                                                                                                _stmt_stack[-1].append(value_797)
                                                                                                                                                value_798 = local_t2p_l329_66e44cccec_1.get()
                                                                                                                                                _stmt_stack[-1].append(value_798)
                                                                                                                                                value_799 = _Cell(value_798)
                                                                                                                                                _stmt_stack[-1].append(value_799)
                                                                                                                                                value_800 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                value_801 = value_800 + 3.0
                                                                                                                                                value_802 = _Cell(value_801)
                                                                                                                                                _stmt_stack[-1].append(value_802)
                                                                                                                                                value_803 = local_t2p_l339_697156627f_24
                                                                                                                                                value_804 = _Cell(value_803)
                                                                                                                                                _stmt_stack[-1].append(value_804)
                                                                                                                                                value_805 = local_t2p_l364_986e6144f4_739.get()
                                                                                                                                                _stmt_stack[-1].append(value_805)
                                                                                                                                                value_806 = _Cell(value_805)
                                                                                                                                                _stmt_stack[-1].append(value_806)
                                                                                                                                                value_807 = -(1.0)
                                                                                                                                                value_808 = _Cell(value_807)
                                                                                                                                                _stmt_stack[-1].append(value_808)
                                                                                                                                                value_809 = local_t2p_l340_8671252379_32
                                                                                                                                                value_810 = value_809 == 11.0
                                                                                                                                                if value_810:
                                                                                                                                                    value_811 = 1.0
                                                                                                                                                else:
                                                                                                                                                    value_812 = -(1.0)
                                                                                                                                                    value_811 = value_812
                                                                                                                                                value_813 = _Cell(value_811)
                                                                                                                                                _stmt_stack[-1].append(value_813)
                                                                                                                                                value_814 = fn_t2p_rt_regexp_ts_execute_36670____c1eb388e0d(state, value_797, value_799, value_802, value_804, value_806, value_808, value_813)
                                                                                                                                                value_815 = value_814 >= 0.0
                                                                                                                                                local_t2p_l367_14d9630820_794 = value_815
                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                value_816 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                _stmt_stack[-1].append(value_816)
                                                                                                                                                if value_816 is None:
                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                value_817 = value_816.get()
                                                                                                                                                _stmt_stack[-1].append(value_817)
                                                                                                                                                value_818 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                value_819 = value_818 + 1.0
                                                                                                                                                value_820 = value_819
                                                                                                                                                if math.isnan(value_820):
                                                                                                                                                    value_820 = 0
                                                                                                                                                elif math.isinf(value_820):
                                                                                                                                                    value_820 = ((1 << 64) - 1) if value_820 > 0 else 0
                                                                                                                                                else:
                                                                                                                                                    value_820 = int(value_820)
                                                                                                                                                value_821 = int(value_820) & ((1 << 64) - 1)
                                                                                                                                                if value_821 < 0 or value_821 >= len(value_817.cells):
                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                value_822 = value_817.cells[value_821].get()
                                                                                                                                                value_823 = value_822 == 1.0
                                                                                                                                                if value_823:
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_824 = local_t2p_l367_14d9630820_794
                                                                                                                                                        if value_824:
                                                                                                                                                            try:
                                                                                                                                                                local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                        else:
                                                                                                                                                            try:
                                                                                                                                                                value_825 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                value_826 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                if value_826 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_827 = value_826.get()
                                                                                                                                                                value_828 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                value_829 = value_828 + 2.0
                                                                                                                                                                value_830 = value_829
                                                                                                                                                                if math.isnan(value_830):
                                                                                                                                                                    value_830 = 0
                                                                                                                                                                elif math.isinf(value_830):
                                                                                                                                                                    value_830 = ((1 << 64) - 1) if value_830 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_830 = int(value_830)
                                                                                                                                                                value_831 = int(value_830) & ((1 << 64) - 1)
                                                                                                                                                                if value_831 < 0 or value_831 >= len(value_827.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_832 = value_827.cells[value_831].get()
                                                                                                                                                                value_833 = 3.0 + value_832
                                                                                                                                                                value_834 = value_825 + value_833
                                                                                                                                                                local_t2p_l338_73e917c1d2_22 = value_834
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                else:
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_835 = local_t2p_l367_14d9630820_794
                                                                                                                                                        if value_835:
                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                try:
                                                                                                                                                                    local_t2p_l368_362cc58a57_835 = 0.0
                                                                                                                                                                finally:
                                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    while True:
                                                                                                                                                                        try:
                                                                                                                                                                            value_837 = local_t2p_l368_362cc58a57_835
                                                                                                                                                                            value_838 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                            if value_838 is None:
                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                            value_839 = value_838.get()
                                                                                                                                                                            value_840 = (value_839._fields[0].get() if value_839._addressed & (1 << 0) else value_839._fields[0])
                                                                                                                                                                            if value_840 is None:
                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                            value_841 = value_840.get()
                                                                                                                                                                            value_842 = len(value_841.cells)
                                                                                                                                                                            value_843 = int(value_842) & ((1 << 64) - 1)
                                                                                                                                                                            value_844 = float(value_843)
                                                                                                                                                                            value_845 = value_837 < value_844
                                                                                                                                                                            value_846 = value_845
                                                                                                                                                                        finally:
                                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                                        if not value_846:
                                                                                                                                                                            break
                                                                                                                                                                        try:
                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                value_847 = local_t2p_l364_986e6144f4_739.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_847)
                                                                                                                                                                                if value_847 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_848 = value_847.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_848)
                                                                                                                                                                                value_849 = (value_848._fields[0].get() if value_848._addressed & (1 << 0) else value_848._fields[0])
                                                                                                                                                                                _stmt_stack[-1].append(value_849)
                                                                                                                                                                                if value_849 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_850 = value_849.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_850)
                                                                                                                                                                                value_851 = local_t2p_l368_362cc58a57_835
                                                                                                                                                                                value_852 = value_851
                                                                                                                                                                                if math.isnan(value_852):
                                                                                                                                                                                    value_852 = 0
                                                                                                                                                                                elif math.isinf(value_852):
                                                                                                                                                                                    value_852 = ((1 << 64) - 1) if value_852 > 0 else 0
                                                                                                                                                                                else:
                                                                                                                                                                                    value_852 = int(value_852)
                                                                                                                                                                                value_853 = int(value_852) & ((1 << 64) - 1)
                                                                                                                                                                                if value_853 < 0 or value_853 >= len(value_850.cells):
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_854 = value_850.cells[value_853].get()
                                                                                                                                                                                value_855 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_855)
                                                                                                                                                                                if value_855 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_856 = value_855.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_856)
                                                                                                                                                                                value_857 = (value_856._fields[0].get() if value_856._addressed & (1 << 0) else value_856._fields[0])
                                                                                                                                                                                _stmt_stack[-1].append(value_857)
                                                                                                                                                                                if value_857 is None:
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_858 = value_857.get()
                                                                                                                                                                                _stmt_stack[-1].append(value_858)
                                                                                                                                                                                value_859 = local_t2p_l368_362cc58a57_835
                                                                                                                                                                                value_860 = value_859
                                                                                                                                                                                if math.isnan(value_860):
                                                                                                                                                                                    value_860 = 0
                                                                                                                                                                                elif math.isinf(value_860):
                                                                                                                                                                                    value_860 = ((1 << 64) - 1) if value_860 > 0 else 0
                                                                                                                                                                                else:
                                                                                                                                                                                    value_860 = int(value_860)
                                                                                                                                                                                value_861 = int(value_860) & ((1 << 64) - 1)
                                                                                                                                                                                if value_861 < 0 or value_861 >= len(value_858.cells):
                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                value_862 = value_858.cells[value_861].get()
                                                                                                                                                                                value_863 = value_854 != value_862
                                                                                                                                                                                if value_863:
                                                                                                                                                                                    def value_864():
                                                                                                                                                                                        nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l367_14d9630820_794, local_t2p_l368_362cc58a57_835
                                                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                                                            value_865 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_865)
                                                                                                                                                                                            value_866 = _Cell(value_865)
                                                                                                                                                                                            _stmt_stack[-1].append(value_866)
                                                                                                                                                                                            value_867 = local_t2p_l368_362cc58a57_835
                                                                                                                                                                                            value_868 = _Cell(value_867)
                                                                                                                                                                                            _stmt_stack[-1].append(value_868)
                                                                                                                                                                                            value_869 = local_t2p_l364_986e6144f4_739.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_869)
                                                                                                                                                                                            if value_869 is None:
                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                            value_870 = value_869.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_870)
                                                                                                                                                                                            value_871 = (value_870._fields[0].get() if value_870._addressed & (1 << 0) else value_870._fields[0])
                                                                                                                                                                                            _stmt_stack[-1].append(value_871)
                                                                                                                                                                                            if value_871 is None:
                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                            value_872 = value_871.get()
                                                                                                                                                                                            _stmt_stack[-1].append(value_872)
                                                                                                                                                                                            value_873 = local_t2p_l368_362cc58a57_835
                                                                                                                                                                                            value_874 = value_873
                                                                                                                                                                                            if math.isnan(value_874):
                                                                                                                                                                                                value_874 = 0
                                                                                                                                                                                            elif math.isinf(value_874):
                                                                                                                                                                                                value_874 = ((1 << 64) - 1) if value_874 > 0 else 0
                                                                                                                                                                                            else:
                                                                                                                                                                                                value_874 = int(value_874)
                                                                                                                                                                                            value_875 = int(value_874) & ((1 << 64) - 1)
                                                                                                                                                                                            if value_875 < 0 or value_875 >= len(value_872.cells):
                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                            value_876 = value_872.cells[value_875].get()
                                                                                                                                                                                            value_877 = _Cell(value_876)
                                                                                                                                                                                            _stmt_stack[-1].append(value_877)
                                                                                                                                                                                            value_878 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, value_866, value_868, value_877)
                                                                                                                                                                                    value_864()
                                                                                                                                                                                else:
                                                                                                                                                                                    pass
                                                                                                                                                                        except _Continue:
                                                                                                                                                                            pass
                                                                                                                                                                        except _Break:
                                                                                                                                                                            break
                                                                                                                                                                        try:
                                                                                                                                                                            try:
                                                                                                                                                                                value_879 = local_t2p_l368_362cc58a57_835
                                                                                                                                                                                value_880 = value_879 + 1.0
                                                                                                                                                                                local_t2p_l368_362cc58a57_835 = value_880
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
                                                                                                                                                                value_881 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                value_882 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                if value_882 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_883 = value_882.get()
                                                                                                                                                                value_884 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                value_885 = value_884 + 2.0
                                                                                                                                                                value_886 = value_885
                                                                                                                                                                if math.isnan(value_886):
                                                                                                                                                                    value_886 = 0
                                                                                                                                                                elif math.isinf(value_886):
                                                                                                                                                                    value_886 = ((1 << 64) - 1) if value_886 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_886 = int(value_886)
                                                                                                                                                                value_887 = int(value_886) & ((1 << 64) - 1)
                                                                                                                                                                if value_887 < 0 or value_887 >= len(value_883.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_888 = value_883.cells[value_887].get()
                                                                                                                                                                value_889 = 3.0 + value_888
                                                                                                                                                                value_890 = value_881 + value_889
                                                                                                                                                                local_t2p_l338_73e917c1d2_22 = value_890
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                        else:
                                                                                                                                                            try:
                                                                                                                                                                local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                    value_719()
                                                                                                                                else:
                                                                                                                                    def value_891():
                                                                                                                                        nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_892 = local_t2p_l340_8671252379_32
                                                                                                                                            value_893 = value_892 == 12.0
                                                                                                                                            if value_893:
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    try:
                                                                                                                                                        value_894 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                        if value_894 is None:
                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                        value_895 = value_894.get()
                                                                                                                                                        value_896 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                        value_897 = value_896 + 1.0
                                                                                                                                                        value_898 = value_897
                                                                                                                                                        if math.isnan(value_898):
                                                                                                                                                            value_898 = 0
                                                                                                                                                        elif math.isinf(value_898):
                                                                                                                                                            value_898 = ((1 << 64) - 1) if value_898 > 0 else 0
                                                                                                                                                        else:
                                                                                                                                                            value_898 = int(value_898)
                                                                                                                                                        value_899 = int(value_898) & ((1 << 64) - 1)
                                                                                                                                                        if value_899 < 0 or value_899 >= len(value_895.cells):
                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                        value_900 = value_895.cells[value_899].get()
                                                                                                                                                        local_t2p_l369_94f30f14f9_900 = value_900
                                                                                                                                                    finally:
                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        while True:
                                                                                                                                                            try:
                                                                                                                                                                value_902 = local_t2p_l369_94f30f14f9_900
                                                                                                                                                                value_903 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                if value_903 is None:
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_904 = value_903.get()
                                                                                                                                                                value_905 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                value_906 = value_905 + 2.0
                                                                                                                                                                value_907 = value_906
                                                                                                                                                                if math.isnan(value_907):
                                                                                                                                                                    value_907 = 0
                                                                                                                                                                elif math.isinf(value_907):
                                                                                                                                                                    value_907 = ((1 << 64) - 1) if value_907 > 0 else 0
                                                                                                                                                                else:
                                                                                                                                                                    value_907 = int(value_907)
                                                                                                                                                                value_908 = int(value_907) & ((1 << 64) - 1)
                                                                                                                                                                if value_908 < 0 or value_908 >= len(value_904.cells):
                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                value_909 = value_904.cells[value_908].get()
                                                                                                                                                                value_910 = value_902 < value_909
                                                                                                                                                                value_911 = value_910
                                                                                                                                                            finally:
                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                            if not value_911:
                                                                                                                                                                break
                                                                                                                                                            try:
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    value_912 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_912)
                                                                                                                                                                    value_913 = _Cell(value_912)
                                                                                                                                                                    _stmt_stack[-1].append(value_913)
                                                                                                                                                                    value_914 = local_t2p_l369_94f30f14f9_900
                                                                                                                                                                    value_915 = _Cell(value_914)
                                                                                                                                                                    _stmt_stack[-1].append(value_915)
                                                                                                                                                                    value_916 = -(1.0)
                                                                                                                                                                    value_917 = _Cell(value_916)
                                                                                                                                                                    _stmt_stack[-1].append(value_917)
                                                                                                                                                                    value_918 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, value_913, value_915, value_917)
                                                                                                                                                            except _Continue:
                                                                                                                                                                pass
                                                                                                                                                            except _Break:
                                                                                                                                                                break
                                                                                                                                                            try:
                                                                                                                                                                try:
                                                                                                                                                                    value_919 = local_t2p_l369_94f30f14f9_900
                                                                                                                                                                    value_920 = value_919 + 1.0
                                                                                                                                                                    local_t2p_l369_94f30f14f9_900 = value_920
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
                                                                                                                                                    value_921 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                    value_922 = value_921 + 3.0
                                                                                                                                                    local_t2p_l338_73e917c1d2_22 = value_922
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                            else:
                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                    value_923 = local_t2p_l340_8671252379_32
                                                                                                                                                    value_924 = value_923 == 13.0
                                                                                                                                                    if value_924:
                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                            value_925 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                            _stmt_stack[-1].append(value_925)
                                                                                                                                                            value_926 = _Cell(value_925)
                                                                                                                                                            _stmt_stack[-1].append(value_926)
                                                                                                                                                            value_927 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                            _stmt_stack[-1].append(value_927)
                                                                                                                                                            if value_927 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_928 = value_927.get()
                                                                                                                                                            _stmt_stack[-1].append(value_928)
                                                                                                                                                            value_929 = (value_928._fields[0].get() if value_928._addressed & (1 << 0) else value_928._fields[0])
                                                                                                                                                            _stmt_stack[-1].append(value_929)
                                                                                                                                                            if value_929 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_930 = value_929.get()
                                                                                                                                                            _stmt_stack[-1].append(value_930)
                                                                                                                                                            value_931 = len(value_930.cells)
                                                                                                                                                            value_932 = int(value_931) & ((1 << 64) - 1)
                                                                                                                                                            value_933 = float(value_932)
                                                                                                                                                            value_934 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                            _stmt_stack[-1].append(value_934)
                                                                                                                                                            if value_934 is None:
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_935 = value_934.get()
                                                                                                                                                            _stmt_stack[-1].append(value_935)
                                                                                                                                                            value_936 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                            value_937 = value_936 + 1.0
                                                                                                                                                            value_938 = value_937
                                                                                                                                                            if math.isnan(value_938):
                                                                                                                                                                value_938 = 0
                                                                                                                                                            elif math.isinf(value_938):
                                                                                                                                                                value_938 = ((1 << 64) - 1) if value_938 > 0 else 0
                                                                                                                                                            else:
                                                                                                                                                                value_938 = int(value_938)
                                                                                                                                                            value_939 = int(value_938) & ((1 << 64) - 1)
                                                                                                                                                            if value_939 < 0 or value_939 >= len(value_935.cells):
                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                            value_940 = value_935.cells[value_939].get()
                                                                                                                                                            value_941 = value_933 + value_940
                                                                                                                                                            value_942 = _Cell(value_941)
                                                                                                                                                            _stmt_stack[-1].append(value_942)
                                                                                                                                                            value_943 = local_t2p_l339_697156627f_24
                                                                                                                                                            value_944 = _Cell(value_943)
                                                                                                                                                            _stmt_stack[-1].append(value_944)
                                                                                                                                                            value_945 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, value_926, value_942, value_944)
                                                                                                                                                        try:
                                                                                                                                                            value_946 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                            value_947 = value_946 + 2.0
                                                                                                                                                            local_t2p_l338_73e917c1d2_22 = value_947
                                                                                                                                                        finally:
                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                    else:
                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                            value_948 = local_t2p_l340_8671252379_32
                                                                                                                                                            value_949 = value_948 == 14.0
                                                                                                                                                            if value_949:
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    value_950 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_950)
                                                                                                                                                                    if value_950 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_951 = value_950.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_951)
                                                                                                                                                                    value_952 = (value_951._fields[1].get() if value_951._addressed & (1 << 1) else value_951._fields[1])
                                                                                                                                                                    _stmt_stack[-1].append(value_952)
                                                                                                                                                                    if value_952 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_953 = value_952.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_953)
                                                                                                                                                                    value_954 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_954)
                                                                                                                                                                    if value_954 is None:
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_955 = value_954.get()
                                                                                                                                                                    _stmt_stack[-1].append(value_955)
                                                                                                                                                                    value_956 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                    value_957 = value_956 + 1.0
                                                                                                                                                                    value_958 = value_957
                                                                                                                                                                    if math.isnan(value_958):
                                                                                                                                                                        value_958 = 0
                                                                                                                                                                    elif math.isinf(value_958):
                                                                                                                                                                        value_958 = ((1 << 64) - 1) if value_958 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_958 = int(value_958)
                                                                                                                                                                    value_959 = int(value_958) & ((1 << 64) - 1)
                                                                                                                                                                    if value_959 < 0 or value_959 >= len(value_955.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_960 = value_955.cells[value_959].get()
                                                                                                                                                                    value_961 = value_960
                                                                                                                                                                    if math.isnan(value_961):
                                                                                                                                                                        value_961 = 0
                                                                                                                                                                    elif math.isinf(value_961):
                                                                                                                                                                        value_961 = ((1 << 64) - 1) if value_961 > 0 else 0
                                                                                                                                                                    else:
                                                                                                                                                                        value_961 = int(value_961)
                                                                                                                                                                    value_962 = int(value_961) & ((1 << 64) - 1)
                                                                                                                                                                    if value_962 < 0 or value_962 >= len(value_953.cells):
                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                    value_963 = value_953.cells[value_962].get()
                                                                                                                                                                    value_964 = local_t2p_l339_697156627f_24
                                                                                                                                                                    value_965 = value_963 == value_964
                                                                                                                                                                    if value_965:
                                                                                                                                                                        try:
                                                                                                                                                                            local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                                        finally:
                                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                                    else:
                                                                                                                                                                        try:
                                                                                                                                                                            value_966 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                            value_967 = value_966 + 2.0
                                                                                                                                                                            local_t2p_l338_73e917c1d2_22 = value_967
                                                                                                                                                                        finally:
                                                                                                                                                                            if _stmt_heap.tables:
                                                                                                                                                                                _stmt_heap.work += 1
                                                                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                    _stmt_heap.collect()
                                                                                                                                                            else:
                                                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                                                    value_968 = local_t2p_l340_8671252379_32
                                                                                                                                                                    value_969 = value_968 == 16.0
                                                                                                                                                                    if value_969:
                                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                                            value_970 = local_t2p_l339_697156627f_24
                                                                                                                                                                            value_971 = local_t2p_l333_c4a0bbdee7_5.get()
                                                                                                                                                                            value_972 = value_970 == value_971
                                                                                                                                                                            if value_972:
                                                                                                                                                                                def value_973():
                                                                                                                                                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                                                                                                                    try:
                                                                                                                                                                                        value_974 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                        value_975 = value_974 + 1.0
                                                                                                                                                                                        local_t2p_l338_73e917c1d2_22 = value_975
                                                                                                                                                                                    finally:
                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_973()
                                                                                                                                                                            else:
                                                                                                                                                                                def value_976():
                                                                                                                                                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                                                                                                                    try:
                                                                                                                                                                                        local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                                                    finally:
                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_976()
                                                                                                                                                                    else:
                                                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                                                            value_977 = local_t2p_l340_8671252379_32
                                                                                                                                                                            value_978 = value_977 == 19.0
                                                                                                                                                                            if value_978:
                                                                                                                                                                                def value_979():
                                                                                                                                                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                        value_980 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_980)
                                                                                                                                                                                        value_981 = _Cell(value_980)
                                                                                                                                                                                        _stmt_stack[-1].append(value_981)
                                                                                                                                                                                        value_982 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_982)
                                                                                                                                                                                        if value_982 is None:
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_983 = value_982.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_983)
                                                                                                                                                                                        value_984 = (value_983._fields[0].get() if value_983._addressed & (1 << 0) else value_983._fields[0])
                                                                                                                                                                                        _stmt_stack[-1].append(value_984)
                                                                                                                                                                                        if value_984 is None:
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_985 = value_984.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_985)
                                                                                                                                                                                        value_986 = len(value_985.cells)
                                                                                                                                                                                        value_987 = int(value_986) & ((1 << 64) - 1)
                                                                                                                                                                                        value_988 = float(value_987)
                                                                                                                                                                                        value_989 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_989)
                                                                                                                                                                                        if value_989 is None:
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_990 = value_989.get()
                                                                                                                                                                                        _stmt_stack[-1].append(value_990)
                                                                                                                                                                                        value_991 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                        value_992 = value_991 + 1.0
                                                                                                                                                                                        value_993 = value_992
                                                                                                                                                                                        if math.isnan(value_993):
                                                                                                                                                                                            value_993 = 0
                                                                                                                                                                                        elif math.isinf(value_993):
                                                                                                                                                                                            value_993 = ((1 << 64) - 1) if value_993 > 0 else 0
                                                                                                                                                                                        else:
                                                                                                                                                                                            value_993 = int(value_993)
                                                                                                                                                                                        value_994 = int(value_993) & ((1 << 64) - 1)
                                                                                                                                                                                        if value_994 < 0 or value_994 >= len(value_990.cells):
                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                        value_995 = value_990.cells[value_994].get()
                                                                                                                                                                                        value_996 = value_988 + value_995
                                                                                                                                                                                        value_997 = _Cell(value_996)
                                                                                                                                                                                        _stmt_stack[-1].append(value_997)
                                                                                                                                                                                        value_998 = _Cell(0.0)
                                                                                                                                                                                        _stmt_stack[-1].append(value_998)
                                                                                                                                                                                        value_999 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, value_981, value_997, value_998)
                                                                                                                                                                                    try:
                                                                                                                                                                                        value_1000 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                        value_1001 = value_1000 + 2.0
                                                                                                                                                                                        local_t2p_l338_73e917c1d2_22 = value_1001
                                                                                                                                                                                    finally:
                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_979()
                                                                                                                                                                            else:
                                                                                                                                                                                def value_1002():
                                                                                                                                                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                        value_1003 = local_t2p_l340_8671252379_32
                                                                                                                                                                                        value_1004 = value_1003 == 20.0
                                                                                                                                                                                        if value_1004:
                                                                                                                                                                                            try:
                                                                                                                                                                                                value_1005 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                if value_1005 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1006 = value_1005.get()
                                                                                                                                                                                                value_1007 = (value_1006._fields[1].get() if value_1006._addressed & (1 << 1) else value_1006._fields[1])
                                                                                                                                                                                                if value_1007 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1008 = value_1007.get()
                                                                                                                                                                                                value_1009 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                if value_1009 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1010 = value_1009.get()
                                                                                                                                                                                                value_1011 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                value_1012 = value_1011 + 1.0
                                                                                                                                                                                                value_1013 = value_1012
                                                                                                                                                                                                if math.isnan(value_1013):
                                                                                                                                                                                                    value_1013 = 0
                                                                                                                                                                                                elif math.isinf(value_1013):
                                                                                                                                                                                                    value_1013 = ((1 << 64) - 1) if value_1013 > 0 else 0
                                                                                                                                                                                                else:
                                                                                                                                                                                                    value_1013 = int(value_1013)
                                                                                                                                                                                                value_1014 = int(value_1013) & ((1 << 64) - 1)
                                                                                                                                                                                                if value_1014 < 0 or value_1014 >= len(value_1010.cells):
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1015 = value_1010.cells[value_1014].get()
                                                                                                                                                                                                value_1016 = value_1015
                                                                                                                                                                                                if math.isnan(value_1016):
                                                                                                                                                                                                    value_1016 = 0
                                                                                                                                                                                                elif math.isinf(value_1016):
                                                                                                                                                                                                    value_1016 = ((1 << 64) - 1) if value_1016 > 0 else 0
                                                                                                                                                                                                else:
                                                                                                                                                                                                    value_1016 = int(value_1016)
                                                                                                                                                                                                value_1017 = int(value_1016) & ((1 << 64) - 1)
                                                                                                                                                                                                if value_1017 < 0 or value_1017 >= len(value_1008.cells):
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1018 = value_1008.cells[value_1017].get()
                                                                                                                                                                                                local_t2p_l370_2b87c65c33_1018 = value_1018
                                                                                                                                                                                            finally:
                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                value_1020 = local_t2p_l370_2b87c65c33_1018
                                                                                                                                                                                                value_1021 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                _stmt_stack[-1].append(value_1021)
                                                                                                                                                                                                if value_1021 is None:
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1022 = value_1021.get()
                                                                                                                                                                                                _stmt_stack[-1].append(value_1022)
                                                                                                                                                                                                value_1023 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                value_1024 = value_1023 + 2.0
                                                                                                                                                                                                value_1025 = value_1024
                                                                                                                                                                                                if math.isnan(value_1025):
                                                                                                                                                                                                    value_1025 = 0
                                                                                                                                                                                                elif math.isinf(value_1025):
                                                                                                                                                                                                    value_1025 = ((1 << 64) - 1) if value_1025 > 0 else 0
                                                                                                                                                                                                else:
                                                                                                                                                                                                    value_1025 = int(value_1025)
                                                                                                                                                                                                value_1026 = int(value_1025) & ((1 << 64) - 1)
                                                                                                                                                                                                if value_1026 < 0 or value_1026 >= len(value_1022.cells):
                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                value_1027 = value_1022.cells[value_1026].get()
                                                                                                                                                                                                value_1028 = value_1020 < value_1027
                                                                                                                                                                                                if value_1028:
                                                                                                                                                                                                    try:
                                                                                                                                                                                                        value_1029 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                        value_1030 = value_1029 + 6.0
                                                                                                                                                                                                        local_t2p_l338_73e917c1d2_22 = value_1030
                                                                                                                                                                                                    finally:
                                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                                else:
                                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                                        value_1031 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_1031)
                                                                                                                                                                                                        if value_1031 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1032 = value_1031.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_1032)
                                                                                                                                                                                                        value_1033 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                        value_1034 = value_1033 + 3.0
                                                                                                                                                                                                        value_1035 = value_1034
                                                                                                                                                                                                        if math.isnan(value_1035):
                                                                                                                                                                                                            value_1035 = 0
                                                                                                                                                                                                        elif math.isinf(value_1035):
                                                                                                                                                                                                            value_1035 = ((1 << 64) - 1) if value_1035 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1035 = int(value_1035)
                                                                                                                                                                                                        value_1036 = int(value_1035) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1036 < 0 or value_1036 >= len(value_1032.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1037 = value_1032.cells[value_1036].get()
                                                                                                                                                                                                        value_1038 = value_1037 >= 0.0
                                                                                                                                                                                                        value_1039 = value_1038
                                                                                                                                                                                                        if value_1038:
                                                                                                                                                                                                            value_1040 = local_t2p_l370_2b87c65c33_1018
                                                                                                                                                                                                            value_1041 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1041)
                                                                                                                                                                                                            if value_1041 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1042 = value_1041.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1042)
                                                                                                                                                                                                            value_1043 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                            value_1044 = value_1043 + 3.0
                                                                                                                                                                                                            value_1045 = value_1044
                                                                                                                                                                                                            if math.isnan(value_1045):
                                                                                                                                                                                                                value_1045 = 0
                                                                                                                                                                                                            elif math.isinf(value_1045):
                                                                                                                                                                                                                value_1045 = ((1 << 64) - 1) if value_1045 > 0 else 0
                                                                                                                                                                                                            else:
                                                                                                                                                                                                                value_1045 = int(value_1045)
                                                                                                                                                                                                            value_1046 = int(value_1045) & ((1 << 64) - 1)
                                                                                                                                                                                                            if value_1046 < 0 or value_1046 >= len(value_1042.cells):
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1047 = value_1042.cells[value_1046].get()
                                                                                                                                                                                                            value_1048 = value_1040 >= value_1047
                                                                                                                                                                                                            value_1039 = value_1048
                                                                                                                                                                                                        if value_1039:
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                value_1049 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1050 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                                if value_1050 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1051 = value_1050.get()
                                                                                                                                                                                                                value_1052 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1053 = value_1052 + 5.0
                                                                                                                                                                                                                value_1054 = value_1053
                                                                                                                                                                                                                if math.isnan(value_1054):
                                                                                                                                                                                                                    value_1054 = 0
                                                                                                                                                                                                                elif math.isinf(value_1054):
                                                                                                                                                                                                                    value_1054 = ((1 << 64) - 1) if value_1054 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1054 = int(value_1054)
                                                                                                                                                                                                                value_1055 = int(value_1054) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_1055 < 0 or value_1055 >= len(value_1051.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1056 = value_1051.cells[value_1055].get()
                                                                                                                                                                                                                value_1057 = value_1049 + value_1056
                                                                                                                                                                                                                local_t2p_l338_73e917c1d2_22 = value_1057
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                value_1058 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                                if value_1058 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1059 = value_1058.get()
                                                                                                                                                                                                                value_1060 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1061 = value_1060 + 4.0
                                                                                                                                                                                                                value_1062 = value_1061
                                                                                                                                                                                                                if math.isnan(value_1062):
                                                                                                                                                                                                                    value_1062 = 0
                                                                                                                                                                                                                elif math.isinf(value_1062):
                                                                                                                                                                                                                    value_1062 = ((1 << 64) - 1) if value_1062 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1062 = int(value_1062)
                                                                                                                                                                                                                value_1063 = int(value_1062) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_1063 < 0 or value_1063 >= len(value_1059.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1064 = value_1059.cells[value_1063].get()
                                                                                                                                                                                                                value_1065 = value_1064 == 1.0
                                                                                                                                                                                                                local_t2p_l371_6ecd3c440e_1065 = value_1065
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1067 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1067)
                                                                                                                                                                                                                if value_1067 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1068 = value_1067.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1068)
                                                                                                                                                                                                                value_1069 = (value_1068._fields[2].get() if value_1068._addressed & (1 << 2) else value_1068._fields[2])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1069)
                                                                                                                                                                                                                if value_1069 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1070 = value_1069.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1070)
                                                                                                                                                                                                                value_1071 = local_t2p_l371_6ecd3c440e_1065
                                                                                                                                                                                                                if value_1071:
                                                                                                                                                                                                                    value_1073 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                    value_1074 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_1074)
                                                                                                                                                                                                                    if value_1074 is None:
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_1075 = value_1074.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_1075)
                                                                                                                                                                                                                    value_1076 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                    value_1077 = value_1076 + 5.0
                                                                                                                                                                                                                    value_1078 = value_1077
                                                                                                                                                                                                                    if math.isnan(value_1078):
                                                                                                                                                                                                                        value_1078 = 0
                                                                                                                                                                                                                    elif math.isinf(value_1078):
                                                                                                                                                                                                                        value_1078 = ((1 << 64) - 1) if value_1078 > 0 else 0
                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                        value_1078 = int(value_1078)
                                                                                                                                                                                                                    value_1079 = int(value_1078) & ((1 << 64) - 1)
                                                                                                                                                                                                                    if value_1079 < 0 or value_1079 >= len(value_1075.cells):
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_1080 = value_1075.cells[value_1079].get()
                                                                                                                                                                                                                    value_1081 = value_1073 + value_1080
                                                                                                                                                                                                                    value_1072 = value_1081
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1082 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                    value_1083 = value_1082 + 6.0
                                                                                                                                                                                                                    value_1072 = value_1083
                                                                                                                                                                                                                value_1084 = value_1070.capacity
                                                                                                                                                                                                                try:
                                                                                                                                                                                                                    value_1070.cells.append(_Cell(value_1072))
                                                                                                                                                                                                                    value_1085 = len(value_1070.cells)
                                                                                                                                                                                                                    value_1070.capacity = value_1084 if value_1085 <= value_1084 else max(value_1085, max(1, value_1084 * 2))
                                                                                                                                                                                                                    if value_1070.capacity != value_1084:
                                                                                                                                                                                                                        value_1070.owner = object()
                                                                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1086 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1086)
                                                                                                                                                                                                                if value_1086 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1087 = value_1086.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1087)
                                                                                                                                                                                                                value_1088 = (value_1087._fields[2].get() if value_1087._addressed & (1 << 2) else value_1087._fields[2])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1088)
                                                                                                                                                                                                                if value_1088 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1089 = value_1088.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1089)
                                                                                                                                                                                                                value_1090 = local_t2p_l339_697156627f_24
                                                                                                                                                                                                                value_1091 = value_1089.capacity
                                                                                                                                                                                                                try:
                                                                                                                                                                                                                    value_1089.cells.append(_Cell(value_1090))
                                                                                                                                                                                                                    value_1092 = len(value_1089.cells)
                                                                                                                                                                                                                    value_1089.capacity = value_1091 if value_1092 <= value_1091 else max(value_1092, max(1, value_1091 * 2))
                                                                                                                                                                                                                    if value_1089.capacity != value_1091:
                                                                                                                                                                                                                        value_1089.owner = object()
                                                                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1093 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1093)
                                                                                                                                                                                                                if value_1093 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1094 = value_1093.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1094)
                                                                                                                                                                                                                value_1095 = (value_1094._fields[2].get() if value_1094._addressed & (1 << 2) else value_1094._fields[2])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1095)
                                                                                                                                                                                                                if value_1095 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1096 = value_1095.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1096)
                                                                                                                                                                                                                value_1097 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1097)
                                                                                                                                                                                                                if value_1097 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1098 = value_1097.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1098)
                                                                                                                                                                                                                value_1099 = (value_1098._fields[3].get() if value_1098._addressed & (1 << 3) else value_1098._fields[3])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1099)
                                                                                                                                                                                                                if value_1099 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1100 = value_1099.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1100)
                                                                                                                                                                                                                value_1101 = len(value_1100.cells)
                                                                                                                                                                                                                value_1102 = int(value_1101) & ((1 << 64) - 1)
                                                                                                                                                                                                                value_1103 = float(value_1102)
                                                                                                                                                                                                                value_1104 = value_1096.capacity
                                                                                                                                                                                                                try:
                                                                                                                                                                                                                    value_1096.cells.append(_Cell(value_1103))
                                                                                                                                                                                                                    value_1105 = len(value_1096.cells)
                                                                                                                                                                                                                    value_1096.capacity = value_1104 if value_1105 <= value_1104 else max(value_1105, max(1, value_1104 * 2))
                                                                                                                                                                                                                    if value_1096.capacity != value_1104:
                                                                                                                                                                                                                        value_1096.owner = object()
                                                                                                                                                                                                                except (MemoryError, OverflowError):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1106 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1107 = local_t2p_l371_6ecd3c440e_1065
                                                                                                                                                                                                                if value_1107:
                                                                                                                                                                                                                    value_1108 = 6.0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1109 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_1109)
                                                                                                                                                                                                                    if value_1109 is None:
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_1110 = value_1109.get()
                                                                                                                                                                                                                    _stmt_stack[-1].append(value_1110)
                                                                                                                                                                                                                    value_1111 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                    value_1112 = value_1111 + 5.0
                                                                                                                                                                                                                    value_1113 = value_1112
                                                                                                                                                                                                                    if math.isnan(value_1113):
                                                                                                                                                                                                                        value_1113 = 0
                                                                                                                                                                                                                    elif math.isinf(value_1113):
                                                                                                                                                                                                                        value_1113 = ((1 << 64) - 1) if value_1113 > 0 else 0
                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                        value_1113 = int(value_1113)
                                                                                                                                                                                                                    value_1114 = int(value_1113) & ((1 << 64) - 1)
                                                                                                                                                                                                                    if value_1114 < 0 or value_1114 >= len(value_1110.cells):
                                                                                                                                                                                                                        raise PortableFault(1, None)
                                                                                                                                                                                                                    value_1115 = value_1110.cells[value_1114].get()
                                                                                                                                                                                                                    value_1108 = value_1115
                                                                                                                                                                                                                value_1116 = value_1106 + value_1108
                                                                                                                                                                                                                local_t2p_l338_73e917c1d2_22 = value_1116
                                                                                                                                                                                        else:
                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                value_1117 = local_t2p_l340_8671252379_32
                                                                                                                                                                                                value_1118 = value_1117 == 21.0
                                                                                                                                                                                                if value_1118:
                                                                                                                                                                                                    try:
                                                                                                                                                                                                        value_1119 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                        if value_1119 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1120 = value_1119.get()
                                                                                                                                                                                                        value_1121 = (value_1120._fields[1].get() if value_1120._addressed & (1 << 1) else value_1120._fields[1])
                                                                                                                                                                                                        if value_1121 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1122 = value_1121.get()
                                                                                                                                                                                                        value_1123 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                        if value_1123 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1124 = value_1123.get()
                                                                                                                                                                                                        value_1125 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                        value_1126 = value_1125 + 1.0
                                                                                                                                                                                                        value_1127 = value_1126
                                                                                                                                                                                                        if math.isnan(value_1127):
                                                                                                                                                                                                            value_1127 = 0
                                                                                                                                                                                                        elif math.isinf(value_1127):
                                                                                                                                                                                                            value_1127 = ((1 << 64) - 1) if value_1127 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1127 = int(value_1127)
                                                                                                                                                                                                        value_1128 = int(value_1127) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1128 < 0 or value_1128 >= len(value_1124.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1129 = value_1124.cells[value_1128].get()
                                                                                                                                                                                                        value_1130 = value_1129
                                                                                                                                                                                                        if math.isnan(value_1130):
                                                                                                                                                                                                            value_1130 = 0
                                                                                                                                                                                                        elif math.isinf(value_1130):
                                                                                                                                                                                                            value_1130 = ((1 << 64) - 1) if value_1130 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1130 = int(value_1130)
                                                                                                                                                                                                        value_1131 = int(value_1130) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1131 < 0 or value_1131 >= len(value_1122.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1132 = value_1122.cells[value_1131].get()
                                                                                                                                                                                                        local_t2p_l372_e9c71ca793_1132 = value_1132
                                                                                                                                                                                                    finally:
                                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                                                                        value_1134 = local_t2p_l372_e9c71ca793_1132
                                                                                                                                                                                                        value_1135 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_1135)
                                                                                                                                                                                                        if value_1135 is None:
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1136 = value_1135.get()
                                                                                                                                                                                                        _stmt_stack[-1].append(value_1136)
                                                                                                                                                                                                        value_1137 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                        value_1138 = value_1137 + 2.0
                                                                                                                                                                                                        value_1139 = value_1138
                                                                                                                                                                                                        if math.isnan(value_1139):
                                                                                                                                                                                                            value_1139 = 0
                                                                                                                                                                                                        elif math.isinf(value_1139):
                                                                                                                                                                                                            value_1139 = ((1 << 64) - 1) if value_1139 > 0 else 0
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            value_1139 = int(value_1139)
                                                                                                                                                                                                        value_1140 = int(value_1139) & ((1 << 64) - 1)
                                                                                                                                                                                                        if value_1140 < 0 or value_1140 >= len(value_1136.cells):
                                                                                                                                                                                                            raise PortableFault(1, None)
                                                                                                                                                                                                        value_1141 = value_1136.cells[value_1140].get()
                                                                                                                                                                                                        value_1142 = value_1134 >= value_1141
                                                                                                                                                                                                        value_1143 = value_1142
                                                                                                                                                                                                        if value_1142:
                                                                                                                                                                                                            value_1144 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1144)
                                                                                                                                                                                                            if value_1144 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1145 = value_1144.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1145)
                                                                                                                                                                                                            value_1146 = (value_1145._fields[1].get() if value_1145._addressed & (1 << 1) else value_1145._fields[1])
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1146)
                                                                                                                                                                                                            if value_1146 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1147 = value_1146.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1147)
                                                                                                                                                                                                            value_1148 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1148)
                                                                                                                                                                                                            if value_1148 is None:
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1149 = value_1148.get()
                                                                                                                                                                                                            _stmt_stack[-1].append(value_1149)
                                                                                                                                                                                                            value_1150 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                            value_1151 = value_1150 + 3.0
                                                                                                                                                                                                            value_1152 = value_1151
                                                                                                                                                                                                            if math.isnan(value_1152):
                                                                                                                                                                                                                value_1152 = 0
                                                                                                                                                                                                            elif math.isinf(value_1152):
                                                                                                                                                                                                                value_1152 = ((1 << 64) - 1) if value_1152 > 0 else 0
                                                                                                                                                                                                            else:
                                                                                                                                                                                                                value_1152 = int(value_1152)
                                                                                                                                                                                                            value_1153 = int(value_1152) & ((1 << 64) - 1)
                                                                                                                                                                                                            if value_1153 < 0 or value_1153 >= len(value_1149.cells):
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1154 = value_1149.cells[value_1153].get()
                                                                                                                                                                                                            value_1155 = value_1154
                                                                                                                                                                                                            if math.isnan(value_1155):
                                                                                                                                                                                                                value_1155 = 0
                                                                                                                                                                                                            elif math.isinf(value_1155):
                                                                                                                                                                                                                value_1155 = ((1 << 64) - 1) if value_1155 > 0 else 0
                                                                                                                                                                                                            else:
                                                                                                                                                                                                                value_1155 = int(value_1155)
                                                                                                                                                                                                            value_1156 = int(value_1155) & ((1 << 64) - 1)
                                                                                                                                                                                                            if value_1156 < 0 or value_1156 >= len(value_1147.cells):
                                                                                                                                                                                                                raise PortableFault(1, None)
                                                                                                                                                                                                            value_1157 = value_1147.cells[value_1156].get()
                                                                                                                                                                                                            value_1158 = local_t2p_l339_697156627f_24
                                                                                                                                                                                                            value_1159 = value_1157 == value_1158
                                                                                                                                                                                                            value_1143 = value_1159
                                                                                                                                                                                                        if value_1143:
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                        else:
                                                                                                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                                                                                                value_1160 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1160)
                                                                                                                                                                                                                value_1161 = _Cell(value_1160)
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1161)
                                                                                                                                                                                                                value_1162 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1162)
                                                                                                                                                                                                                if value_1162 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1163 = value_1162.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1163)
                                                                                                                                                                                                                value_1164 = (value_1163._fields[0].get() if value_1163._addressed & (1 << 0) else value_1163._fields[0])
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1164)
                                                                                                                                                                                                                if value_1164 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1165 = value_1164.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1165)
                                                                                                                                                                                                                value_1166 = len(value_1165.cells)
                                                                                                                                                                                                                value_1167 = int(value_1166) & ((1 << 64) - 1)
                                                                                                                                                                                                                value_1168 = float(value_1167)
                                                                                                                                                                                                                value_1169 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1169)
                                                                                                                                                                                                                if value_1169 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1170 = value_1169.get()
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1170)
                                                                                                                                                                                                                value_1171 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1172 = value_1171 + 1.0
                                                                                                                                                                                                                value_1173 = value_1172
                                                                                                                                                                                                                if math.isnan(value_1173):
                                                                                                                                                                                                                    value_1173 = 0
                                                                                                                                                                                                                elif math.isinf(value_1173):
                                                                                                                                                                                                                    value_1173 = ((1 << 64) - 1) if value_1173 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1173 = int(value_1173)
                                                                                                                                                                                                                value_1174 = int(value_1173) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_1174 < 0 or value_1174 >= len(value_1170.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1175 = value_1170.cells[value_1174].get()
                                                                                                                                                                                                                value_1176 = value_1168 + value_1175
                                                                                                                                                                                                                value_1177 = _Cell(value_1176)
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1177)
                                                                                                                                                                                                                value_1178 = local_t2p_l372_e9c71ca793_1132
                                                                                                                                                                                                                value_1179 = value_1178 + 1.0
                                                                                                                                                                                                                value_1180 = _Cell(value_1179)
                                                                                                                                                                                                                _stmt_stack[-1].append(value_1180)
                                                                                                                                                                                                                value_1181 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_write_36200____968107bb5a(state, value_1161, value_1177, value_1180)
                                                                                                                                                                                                            try:
                                                                                                                                                                                                                value_1182 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1183 = local_t2p_l335_a902c26e78_10.get()
                                                                                                                                                                                                                if value_1183 is None:
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1184 = value_1183.get()
                                                                                                                                                                                                                value_1185 = local_t2p_l338_73e917c1d2_22
                                                                                                                                                                                                                value_1186 = value_1185 + 4.0
                                                                                                                                                                                                                value_1187 = value_1186
                                                                                                                                                                                                                if math.isnan(value_1187):
                                                                                                                                                                                                                    value_1187 = 0
                                                                                                                                                                                                                elif math.isinf(value_1187):
                                                                                                                                                                                                                    value_1187 = ((1 << 64) - 1) if value_1187 > 0 else 0
                                                                                                                                                                                                                else:
                                                                                                                                                                                                                    value_1187 = int(value_1187)
                                                                                                                                                                                                                value_1188 = int(value_1187) & ((1 << 64) - 1)
                                                                                                                                                                                                                if value_1188 < 0 or value_1188 >= len(value_1184.cells):
                                                                                                                                                                                                                    raise PortableFault(1, None)
                                                                                                                                                                                                                value_1189 = value_1184.cells[value_1188].get()
                                                                                                                                                                                                                value_1190 = value_1182 + value_1189
                                                                                                                                                                                                                local_t2p_l338_73e917c1d2_22 = value_1190
                                                                                                                                                                                                            finally:
                                                                                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                                                                                else:
                                                                                                                                                                                                    try:
                                                                                                                                                                                                        local_t2p_l342_b343c6b969_45 = False
                                                                                                                                                                                                    finally:
                                                                                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                                                                                _stmt_heap.collect()
                                                                                                                                                                                value_1002()
                                                                                                                                    value_891()
                                                                                        value_409()
                                            value_90()
                            with _roots.heap.statement_context:
                                value_1191 = local_t2p_l342_b343c6b969_45
                                value_1192 = not (value_1191)
                                if value_1192:
                                    _stmt_stack.append([])
                                    try:
                                        value_1193 = local_t2p_l332_2e8e5cea2c_4.get()
                                        _stmt_stack[-1].append(value_1193)
                                        if value_1193 is None:
                                            raise PortableFault(1, None)
                                        value_1194 = value_1193.get()
                                        _stmt_stack[-1].append(value_1194)
                                        value_1195 = (value_1194._fields[2].get() if value_1194._addressed & (1 << 2) else value_1194._fields[2])
                                        _stmt_stack[-1].append(value_1195)
                                        if value_1195 is None:
                                            raise PortableFault(1, None)
                                        value_1196 = value_1195.get()
                                        _stmt_stack[-1].append(value_1196)
                                        value_1197 = len(value_1196.cells)
                                        value_1198 = int(value_1197) & ((1 << 64) - 1)
                                        value_1199 = float(value_1198)
                                        value_1200 = value_1199 == 0.0
                                        if value_1200:
                                            def value_1201():
                                                nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45
                                                _stmt_stack.append([])
                                                try:
                                                    value_1202 = -(1.0)
                                                    return (value_1202,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_1201()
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
                                        value_1203 = local_t2p_l332_2e8e5cea2c_4.get()
                                        if value_1203 is None:
                                            raise PortableFault(1, None)
                                        value_1204 = value_1203.get()
                                        value_1205 = (value_1204._fields[2].get() if value_1204._addressed & (1 << 2) else value_1204._fields[2])
                                        if value_1205 is None:
                                            raise PortableFault(1, None)
                                        value_1206 = value_1205.get()
                                        value_1207 = local_t2p_l332_2e8e5cea2c_4.get()
                                        if value_1207 is None:
                                            raise PortableFault(1, None)
                                        value_1208 = value_1207.get()
                                        value_1209 = (value_1208._fields[2].get() if value_1208._addressed & (1 << 2) else value_1208._fields[2])
                                        if value_1209 is None:
                                            raise PortableFault(1, None)
                                        value_1210 = value_1209.get()
                                        value_1211 = len(value_1210.cells)
                                        value_1212 = int(value_1211) & ((1 << 64) - 1)
                                        value_1213 = float(value_1212)
                                        value_1214 = value_1213 - 1.0
                                        value_1215 = value_1214
                                        if math.isnan(value_1215):
                                            value_1215 = 0
                                        elif math.isinf(value_1215):
                                            value_1215 = ((1 << 64) - 1) if value_1215 > 0 else 0
                                        else:
                                            value_1215 = int(value_1215)
                                        value_1216 = int(value_1215) & ((1 << 64) - 1)
                                        if value_1216 < 0 or value_1216 >= len(value_1206.cells):
                                            raise PortableFault(1, None)
                                        value_1217 = value_1206.cells[value_1216].get()
                                        local_t2p_l373_fd1ef3ff75_1217 = value_1217
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_1219 = local_t2p_l332_2e8e5cea2c_4.get()
                                        if value_1219 is None:
                                            raise PortableFault(1, None)
                                        value_1220 = value_1219.get()
                                        value_1221 = (value_1220._fields[2].get() if value_1220._addressed & (1 << 2) else value_1220._fields[2])
                                        if value_1221 is None:
                                            raise PortableFault(1, None)
                                        value_1222 = value_1221.get()
                                        value_1223 = local_t2p_l332_2e8e5cea2c_4.get()
                                        if value_1223 is None:
                                            raise PortableFault(1, None)
                                        value_1224 = value_1223.get()
                                        value_1225 = (value_1224._fields[2].get() if value_1224._addressed & (1 << 2) else value_1224._fields[2])
                                        if value_1225 is None:
                                            raise PortableFault(1, None)
                                        value_1226 = value_1225.get()
                                        value_1227 = len(value_1226.cells)
                                        value_1228 = int(value_1227) & ((1 << 64) - 1)
                                        value_1229 = float(value_1228)
                                        value_1230 = value_1229 - 2.0
                                        value_1231 = value_1230
                                        if math.isnan(value_1231):
                                            value_1231 = 0
                                        elif math.isinf(value_1231):
                                            value_1231 = ((1 << 64) - 1) if value_1231 > 0 else 0
                                        else:
                                            value_1231 = int(value_1231)
                                        value_1232 = int(value_1231) & ((1 << 64) - 1)
                                        if value_1232 < 0 or value_1232 >= len(value_1222.cells):
                                            raise PortableFault(1, None)
                                        value_1233 = value_1222.cells[value_1232].get()
                                        local_t2p_l339_697156627f_24 = value_1233
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_1234 = local_t2p_l332_2e8e5cea2c_4.get()
                                        if value_1234 is None:
                                            raise PortableFault(1, None)
                                        value_1235 = value_1234.get()
                                        value_1236 = (value_1235._fields[2].get() if value_1235._addressed & (1 << 2) else value_1235._fields[2])
                                        if value_1236 is None:
                                            raise PortableFault(1, None)
                                        value_1237 = value_1236.get()
                                        value_1238 = local_t2p_l332_2e8e5cea2c_4.get()
                                        if value_1238 is None:
                                            raise PortableFault(1, None)
                                        value_1239 = value_1238.get()
                                        value_1240 = (value_1239._fields[2].get() if value_1239._addressed & (1 << 2) else value_1239._fields[2])
                                        if value_1240 is None:
                                            raise PortableFault(1, None)
                                        value_1241 = value_1240.get()
                                        value_1242 = len(value_1241.cells)
                                        value_1243 = int(value_1242) & ((1 << 64) - 1)
                                        value_1244 = float(value_1243)
                                        value_1245 = value_1244 - 3.0
                                        value_1246 = value_1245
                                        if math.isnan(value_1246):
                                            value_1246 = 0
                                        elif math.isinf(value_1246):
                                            value_1246 = ((1 << 64) - 1) if value_1246 > 0 else 0
                                        else:
                                            value_1246 = int(value_1246)
                                        value_1247 = int(value_1246) & ((1 << 64) - 1)
                                        if value_1247 < 0 or value_1247 >= len(value_1237.cells):
                                            raise PortableFault(1, None)
                                        value_1248 = value_1237.cells[value_1247].get()
                                        local_t2p_l338_73e917c1d2_22 = value_1248
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_1249 = local_t2p_l332_2e8e5cea2c_4.get()
                                        _stmt_stack[-1].append(value_1249)
                                        if value_1249 is None:
                                            raise PortableFault(1, None)
                                        value_1250 = value_1249.get()
                                        _stmt_stack[-1].append(value_1250)
                                        value_1251 = (value_1250._fields[2].get() if value_1250._addressed & (1 << 2) else value_1250._fields[2])
                                        _stmt_stack[-1].append(value_1251)
                                        if value_1251 is None:
                                            raise PortableFault(1, None)
                                        value_1252 = value_1251.get()
                                        _stmt_stack[-1].append(value_1252)
                                        value_1253 = len(value_1252.cells)
                                        value_1254 = int(value_1253) & ((1 << 64) - 1)
                                        value_1255 = value_1254 > 0
                                        if value_1255:
                                            def value_1256():
                                                nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l373_fd1ef3ff75_1217
                                                with _roots.heap.statement_context:
                                                    value_1257 = local_t2p_l332_2e8e5cea2c_4.get()
                                                    _stmt_stack[-1].append(value_1257)
                                                    if value_1257 is None:
                                                        raise PortableFault(1, None)
                                                    value_1258 = value_1257.get()
                                                    _stmt_stack[-1].append(value_1258)
                                                    value_1259 = (value_1258._fields[2].get() if value_1258._addressed & (1 << 2) else value_1258._fields[2])
                                                    _stmt_stack[-1].append(value_1259)
                                                    value_1260 = local_t2p_l332_2e8e5cea2c_4.get()
                                                    _stmt_stack[-1].append(value_1260)
                                                    if value_1260 is None:
                                                        raise PortableFault(1, None)
                                                    value_1261 = value_1260.get()
                                                    _stmt_stack[-1].append(value_1261)
                                                    value_1262 = (value_1261._fields[2].get() if value_1261._addressed & (1 << 2) else value_1261._fields[2])
                                                    _stmt_stack[-1].append(value_1262)
                                                    if value_1262 is None:
                                                        raise PortableFault(1, None)
                                                    value_1263 = value_1262.get()
                                                    _stmt_stack[-1].append(value_1263)
                                                    value_1264 = len(value_1263.cells)
                                                    value_1265 = int(value_1264) & ((1 << 64) - 1)
                                                    value_1266 = value_1265 - 1
                                                    value_1267 = int(value_1266) & ((1 << 64) - 1)
                                                    if value_1259 is None:
                                                        raise PortableFault(1, None)
                                                    value_1268 = value_1259.get()
                                                    _stmt_stack[-1].append(value_1268)
                                                    if value_1267 < 0 or value_1267 > len(value_1268.cells):
                                                        raise PortableFault(1, None)
                                                    for value_1269 in value_1268.cells[value_1267:]:
                                                        value_1269.clear()
                                                    del value_1268.cells[value_1267:]
                                            value_1256()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_1270 = local_t2p_l332_2e8e5cea2c_4.get()
                                        _stmt_stack[-1].append(value_1270)
                                        if value_1270 is None:
                                            raise PortableFault(1, None)
                                        value_1271 = value_1270.get()
                                        _stmt_stack[-1].append(value_1271)
                                        value_1272 = (value_1271._fields[2].get() if value_1271._addressed & (1 << 2) else value_1271._fields[2])
                                        _stmt_stack[-1].append(value_1272)
                                        if value_1272 is None:
                                            raise PortableFault(1, None)
                                        value_1273 = value_1272.get()
                                        _stmt_stack[-1].append(value_1273)
                                        value_1274 = len(value_1273.cells)
                                        value_1275 = int(value_1274) & ((1 << 64) - 1)
                                        value_1276 = value_1275 > 0
                                        if value_1276:
                                            def value_1277():
                                                nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l373_fd1ef3ff75_1217
                                                with _roots.heap.statement_context:
                                                    value_1278 = local_t2p_l332_2e8e5cea2c_4.get()
                                                    _stmt_stack[-1].append(value_1278)
                                                    if value_1278 is None:
                                                        raise PortableFault(1, None)
                                                    value_1279 = value_1278.get()
                                                    _stmt_stack[-1].append(value_1279)
                                                    value_1280 = (value_1279._fields[2].get() if value_1279._addressed & (1 << 2) else value_1279._fields[2])
                                                    _stmt_stack[-1].append(value_1280)
                                                    value_1281 = local_t2p_l332_2e8e5cea2c_4.get()
                                                    _stmt_stack[-1].append(value_1281)
                                                    if value_1281 is None:
                                                        raise PortableFault(1, None)
                                                    value_1282 = value_1281.get()
                                                    _stmt_stack[-1].append(value_1282)
                                                    value_1283 = (value_1282._fields[2].get() if value_1282._addressed & (1 << 2) else value_1282._fields[2])
                                                    _stmt_stack[-1].append(value_1283)
                                                    if value_1283 is None:
                                                        raise PortableFault(1, None)
                                                    value_1284 = value_1283.get()
                                                    _stmt_stack[-1].append(value_1284)
                                                    value_1285 = len(value_1284.cells)
                                                    value_1286 = int(value_1285) & ((1 << 64) - 1)
                                                    value_1287 = value_1286 - 1
                                                    value_1288 = int(value_1287) & ((1 << 64) - 1)
                                                    if value_1280 is None:
                                                        raise PortableFault(1, None)
                                                    value_1289 = value_1280.get()
                                                    _stmt_stack[-1].append(value_1289)
                                                    if value_1288 < 0 or value_1288 > len(value_1289.cells):
                                                        raise PortableFault(1, None)
                                                    for value_1290 in value_1289.cells[value_1288:]:
                                                        value_1290.clear()
                                                    del value_1289.cells[value_1288:]
                                            value_1277()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_1291 = local_t2p_l332_2e8e5cea2c_4.get()
                                        _stmt_stack[-1].append(value_1291)
                                        if value_1291 is None:
                                            raise PortableFault(1, None)
                                        value_1292 = value_1291.get()
                                        _stmt_stack[-1].append(value_1292)
                                        value_1293 = (value_1292._fields[2].get() if value_1292._addressed & (1 << 2) else value_1292._fields[2])
                                        _stmt_stack[-1].append(value_1293)
                                        if value_1293 is None:
                                            raise PortableFault(1, None)
                                        value_1294 = value_1293.get()
                                        _stmt_stack[-1].append(value_1294)
                                        value_1295 = len(value_1294.cells)
                                        value_1296 = int(value_1295) & ((1 << 64) - 1)
                                        value_1297 = value_1296 > 0
                                        if value_1297:
                                            def value_1298():
                                                nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l373_fd1ef3ff75_1217
                                                with _roots.heap.statement_context:
                                                    value_1299 = local_t2p_l332_2e8e5cea2c_4.get()
                                                    _stmt_stack[-1].append(value_1299)
                                                    if value_1299 is None:
                                                        raise PortableFault(1, None)
                                                    value_1300 = value_1299.get()
                                                    _stmt_stack[-1].append(value_1300)
                                                    value_1301 = (value_1300._fields[2].get() if value_1300._addressed & (1 << 2) else value_1300._fields[2])
                                                    _stmt_stack[-1].append(value_1301)
                                                    value_1302 = local_t2p_l332_2e8e5cea2c_4.get()
                                                    _stmt_stack[-1].append(value_1302)
                                                    if value_1302 is None:
                                                        raise PortableFault(1, None)
                                                    value_1303 = value_1302.get()
                                                    _stmt_stack[-1].append(value_1303)
                                                    value_1304 = (value_1303._fields[2].get() if value_1303._addressed & (1 << 2) else value_1303._fields[2])
                                                    _stmt_stack[-1].append(value_1304)
                                                    if value_1304 is None:
                                                        raise PortableFault(1, None)
                                                    value_1305 = value_1304.get()
                                                    _stmt_stack[-1].append(value_1305)
                                                    value_1306 = len(value_1305.cells)
                                                    value_1307 = int(value_1306) & ((1 << 64) - 1)
                                                    value_1308 = value_1307 - 1
                                                    value_1309 = int(value_1308) & ((1 << 64) - 1)
                                                    if value_1301 is None:
                                                        raise PortableFault(1, None)
                                                    value_1310 = value_1301.get()
                                                    _stmt_stack[-1].append(value_1310)
                                                    if value_1309 < 0 or value_1309 > len(value_1310.cells):
                                                        raise PortableFault(1, None)
                                                    for value_1311 in value_1310.cells[value_1309:]:
                                                        value_1311.clear()
                                                    del value_1310.cells[value_1309:]
                                            value_1298()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_1312 = local_t2p_l332_2e8e5cea2c_4.get()
                                                if value_1312 is None:
                                                    raise PortableFault(1, None)
                                                value_1313 = value_1312.get()
                                                value_1314 = (value_1313._fields[3].get() if value_1313._addressed & (1 << 3) else value_1313._fields[3])
                                                if value_1314 is None:
                                                    raise PortableFault(1, None)
                                                value_1315 = value_1314.get()
                                                value_1316 = len(value_1315.cells)
                                                value_1317 = int(value_1316) & ((1 << 64) - 1)
                                                value_1318 = float(value_1317)
                                                value_1319 = local_t2p_l373_fd1ef3ff75_1217
                                                value_1320 = value_1318 > value_1319
                                                value_1321 = value_1320
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_1321:
                                                break
                                            try:
                                                def value_1322():
                                                    nonlocal local_t2p_l336_38fbb941ca_16, local_t2p_l337_e2a8cb9c5b_20, local_t2p_l338_73e917c1d2_22, local_t2p_l339_697156627f_24, local_t2p_l340_8671252379_32, local_t2p_l341_e05c5baa67_44, local_t2p_l342_b343c6b969_45, local_t2p_l373_fd1ef3ff75_1217
                                                    try:
                                                        value_1323 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        if value_1323 is None:
                                                            raise PortableFault(1, None)
                                                        value_1324 = value_1323.get()
                                                        value_1325 = (value_1324._fields[3].get() if value_1324._addressed & (1 << 3) else value_1324._fields[3])
                                                        if value_1325 is None:
                                                            raise PortableFault(1, None)
                                                        value_1326 = value_1325.get()
                                                        value_1327 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        if value_1327 is None:
                                                            raise PortableFault(1, None)
                                                        value_1328 = value_1327.get()
                                                        value_1329 = (value_1328._fields[3].get() if value_1328._addressed & (1 << 3) else value_1328._fields[3])
                                                        if value_1329 is None:
                                                            raise PortableFault(1, None)
                                                        value_1330 = value_1329.get()
                                                        value_1331 = len(value_1330.cells)
                                                        value_1332 = int(value_1331) & ((1 << 64) - 1)
                                                        value_1333 = float(value_1332)
                                                        value_1334 = value_1333 - 1.0
                                                        value_1335 = value_1334
                                                        if math.isnan(value_1335):
                                                            value_1335 = 0
                                                        elif math.isinf(value_1335):
                                                            value_1335 = ((1 << 64) - 1) if value_1335 > 0 else 0
                                                        else:
                                                            value_1335 = int(value_1335)
                                                        value_1336 = int(value_1335) & ((1 << 64) - 1)
                                                        if value_1336 < 0 or value_1336 >= len(value_1326.cells):
                                                            raise PortableFault(1, None)
                                                        value_1337 = value_1326.cells[value_1336].get()
                                                        local_t2p_l374_9ec5c4477e_1337 = value_1337
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_1339 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        if value_1339 is None:
                                                            raise PortableFault(1, None)
                                                        value_1340 = value_1339.get()
                                                        value_1341 = (value_1340._fields[3].get() if value_1340._addressed & (1 << 3) else value_1340._fields[3])
                                                        if value_1341 is None:
                                                            raise PortableFault(1, None)
                                                        value_1342 = value_1341.get()
                                                        value_1343 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        if value_1343 is None:
                                                            raise PortableFault(1, None)
                                                        value_1344 = value_1343.get()
                                                        value_1345 = (value_1344._fields[3].get() if value_1344._addressed & (1 << 3) else value_1344._fields[3])
                                                        if value_1345 is None:
                                                            raise PortableFault(1, None)
                                                        value_1346 = value_1345.get()
                                                        value_1347 = len(value_1346.cells)
                                                        value_1348 = int(value_1347) & ((1 << 64) - 1)
                                                        value_1349 = float(value_1348)
                                                        value_1350 = value_1349 - 2.0
                                                        value_1351 = value_1350
                                                        if math.isnan(value_1351):
                                                            value_1351 = 0
                                                        elif math.isinf(value_1351):
                                                            value_1351 = ((1 << 64) - 1) if value_1351 > 0 else 0
                                                        else:
                                                            value_1351 = int(value_1351)
                                                        value_1352 = int(value_1351) & ((1 << 64) - 1)
                                                        if value_1352 < 0 or value_1352 >= len(value_1342.cells):
                                                            raise PortableFault(1, None)
                                                        value_1353 = value_1342.cells[value_1352].get()
                                                        local_t2p_l375_d66d67585e_1353 = value_1353
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_1355 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        _stmt_stack[-1].append(value_1355)
                                                        if value_1355 is None:
                                                            raise PortableFault(1, None)
                                                        value_1356 = value_1355.get()
                                                        _stmt_stack[-1].append(value_1356)
                                                        value_1357 = (value_1356._fields[3].get() if value_1356._addressed & (1 << 3) else value_1356._fields[3])
                                                        _stmt_stack[-1].append(value_1357)
                                                        if value_1357 is None:
                                                            raise PortableFault(1, None)
                                                        value_1358 = value_1357.get()
                                                        _stmt_stack[-1].append(value_1358)
                                                        value_1359 = len(value_1358.cells)
                                                        value_1360 = int(value_1359) & ((1 << 64) - 1)
                                                        value_1361 = value_1360 > 0
                                                        if value_1361:
                                                            with _roots.heap.statement_context:
                                                                value_1362 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                _stmt_stack[-1].append(value_1362)
                                                                if value_1362 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1363 = value_1362.get()
                                                                _stmt_stack[-1].append(value_1363)
                                                                value_1364 = (value_1363._fields[3].get() if value_1363._addressed & (1 << 3) else value_1363._fields[3])
                                                                _stmt_stack[-1].append(value_1364)
                                                                value_1365 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                _stmt_stack[-1].append(value_1365)
                                                                if value_1365 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1366 = value_1365.get()
                                                                _stmt_stack[-1].append(value_1366)
                                                                value_1367 = (value_1366._fields[3].get() if value_1366._addressed & (1 << 3) else value_1366._fields[3])
                                                                _stmt_stack[-1].append(value_1367)
                                                                if value_1367 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1368 = value_1367.get()
                                                                _stmt_stack[-1].append(value_1368)
                                                                value_1369 = len(value_1368.cells)
                                                                value_1370 = int(value_1369) & ((1 << 64) - 1)
                                                                value_1371 = value_1370 - 1
                                                                value_1372 = int(value_1371) & ((1 << 64) - 1)
                                                                if value_1364 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1373 = value_1364.get()
                                                                _stmt_stack[-1].append(value_1373)
                                                                if value_1372 < 0 or value_1372 > len(value_1373.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_1374 in value_1373.cells[value_1372:]:
                                                                    value_1374.clear()
                                                                del value_1373.cells[value_1372:]
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1375 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        _stmt_stack[-1].append(value_1375)
                                                        if value_1375 is None:
                                                            raise PortableFault(1, None)
                                                        value_1376 = value_1375.get()
                                                        _stmt_stack[-1].append(value_1376)
                                                        value_1377 = (value_1376._fields[3].get() if value_1376._addressed & (1 << 3) else value_1376._fields[3])
                                                        _stmt_stack[-1].append(value_1377)
                                                        if value_1377 is None:
                                                            raise PortableFault(1, None)
                                                        value_1378 = value_1377.get()
                                                        _stmt_stack[-1].append(value_1378)
                                                        value_1379 = len(value_1378.cells)
                                                        value_1380 = int(value_1379) & ((1 << 64) - 1)
                                                        value_1381 = value_1380 > 0
                                                        if value_1381:
                                                            with _roots.heap.statement_context:
                                                                value_1382 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                _stmt_stack[-1].append(value_1382)
                                                                if value_1382 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1383 = value_1382.get()
                                                                _stmt_stack[-1].append(value_1383)
                                                                value_1384 = (value_1383._fields[3].get() if value_1383._addressed & (1 << 3) else value_1383._fields[3])
                                                                _stmt_stack[-1].append(value_1384)
                                                                value_1385 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                _stmt_stack[-1].append(value_1385)
                                                                if value_1385 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1386 = value_1385.get()
                                                                _stmt_stack[-1].append(value_1386)
                                                                value_1387 = (value_1386._fields[3].get() if value_1386._addressed & (1 << 3) else value_1386._fields[3])
                                                                _stmt_stack[-1].append(value_1387)
                                                                if value_1387 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1388 = value_1387.get()
                                                                _stmt_stack[-1].append(value_1388)
                                                                value_1389 = len(value_1388.cells)
                                                                value_1390 = int(value_1389) & ((1 << 64) - 1)
                                                                value_1391 = value_1390 - 1
                                                                value_1392 = int(value_1391) & ((1 << 64) - 1)
                                                                if value_1384 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1393 = value_1384.get()
                                                                _stmt_stack[-1].append(value_1393)
                                                                if value_1392 < 0 or value_1392 > len(value_1393.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_1394 in value_1393.cells[value_1392:]:
                                                                    value_1394.clear()
                                                                del value_1393.cells[value_1392:]
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1395 = local_t2p_l375_d66d67585e_1353
                                                        value_1396 = local_t2p_l332_2e8e5cea2c_4.get()
                                                        _stmt_stack[-1].append(value_1396)
                                                        if value_1396 is None:
                                                            raise PortableFault(1, None)
                                                        value_1397 = value_1396.get()
                                                        _stmt_stack[-1].append(value_1397)
                                                        value_1398 = (value_1397._fields[0].get() if value_1397._addressed & (1 << 0) else value_1397._fields[0])
                                                        _stmt_stack[-1].append(value_1398)
                                                        if value_1398 is None:
                                                            raise PortableFault(1, None)
                                                        value_1399 = value_1398.get()
                                                        _stmt_stack[-1].append(value_1399)
                                                        value_1400 = len(value_1399.cells)
                                                        value_1401 = int(value_1400) & ((1 << 64) - 1)
                                                        value_1402 = float(value_1401)
                                                        value_1403 = value_1395 < value_1402
                                                        if value_1403:
                                                            try:
                                                                value_1404 = None
                                                                try:
                                                                    value_1406 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                    if value_1406 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1407 = value_1406.get()
                                                                    value_1408 = (value_1407._fields[0].get() if value_1407._addressed & (1 << 0) else value_1407._fields[0])
                                                                    if value_1408 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1409 = value_1408.get()
                                                                    value_1405 = value_1409
                                                                except PortableFault as value_1410:
                                                                    value_1404 = value_1410
                                                                    value_1405 = None
                                                                value_1411 = local_t2p_l375_d66d67585e_1353
                                                                value_1412 = value_1411
                                                                if math.isnan(value_1412):
                                                                    value_1412 = 0
                                                                elif math.isinf(value_1412):
                                                                    value_1412 = ((1 << 64) - 1) if value_1412 > 0 else 0
                                                                else:
                                                                    value_1412 = int(value_1412)
                                                                value_1413 = int(value_1412) & ((1 << 64) - 1)
                                                                value_1414 = local_t2p_l374_9ec5c4477e_1337
                                                                if value_1404 is not None:
                                                                    raise value_1404
                                                                if value_1413 < 0 or value_1413 >= len(value_1405.cells):
                                                                    raise PortableFault(1, None)
                                                                value_1405.cells[value_1413].value = value_1414
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            try:
                                                                value_1415 = None
                                                                try:
                                                                    value_1417 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                    if value_1417 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1418 = value_1417.get()
                                                                    value_1419 = (value_1418._fields[1].get() if value_1418._addressed & (1 << 1) else value_1418._fields[1])
                                                                    if value_1419 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_1420 = value_1419.get()
                                                                    value_1416 = value_1420
                                                                except PortableFault as value_1421:
                                                                    value_1415 = value_1421
                                                                    value_1416 = None
                                                                value_1422 = local_t2p_l375_d66d67585e_1353
                                                                value_1423 = local_t2p_l332_2e8e5cea2c_4.get()
                                                                if value_1423 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1424 = value_1423.get()
                                                                value_1425 = (value_1424._fields[0].get() if value_1424._addressed & (1 << 0) else value_1424._fields[0])
                                                                if value_1425 is None:
                                                                    raise PortableFault(1, None)
                                                                value_1426 = value_1425.get()
                                                                value_1427 = len(value_1426.cells)
                                                                value_1428 = int(value_1427) & ((1 << 64) - 1)
                                                                value_1429 = float(value_1428)
                                                                value_1430 = value_1422 - value_1429
                                                                value_1431 = value_1430
                                                                if math.isnan(value_1431):
                                                                    value_1431 = 0
                                                                elif math.isinf(value_1431):
                                                                    value_1431 = ((1 << 64) - 1) if value_1431 > 0 else 0
                                                                else:
                                                                    value_1431 = int(value_1431)
                                                                value_1432 = int(value_1431) & ((1 << 64) - 1)
                                                                value_1433 = local_t2p_l374_9ec5c4477e_1337
                                                                if value_1415 is not None:
                                                                    raise value_1415
                                                                if value_1432 < 0 or value_1432 >= len(value_1416.cells):
                                                                    raise PortableFault(1, None)
                                                                value_1416.cells[value_1432].value = value_1433
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                value_1322()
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

_linked_fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439 = False
def fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439"
    global _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpPrototype_1769____53061eb439 = True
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
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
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

def fn_t2p_rt_regexp_ts_caseAliases_2179___init_573226a83f(state):
    "Generated function: fn_t2p_rt_regexp_ts_caseAliases_2179___init_573226a83f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in (181.0, 924.0, 956.0, 931.0, 962.0, 963.0, 383.0, 8490.0,)]
                        value_2 = _Vector(value_1, 8)
                        local_t2p_l3_4724bf89c3_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l3_4724bf89c3_2)
                    value_5 = value_4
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
            return None
        except _Return as returned:
            return returned.value
