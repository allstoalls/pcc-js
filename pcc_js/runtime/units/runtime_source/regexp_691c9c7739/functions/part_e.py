# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474 = False
def fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(8).value = "RegExp String Iterator"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46 = False
def fn_t2p_rt_regexp_ts_group_15570____213a1bec46(state, local_t2p_l14181_2638bf386a_0):
    "Generated function: fn_t2p_rt_regexp_ts_group_15570____213a1bec46"
    global _linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e9a86ac3d944, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46 = True
    with state._heap.frame(state, (local_t2p_l14181_2638bf386a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l14181_2638bf386a_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l14181_2638bf386a_0.get()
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
                value_11 = local_t2p_l14181_2638bf386a_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(63.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_12, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l14181_2638bf386a_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(58.0)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_16, value_17)
                        if value_18:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l14181_2638bf386a_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    local_t2p_l14182_52da97f325_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l14182_52da97f325_21)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l14181_2638bf386a_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(41.0)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_24, value_25)
                                    value_27 = not (value_26)
                                    if value_27:
                                        def value_28():
                                            _stmt_stack.append([])
                                            try:
                                                value_29 = local_t2p_l14181_2638bf386a_0.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = _Cell("Unterminated group")
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_30, value_31)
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
                                    value_33 = local_t2p_l14182_52da97f325_21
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
                        value_34 = local_t2p_l14181_2638bf386a_0.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_35)
                        local_t2p_l14183_0bc6ef61bb_36 = value_36
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l14183_0bc6ef61bb_36
                        value_39 = value_38 == 105.0
                        value_40 = value_39
                        if not value_39:
                            value_41 = local_t2p_l14183_0bc6ef61bb_36
                            value_42 = value_41 == 109.0
                            value_40 = value_42
                        value_43 = value_40
                        if not value_40:
                            value_44 = local_t2p_l14183_0bc6ef61bb_36
                            value_45 = value_44 == 115.0
                            value_43 = value_45
                        value_46 = value_43
                        if not value_43:
                            value_47 = local_t2p_l14183_0bc6ef61bb_36
                            value_48 = value_47 == 45.0
                            value_46 = value_48
                        if value_46:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l14181_2638bf386a_0.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169(state, value_50)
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
                        value_52 = local_t2p_l14181_2638bf386a_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(60.0)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_53, value_54)
                        if value_55:
                            try:
                                value_56 = local_t2p_l14181_2638bf386a_0.get()
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                local_t2p_l14184_e4cea56cc9_58 = value_58
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_60 = local_t2p_l14181_2638bf386a_0.get()
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                        value_63 = local_t2p_l14181_2638bf386a_0.get()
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
                                            value_72 = local_t2p_l14181_2638bf386a_0.get()
                                            if value_72 is None:
                                                raise PortableFault(1, None)
                                            value_73 = value_72.get()
                                            value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                            if value_74 is None:
                                                raise PortableFault(1, None)
                                            value_75 = value_74.get()
                                            value_76 = local_t2p_l14181_2638bf386a_0.get()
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
                                            nonlocal local_t2p_l14183_0bc6ef61bb_36, local_t2p_l14184_e4cea56cc9_58
                                            try:
                                                value_85 = None
                                                try:
                                                    value_87 = local_t2p_l14181_2638bf386a_0.get()
                                                    if value_87 is None:
                                                        raise PortableFault(1, None)
                                                    value_88 = value_87.get()
                                                    value_86 = value_88
                                                except PortableFault as value_89:
                                                    value_85 = value_89
                                                    value_86 = None
                                                value_90 = local_t2p_l14181_2638bf386a_0.get()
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
                                value_94 = local_t2p_l14181_2638bf386a_0.get()
                                _stmt_stack[-1].append(value_94)
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                value_97 = local_t2p_l14181_2638bf386a_0.get()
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
                                    value_106 = local_t2p_l14181_2638bf386a_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    if value_106 is None:
                                        raise PortableFault(1, None)
                                    value_107 = value_106.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                    value_109 = local_t2p_l14184_e4cea56cc9_58
                                    value_110 = value_108 == value_109
                                    value_105 = value_110
                                if value_105:
                                    _stmt_stack.append([])
                                    try:
                                        value_111 = local_t2p_l14181_2638bf386a_0.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell("Invalid capture group name")
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_112, value_113)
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
                                    value_117 = local_t2p_l14181_2638bf386a_0.get()
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_116 = value_118
                                except PortableFault as value_119:
                                    value_115 = value_119
                                    value_116 = None
                                value_120 = local_t2p_l14181_2638bf386a_0.get()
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
                                value_124 = local_t2p_l14181_2638bf386a_0.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell("Invalid group")
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_125, value_126)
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
                    value_130 = local_t2p_l14181_2638bf386a_0.get()
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130.get()
                    value_129 = value_131
                except PortableFault as value_132:
                    value_128 = value_132
                    value_129 = None
                value_133 = local_t2p_l14181_2638bf386a_0.get()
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
                value_137 = local_t2p_l14181_2638bf386a_0.get()
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                value_139 = (value_138._fields[7].get() if value_138._addressed & (1 << 7) else value_138._fields[7])
                local_t2p_l14185_052812cce0_139 = value_139
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_141 = local_t2p_l14181_2638bf386a_0.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_142)
                _stmt_stack[-1].append(value_143)
                local_t2p_l14186_94ef5b3527_143 = value_143
                _roots.scopes[-1].append(local_t2p_l14186_94ef5b3527_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l14181_2638bf386a_0.get()
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(41.0)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_146, value_147)
                value_149 = not (value_148)
                if value_149:
                    _stmt_stack.append([])
                    try:
                        value_150 = local_t2p_l14181_2638bf386a_0.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("Unterminated group")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_151, value_152)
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
                        value_155 = local_t2p_l14185_052812cce0_139
                        value_156 = value_155 * 2.0
                        value_157 = local_t2p_l14181_2638bf386a_0.get()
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
                        local_t2p_l14187_4b548a8a42_163 = _roots.bind(_Cell(value_163))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_165 = _roots.keep(local_t2p_l14187_4b548a8a42_163)
                    value_166 = value_165
                local_t2p_l14188_f0cb637260_166 = value_166
                _roots.scopes[-1].append(local_t2p_l14188_f0cb637260_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l14188_f0cb637260_166
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l14186_94ef5b3527_143
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_169, value_171)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_173 = local_t2p_l14188_f0cb637260_166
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
                value_177 = local_t2p_l14188_f0cb637260_166
                if value_177 is None:
                    raise PortableFault(1, None)
                value_178 = value_177.get()
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l14185_052812cce0_139
                value_180 = value_179 * 2.0
                value_181 = local_t2p_l14181_2638bf386a_0.get()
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
                value_188 = local_t2p_l14188_f0cb637260_166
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

def fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e(state, local_t2p_l14215_60aa0895ca_0, local_t2p_l14216_525c04fad6_1):
    "Generated function: fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e"
    with state._heap.frame(state, (local_t2p_l14215_60aa0895ca_0, local_t2p_l14216_525c04fad6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l14217_0091c54c07_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l14217_0091c54c07_3)
                    value_6 = value_5
                local_t2p_l14218_5cb67881fe_6 = value_6
                _roots.scopes[-1].append(local_t2p_l14218_5cb67881fe_6)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l14219_d49a81e4e2_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14220_abd19b1643_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l14220_abd19b1643_8
                            value_11 = local_t2p_l14215_60aa0895ca_0.get()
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
                                value_18 = local_t2p_l14215_60aa0895ca_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l14220_abd19b1643_8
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
                                value_24 = local_t2p_l14219_d49a81e4e2_7
                                value_25 = value_23 > value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l14218_5cb67881fe_6
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = local_t2p_l14219_d49a81e4e2_7
                                        value_29 = value_27.capacity
                                        try:
                                            value_27.cells.append(_Cell(value_28))
                                            value_30 = len(value_27.cells)
                                            value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                                            if value_27.capacity != value_29:
                                                value_27.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l14218_5cb67881fe_6
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l14215_60aa0895ca_0.get()
                                        _stmt_stack[-1].append(value_33)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l14220_abd19b1643_8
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
                                        value_39 = value_38 - 1.0
                                        value_40 = value_32.capacity
                                        try:
                                            value_32.cells.append(_Cell(value_39))
                                            value_41 = len(value_32.cells)
                                            value_32.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_32.capacity != value_40:
                                                value_32.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_42 = local_t2p_l14215_60aa0895ca_0.get()
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                value_44 = local_t2p_l14220_abd19b1643_8
                                value_45 = value_44 + 1.0
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_43.cells[value_47].get()
                                value_49 = value_48 + 1.0
                                local_t2p_l14219_d49a81e4e2_7 = value_49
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
                                value_50 = local_t2p_l14220_abd19b1643_8
                                value_51 = value_50 + 2.0
                                local_t2p_l14220_abd19b1643_8 = value_51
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
                value_52 = local_t2p_l14219_d49a81e4e2_7
                value_53 = local_t2p_l14216_525c04fad6_1.get()
                value_54 = value_52 <= value_53
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l14218_5cb67881fe_6
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l14219_d49a81e4e2_7
                        value_58 = value_56.capacity
                        try:
                            value_56.cells.append(_Cell(value_57))
                            value_59 = len(value_56.cells)
                            value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                            if value_56.capacity != value_58:
                                value_56.owner = object()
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
                        value_60 = local_t2p_l14218_5cb67881fe_6
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l14216_525c04fad6_1.get()
                        value_63 = value_61.capacity
                        try:
                            value_61.cells.append(_Cell(value_62))
                            value_64 = len(value_61.cells)
                            value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                            if value_61.capacity != value_63:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l14218_5cb67881fe_6
                _roots.operands[0].append(value_65)
                return value_65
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

def fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, local_t2p_l14391_c16ccb5e90_0, local_t2p_l14392_22b777bd61_1, local_t2p_l14393_f59b3f8217_2) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_write_37778____a8aef7a275"
    with state._heap.frame(state, (local_t2p_l14391_c16ccb5e90_0, local_t2p_l14392_22b777bd61_1, local_t2p_l14393_f59b3f8217_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14391_c16ccb5e90_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l14392_22b777bd61_1.get()
                value_9 = value_7.capacity
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = len(value_7.cells)
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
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
                value_11 = local_t2p_l14392_22b777bd61_1.get()
                value_12 = local_t2p_l14391_c16ccb5e90_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_11 < value_18
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l14391_c16ccb5e90_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l14391_c16ccb5e90_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l14392_22b777bd61_1.get()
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
                        value_32 = value_23.capacity
                        try:
                            value_23.cells.append(_Cell(value_31))
                            value_33 = len(value_23.cells)
                            value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                            if value_23.capacity != value_32:
                                value_23.owner = object()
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
                        value_34 = None
                        try:
                            value_36 = local_t2p_l14391_c16ccb5e90_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_35 = value_39
                        except PortableFault as value_40:
                            value_34 = value_40
                            value_35 = None
                        value_41 = local_t2p_l14392_22b777bd61_1.get()
                        value_42 = value_41
                        if math.isnan(value_42):
                            value_42 = 0
                        elif math.isinf(value_42):
                            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                        else:
                            value_42 = int(value_42)
                        value_43 = int(value_42) & ((1 << 64) - 1)
                        value_44 = local_t2p_l14393_f59b3f8217_2.get()
                        if value_34 is not None:
                            raise value_34
                        if value_43 < 0 or value_43 >= len(value_35.cells):
                            raise PortableFault(1, None)
                        value_35.cells[value_43].value = value_44
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l14391_c16ccb5e90_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l14391_c16ccb5e90_0.get()
                        _stmt_stack[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l14392_22b777bd61_1.get()
                        value_54 = local_t2p_l14391_c16ccb5e90_0.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = len(value_57.cells)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        value_60 = float(value_59)
                        value_61 = value_53 - value_60
                        value_62 = value_61
                        if math.isnan(value_62):
                            value_62 = 0
                        elif math.isinf(value_62):
                            value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                        else:
                            value_62 = int(value_62)
                        value_63 = int(value_62) & ((1 << 64) - 1)
                        if value_63 < 0 or value_63 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_64 = value_52.cells[value_63].get()
                        value_65 = value_48.capacity
                        try:
                            value_48.cells.append(_Cell(value_64))
                            value_66 = len(value_48.cells)
                            value_48.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_48.capacity != value_65:
                                value_48.owner = object()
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
                        value_67 = None
                        try:
                            value_69 = local_t2p_l14391_c16ccb5e90_0.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_68 = value_72
                        except PortableFault as value_73:
                            value_67 = value_73
                            value_68 = None
                        value_74 = local_t2p_l14392_22b777bd61_1.get()
                        value_75 = local_t2p_l14391_c16ccb5e90_0.get()
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = len(value_78.cells)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        value_81 = float(value_80)
                        value_82 = value_74 - value_81
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        value_85 = local_t2p_l14393_f59b3f8217_2.get()
                        if value_67 is not None:
                            raise value_67
                        if value_84 < 0 or value_84 >= len(value_68.cells):
                            raise PortableFault(1, None)
                        value_68.cells[value_84].value = value_85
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0 = False
def fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0(state, local_t2p_l14508_208e4a12a5_0, local_t2p_l14509_f76fe99cb1_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0"
    global _linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0 = True
    with state._heap.frame(state, (local_t2p_l14508_208e4a12a5_0, local_t2p_l14509_f76fe99cb1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14508_208e4a12a5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l14509_f76fe99cb1_1.get()
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_execString_50040____f669c23148(state, value_5, value_9)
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

_linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc = False
def fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc(state, local_t2p_l14529_6f012b7af7_0, local_t2p_l14530_537749c29c_1, local_t2p_l14531_a4211abef3_2):
    "Generated function: fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc"
    global _linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc = True
    with state._heap.frame(state, (local_t2p_l14529_6f012b7af7_0, local_t2p_l14530_537749c29c_1, local_t2p_l14531_a4211abef3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14531_a4211abef3_2.get()
                value_5 = not (value_4)
                if value_5:
                    try:
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = value_11
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
                _stmt_stack[-1].append(value_13)
                local_t2p_l14532_8fe1132f7f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l14532_8fe1132f7f_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l14533_0f79c56bd1_14 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l14533_0f79c56bd1_14
                            value_17 = local_t2p_l14529_6f012b7af7_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_16 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l14529_6f012b7af7_0.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l14533_0f79c56bd1_14
                                value_31 = value_30
                                if math.isnan(value_31):
                                    value_31 = 0
                                elif math.isinf(value_31):
                                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                else:
                                    value_31 = int(value_31)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                if value_32 < 0 or value_32 >= len(value_29.cells):
                                    raise PortableFault(1, None)
                                value_33 = value_29.cells[value_32].get()
                                value_34 = value_33 != ""
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_35 = local_t2p_l14532_8fe1132f7f_13
                                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l14529_6f012b7af7_0.get()
                                        _stmt_stack[-1].append(value_38)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                                        _stmt_stack[-1].append(value_40)
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l14533_0f79c56bd1_14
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
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l14530_537749c29c_1.get()
                                        _stmt_stack[-1].append(value_47)
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l14533_0f79c56bd1_14
                                        value_50 = value_49
                                        if math.isnan(value_50):
                                            value_50 = 0
                                        elif math.isinf(value_50):
                                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                        else:
                                            value_50 = int(value_50)
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        if value_51 < 0 or value_51 >= len(value_48.cells):
                                            raise PortableFault(1, None)
                                        value_52 = value_48.cells[value_51].get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, value_46, value_54)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_56 = local_t2p_l14533_0f79c56bd1_14
                                value_57 = value_56 + 1.0
                                local_t2p_l14533_0f79c56bd1_14 = value_57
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
                value_58 = local_t2p_l14532_8fe1132f7f_13
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _roots.operands[0].append(value_59)
                return value_59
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

_linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6 = False
def fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, local_t2p_l14687_e13570c581_0):
    "Generated function: fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6"
    global _linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6 = True
    with state._heap.frame(state, (local_t2p_l14687_e13570c581_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14687_e13570c581_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4(capture0):
                    def invoke(argument1, argument2):
                        return unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_5 = capture0.get()
                        value_6 = _Cell(value_5)
                        return value_4(value_6)
                    return _Function(unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd, invoke, clone, state._function_code(unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd), (state, capture0,))
                value_7 = _roots.keep(value_4(value_3))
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

_linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff = False
def fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff"
    global _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_regexp_ts_compiledFlags_2188___in_cc29effa3a(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledFlags_2188___in_cc29effa3a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71410_67682e6831_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71410_67682e6831_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c795048abf = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c795048abf(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c795048abf"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c795048abf, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c795048abf:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_c795048abf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_70828_done___in_1a782aa38e(state)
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
