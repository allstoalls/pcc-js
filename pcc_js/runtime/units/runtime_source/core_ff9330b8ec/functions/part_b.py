# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _descriptor_index
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30 = False
def fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, local_t2p_l842_6642327029_0):
    "Generated function: fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30"
    global _linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l842_6642327029_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l842_6642327029_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e = False
def fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e(state, local_t2p_l857_d26d744a14_0):
    "Generated function: fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e"
    global _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e = True
    with state._heap.frame(state, (local_t2p_l857_d26d744a14_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l858_b94bc366e1_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l858_b94bc366e1_2)
                    value_5 = value_4
                local_t2p_l859_766004e18a_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l860_be2c5d7a16_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l860_be2c5d7a16_6
                            value_9 = local_t2p_l857_d26d744a14_0.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = local_t2p_l857_d26d744a14_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l860_be2c5d7a16_6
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
                                    local_t2p_l861_4b34706d3a_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l861_4b34706d3a_21)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_23 = local_t2p_l859_766004e18a_5.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = len(value_24.cells)
                                    value_26 = int(value_25) & ((1 << 64) - 1)
                                    value_27 = float(value_26)
                                    local_t2p_l862_a313879781_27 = value_27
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
                                            value_29 = local_t2p_l862_a313879781_27
                                            value_30 = value_29 > 0.0
                                            value_31 = value_30
                                            if value_30:
                                                value_32 = local_t2p_l859_766004e18a_5.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = local_t2p_l862_a313879781_27
                                                value_35 = value_34 - 1.0
                                                value_36 = value_35
                                                if math.isnan(value_36):
                                                    value_36 = 0
                                                elif math.isinf(value_36):
                                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                                else:
                                                    value_36 = int(value_36)
                                                value_37 = int(value_36) & ((1 << 64) - 1)
                                                if value_37 < 0 or value_37 >= len(value_33.cells):
                                                    raise PortableFault(1, None)
                                                value_38 = value_33.cells[value_37].get()
                                                _stmt_stack[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                                value_41 = _Cell(value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = local_t2p_l861_4b34706d3a_21
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8(state, value_41, value_45)
                                                value_47 = value_46 > 0.0
                                                value_31 = value_47
                                            value_48 = value_31
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_48:
                                            break
                                        try:
                                            def value_49():
                                                nonlocal local_t2p_l860_be2c5d7a16_6, local_t2p_l862_a313879781_27
                                                try:
                                                    value_50 = local_t2p_l862_a313879781_27
                                                    value_51 = value_50 - 1.0
                                                    local_t2p_l862_a313879781_27 = value_51
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_49()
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
                                    value_52 = local_t2p_l862_a313879781_27
                                    value_53 = value_52 > 0.0
                                    value_54 = value_53
                                    if value_53:
                                        value_55 = local_t2p_l859_766004e18a_5.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l862_a313879781_27
                                        value_58 = value_57 - 1.0
                                        value_59 = value_58
                                        if math.isnan(value_59):
                                            value_59 = 0
                                        elif math.isinf(value_59):
                                            value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                        else:
                                            value_59 = int(value_59)
                                        value_60 = int(value_59) & ((1 << 64) - 1)
                                        if value_60 < 0 or value_60 >= len(value_56.cells):
                                            raise PortableFault(1, None)
                                        value_61 = value_56.cells[value_60].get()
                                        _stmt_stack[-1].append(value_61)
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                                        value_64 = local_t2p_l861_4b34706d3a_21
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                        value_67 = value_63 == value_66
                                        value_54 = value_67
                                    value_68 = value_54
                                    if not value_54:
                                        value_69 = local_t2p_l862_a313879781_27
                                        value_70 = local_t2p_l859_766004e18a_5.get()
                                        _stmt_stack[-1].append(value_70)
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = len(value_71.cells)
                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                        value_74 = float(value_73)
                                        value_75 = value_69 < value_74
                                        value_76 = value_75
                                        if value_75:
                                            value_77 = local_t2p_l859_766004e18a_5.get()
                                            _stmt_stack[-1].append(value_77)
                                            if value_77 is None:
                                                raise PortableFault(1, None)
                                            value_78 = value_77.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = local_t2p_l862_a313879781_27
                                            value_80 = value_79
                                            if math.isnan(value_80):
                                                value_80 = 0
                                            elif math.isinf(value_80):
                                                value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                            else:
                                                value_80 = int(value_80)
                                            value_81 = int(value_80) & ((1 << 64) - 1)
                                            if value_81 < 0 or value_81 >= len(value_78.cells):
                                                raise PortableFault(1, None)
                                            value_82 = value_78.cells[value_81].get()
                                            _stmt_stack[-1].append(value_82)
                                            if value_82 is None:
                                                raise PortableFault(1, None)
                                            value_83 = value_82.get()
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                            value_85 = local_t2p_l861_4b34706d3a_21
                                            if value_85 is None:
                                                raise PortableFault(1, None)
                                            value_86 = value_85.get()
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                                            value_88 = value_84 == value_87
                                            value_76 = value_88
                                        value_68 = value_76
                                    if value_68:
                                        def value_89():
                                            nonlocal local_t2p_l860_be2c5d7a16_6, local_t2p_l862_a313879781_27
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = _Cell("t2p: duplicate module namespace export")
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_90)
                                                _stmt_stack[-1].append(value_91)
                                                _roots.operands[0].append(value_91)
                                                return (value_91,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_89()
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
                                    value_92 = local_t2p_l859_766004e18a_5.get()
                                    _stmt_stack[-1].append(value_92)
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _stmt_stack[-1].append(value_93)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_94 = local_t2p_l861_4b34706d3a_21
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                                            value_97 = local_t2p_l861_4b34706d3a_21
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97.get()
                                            value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                            value_100 = local_t2p_l861_4b34706d3a_21
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_96, value_99, value_102)
                                            local_t2p_l863_185c50f04b_103 = _roots.bind(_Cell(value_103))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = _roots.keep(local_t2p_l863_185c50f04b_103)
                                        value_106 = value_105
                                    value_107 = value_93.capacity
                                    try:
                                        value_93.cells.append(_Cell(value_106))
                                        value_108 = len(value_93.cells)
                                        value_93.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                                        if value_93.capacity != value_107:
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
                                with _roots.heap.statement_context:
                                    try:
                                        value_109 = local_t2p_l859_766004e18a_5.get()
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_111 = len(value_110.cells)
                                        value_112 = int(value_111) & ((1 << 64) - 1)
                                        value_113 = float(value_112)
                                        value_114 = value_113 - 1.0
                                        local_t2p_l864_9b48ecaf9c_114 = value_114
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_116 = local_t2p_l864_9b48ecaf9c_114
                                                value_117 = local_t2p_l862_a313879781_27
                                                value_118 = value_116 > value_117
                                                value_119 = value_118
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_119:
                                                break
                                            try:
                                                def value_120():
                                                    nonlocal local_t2p_l860_be2c5d7a16_6, local_t2p_l862_a313879781_27, local_t2p_l864_9b48ecaf9c_114
                                                    try:
                                                        value_121 = None
                                                        try:
                                                            value_123 = local_t2p_l859_766004e18a_5.get()
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            value_122 = value_124
                                                        except PortableFault as value_125:
                                                            value_121 = value_125
                                                            value_122 = None
                                                        value_126 = local_t2p_l864_9b48ecaf9c_114
                                                        value_127 = value_126
                                                        if math.isnan(value_127):
                                                            value_127 = 0
                                                        elif math.isinf(value_127):
                                                            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                                        else:
                                                            value_127 = int(value_127)
                                                        value_128 = int(value_127) & ((1 << 64) - 1)
                                                        value_129 = local_t2p_l859_766004e18a_5.get()
                                                        if value_129 is None:
                                                            raise PortableFault(1, None)
                                                        value_130 = value_129.get()
                                                        value_131 = local_t2p_l864_9b48ecaf9c_114
                                                        value_132 = value_131 - 1.0
                                                        value_133 = value_132
                                                        if math.isnan(value_133):
                                                            value_133 = 0
                                                        elif math.isinf(value_133):
                                                            value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                                        else:
                                                            value_133 = int(value_133)
                                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                                        if value_134 < 0 or value_134 >= len(value_130.cells):
                                                            raise PortableFault(1, None)
                                                        value_135 = value_130.cells[value_134].get()
                                                        if value_121 is not None:
                                                            raise value_121
                                                        if value_128 < 0 or value_128 >= len(value_122.cells):
                                                            raise PortableFault(1, None)
                                                        value_122.cells[value_128].value = value_135
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_120()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_136():
                                                    nonlocal local_t2p_l860_be2c5d7a16_6, local_t2p_l862_a313879781_27, local_t2p_l864_9b48ecaf9c_114
                                                    try:
                                                        value_137 = local_t2p_l864_9b48ecaf9c_114
                                                        value_138 = value_137 - 1.0
                                                        local_t2p_l864_9b48ecaf9c_114 = value_138
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_136()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_139 = None
                                    try:
                                        value_141 = local_t2p_l859_766004e18a_5.get()
                                        _stmt_stack[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_140 = value_142
                                    except PortableFault as value_143:
                                        value_139 = value_143
                                        value_140 = None
                                    value_144 = local_t2p_l862_a313879781_27
                                    value_145 = value_144
                                    if math.isnan(value_145):
                                        value_145 = 0
                                    elif math.isinf(value_145):
                                        value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                                    else:
                                        value_145 = int(value_145)
                                    value_146 = int(value_145) & ((1 << 64) - 1)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_147 = local_t2p_l861_4b34706d3a_21
                                            if value_147 is None:
                                                raise PortableFault(1, None)
                                            value_148 = value_147.get()
                                            value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                            value_150 = local_t2p_l861_4b34706d3a_21
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150.get()
                                            value_152 = (value_151._fields[1].get() if value_151._addressed & (1 << 1) else value_151._fields[1])
                                            value_153 = local_t2p_l861_4b34706d3a_21
                                            if value_153 is None:
                                                raise PortableFault(1, None)
                                            value_154 = value_153.get()
                                            value_155 = (value_154._fields[2].get() if value_154._addressed & (1 << 2) else value_154._fields[2])
                                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_149, value_152, value_155)
                                            local_t2p_l865_9958778c42_156 = _roots.bind(_Cell(value_156))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_158 = _roots.keep(local_t2p_l865_9958778c42_156)
                                        value_159 = value_158
                                    if value_139 is not None:
                                        raise value_139
                                    if value_146 < 0 or value_146 >= len(value_140.cells):
                                        raise PortableFault(1, None)
                                    value_140.cells[value_146].value = value_159
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_160 = local_t2p_l860_be2c5d7a16_6
                                value_161 = value_160 + 1.0
                                local_t2p_l860_be2c5d7a16_6 = value_161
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
                value_162 = local_t2p_l859_766004e18a_5.get()
                _stmt_stack[-1].append(value_162)
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = len(value_163.cells)
                value_165 = int(value_164) & ((1 << 64) - 1)
                value_166 = float(value_165)
                value_167 = value_166 < 16.0
                if value_167:
                    value_168 = 8.0
                else:
                    value_168 = 128.0
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, value_169)
                _stmt_stack[-1].append(value_170)
                local_t2p_l866_cb98f1d38d_170 = value_170
                _roots.scopes[-1].append(local_t2p_l866_cb98f1d38d_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l867_d5f4830ac0_171 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_173 = local_t2p_l867_d5f4830ac0_171
                            value_174 = local_t2p_l859_766004e18a_5.get()
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174.get()
                            value_176 = len(value_175.cells)
                            value_177 = int(value_176) & ((1 << 64) - 1)
                            value_178 = float(value_177)
                            value_179 = value_173 < value_178
                            value_180 = value_179
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_180:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_181 = local_t2p_l866_cb98f1d38d_170
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = local_t2p_l859_766004e18a_5.get()
                                _stmt_stack[-1].append(value_183)
                                if value_183 is None:
                                    raise PortableFault(1, None)
                                value_184 = value_183.get()
                                _stmt_stack[-1].append(value_184)
                                value_185 = local_t2p_l867_d5f4830ac0_171
                                value_186 = value_185
                                if math.isnan(value_186):
                                    value_186 = 0
                                elif math.isinf(value_186):
                                    value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                                else:
                                    value_186 = int(value_186)
                                value_187 = int(value_186) & ((1 << 64) - 1)
                                if value_187 < 0 or value_187 >= len(value_184.cells):
                                    raise PortableFault(1, None)
                                value_188 = value_184.cells[value_187].get()
                                _stmt_stack[-1].append(value_188)
                                if value_188 is None:
                                    raise PortableFault(1, None)
                                value_189 = value_188.get()
                                _stmt_stack[-1].append(value_189)
                                value_190 = (value_189._fields[0].get() if value_189._addressed & (1 << 0) else value_189._fields[0])
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_182, value_191)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_193 = local_t2p_l867_d5f4830ac0_171
                                value_194 = value_193 + 1.0
                                local_t2p_l867_d5f4830ac0_171 = value_194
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
                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = local_t2p_l859_766004e18a_5.get()
                _stmt_stack[-1].append(value_197)
                value_198 = value_197
                _stmt_stack[-1].append(value_198)
                value_199 = local_t2p_l866_cb98f1d38d_170
                value_200 = value_199
                _stmt_stack[-1].append(value_200)
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, (value_198, value_200,))
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_196, value_202)
                _stmt_stack[-1].append(value_203)
                local_t2p_l868_2819ecb2dc_203 = value_203
                _roots.scopes[-1].append(local_t2p_l868_2819ecb2dc_203)
            except (_Return, _Thrown) as _stmt_error:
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
                value_205 = None
                try:
                    value_207 = local_t2p_l868_2819ecb2dc_203
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207.get()
                    value_206 = value_208
                except PortableFault as value_209:
                    value_205 = value_209
                    value_206 = None
                if value_205 is not None:
                    raise value_205
                value_206._cell(8).value = "Module"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_210 = local_t2p_l868_2819ecb2dc_203
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_212)
                value_213 = fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = "Module"
                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                _stmt_stack[-1].append(value_216)
                state._heap.poll()
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(False)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(False)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(False)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_211, value_214, value_217, value_218, value_219, value_220)
            except (_Return, _Thrown) as _stmt_error:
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
                value_222 = None
                try:
                    value_224 = local_t2p_l868_2819ecb2dc_203
                    if value_224 is None:
                        raise PortableFault(1, None)
                    value_225 = value_224.get()
                    value_223 = value_225
                except PortableFault as value_226:
                    value_222 = value_226
                    value_223 = None
                if value_222 is not None:
                    raise value_222
                value_223._cell(9).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_227 = local_t2p_l868_2819ecb2dc_203
                value_228 = value_227
                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_228,))
                _roots.operands[0].append(value_229)
                return value_229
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

_linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6 = False
def fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6"
    global _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6 = True
    with state._heap.frame(state, (local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l883_04753322ef_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l884_c044311f5f_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l885_4a798794b6_7 = value_7
                _roots.scopes[-1].append(local_t2p_l885_4a798794b6_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l886_1e2d09f06c_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l886_1e2d09f06c_8
                            value_11 = local_t2p_l885_4a798794b6_7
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
                                value_18 = local_t2p_l883_04753322ef_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l885_4a798794b6_7
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l886_1e2d09f06c_8
                                value_25 = value_24
                                if math.isnan(value_25):
                                    value_25 = 0
                                elif math.isinf(value_25):
                                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                else:
                                    value_25 = int(value_25)
                                value_26 = int(value_25) & ((1 << 64) - 1)
                                if value_26 < 0 or value_26 >= len(value_23.cells):
                                    raise PortableFault(1, None)
                                value_27 = value_23.cells[value_26].get()
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_21.cells[value_29].get()
                                value_31 = local_t2p_l884_c044311f5f_1.get()
                                value_32 = value_30 == value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l885_4a798794b6_7
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l886_1e2d09f06c_8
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l886_1e2d09f06c_8
                                value_40 = value_39 + 1.0
                                local_t2p_l886_1e2d09f06c_8 = value_40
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
                value_41 = -(1.0)
                return value_41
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

_linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640 = False
def fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, local_t2p_l893_e4f1de5e53_0, local_t2p_l894_2801a66eb1_1, local_t2p_l895_a5e669fba9_2, local_t2p_l896_cb333022e9_3):
    "Generated function: fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640"
    global _linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640 = True
    with state._heap.frame(state, (local_t2p_l893_e4f1de5e53_0, local_t2p_l894_2801a66eb1_1, local_t2p_l895_a5e669fba9_2, local_t2p_l896_cb333022e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l893_e4f1de5e53_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l894_2801a66eb1_1.get()
                value_9 = value_8
                value_10 = local_t2p_l895_a5e669fba9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l896_cb333022e9_3.get()
                value_13 = value_12
                value_14 = False
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l897_3dd52b6d85_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l897_3dd52b6d85_15)
                    value_18 = value_17
                value_19 = value_18
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l898_3a443874b5_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l898_3a443874b5_20)
                    value_23 = value_22
                value_24 = value_23
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (value_9, value_11, value_13, value_14, value_19, value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = value_27
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_28,))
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

_linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5 = False
def fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5(state, local_t2p_l930_8fc8a77fd2_0, local_t2p_l931_ee078de018_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5"
    global _linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5 = True
    with state._heap.frame(state, (local_t2p_l930_8fc8a77fd2_0, local_t2p_l931_ee078de018_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l930_8fc8a77fd2_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                value_6 = _storage._copy_3d23029fde3656(value_5, False)
                local_t2p_l932_91bedf4b7a_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l930_8fc8a77fd2_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                local_t2p_l933_33669da8e1_10 = value_10
                _roots.scopes[-1].append(local_t2p_l933_33669da8e1_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l933_33669da8e1_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                local_t2p_l934_aad8be63d6_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_18 = local_t2p_l932_91bedf4b7a_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._read_tag_3d23029fde3656(value_18, _roots.operands[-1])
                value_20 = value_19 == 0
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l934_aad8be63d6_16
                    value_23 = local_t2p_l932_91bedf4b7a_6.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23.tag != 1:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = len(value_25.cells)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    value_28 = float(value_27)
                    value_29 = value_28 * 2.0
                    value_30 = value_22 > value_29
                    value_21 = value_30
                if value_21:
                    with _roots.heap.scope_context:
                        try:
                            local_t2p_l935_a115a2bb49_30 = 16.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_32 = local_t2p_l935_a115a2bb49_30
                                    value_33 = local_t2p_l934_aad8be63d6_16
                                    value_34 = value_32 < value_33
                                    value_35 = value_34
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_35:
                                    break
                                try:
                                    try:
                                        value_36 = local_t2p_l935_a115a2bb49_30
                                        value_37 = value_36 * 2.0
                                        local_t2p_l935_a115a2bb49_30 = value_37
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
                                    value_38 = _Vector([], 0)
                                    local_t2p_l936_06c9f58fca_38 = _roots.bind(_Cell(value_38))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_40 = _roots.keep(local_t2p_l936_06c9f58fca_38)
                                value_41 = value_40
                            local_t2p_l937_05a72c8605_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l938_4acf75f896_42 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_44 = local_t2p_l938_4acf75f896_42
                                        value_45 = local_t2p_l935_a115a2bb49_30
                                        value_46 = value_44 < value_45
                                        value_47 = value_46
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_47:
                                        break
                                    try:
                                        def value_48():
                                            nonlocal local_t2p_l934_aad8be63d6_16, local_t2p_l935_a115a2bb49_30, local_t2p_l938_4acf75f896_42
                                            with _roots.heap.statement_context:
                                                value_49 = local_t2p_l937_05a72c8605_41.get()
                                                _stmt_stack[-1].append(value_49)
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = -(1.0)
                                                value_52 = value_50.capacity
                                                try:
                                                    value_50.cells.append(_Cell(value_51))
                                                    value_53 = len(value_50.cells)
                                                    value_50.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                                    if value_50.capacity != value_52:
                                                        value_50.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_48()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_54():
                                            nonlocal local_t2p_l934_aad8be63d6_16, local_t2p_l935_a115a2bb49_30, local_t2p_l938_4acf75f896_42
                                            try:
                                                value_55 = local_t2p_l938_4acf75f896_42
                                                value_56 = value_55 + 1.0
                                                local_t2p_l938_4acf75f896_42 = value_56
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_54()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l937_05a72c8605_41.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                            _stmt_stack[-1].append(value_58)
                            with _roots.heap.scope_context:
                                try:
                                    value_59 = _Vector([], 0)
                                    local_t2p_l939_cbe7f05893_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = _roots.keep(local_t2p_l939_cbe7f05893_59)
                                value_62 = value_61
                            value_63 = value_62
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(1, (value_58, value_63,))
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l932_91bedf4b7a_6.value = _storage._store_3d23029fde3656(local_t2p_l932_91bedf4b7a_6.value, value_64)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_65 = None
                            try:
                                value_67 = local_t2p_l930_8fc8a77fd2_0.get()
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                value_66 = value_68
                            except PortableFault as value_69:
                                value_65 = value_69
                                value_66 = None
                            value_70 = local_t2p_l932_91bedf4b7a_6.get()
                            value_71 = _storage._copy_3d23029fde3656(value_70, False)
                            if value_65 is not None:
                                raise value_65
                            value_66._cell(4).value = _storage._store_3d23029fde3656(value_66._cell(4).value, value_71)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_72 = local_t2p_l932_91bedf4b7a_6.get()
                if value_72.tag != 1:
                    raise PortableFault(1, None)
                value_73 = value_72._read(0)
                local_t2p_l940_d44095e315_73 = value_73
                _roots.scopes[-1].append(local_t2p_l940_d44095e315_73)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_75 = local_t2p_l932_91bedf4b7a_6.get()
                if value_75.tag != 1:
                    raise PortableFault(1, None)
                value_76 = value_75._read(1)
                local_t2p_l941_c4eb588b19_76 = value_76
                _roots.scopes[-1].append(local_t2p_l941_c4eb588b19_76)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_78 = local_t2p_l940_d44095e315_73
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = len(value_79.cells)
                value_81 = int(value_80) & ((1 << 64) - 1)
                value_82 = float(value_81)
                local_t2p_l942_ac09700e8a_82 = value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_84 = local_t2p_l941_c4eb588b19_76
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    value_86 = len(value_85.cells)
                    value_87 = int(value_86) & ((1 << 64) - 1)
                    value_88 = float(value_87)
                    local_t2p_l943_4bfd2f2df0_88 = value_88
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_90 = local_t2p_l943_4bfd2f2df0_88
                            value_91 = local_t2p_l934_aad8be63d6_16
                            value_92 = value_90 < value_91
                            value_93 = value_92
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_93:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l933_33669da8e1_10
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l943_4bfd2f2df0_88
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
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                _stmt_stack[-1].append(value_101)
                                value_102 = _storage._copy_722c8d56560652(value_101, False)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l942_ac09700e8a_82
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, value_103, value_105)
                                value_107 = local_t2p_l942_ac09700e8a_82
                                if value_107 == 0.0:
                                    value_108 = float('nan')
                                else:
                                    try:
                                        value_108 = math.fmod(value_106, value_107)
                                    except ValueError:
                                        value_108 = float('nan')
                                local_t2p_l944_216d3a158f_108 = value_108
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_110 = local_t2p_l940_d44095e315_73
                                if value_110 is None:
                                    raise PortableFault(1, None)
                                value_111 = value_110.get()
                                value_112 = local_t2p_l944_216d3a158f_108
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
                                local_t2p_l945_8ae1cd3c16_115 = value_115
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l945_8ae1cd3c16_115
                                value_118 = value_117 < 0.0
                                if value_118:
                                    with _roots.heap.statement_context:
                                        value_119 = local_t2p_l941_c4eb588b19_76
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = local_t2p_l943_4bfd2f2df0_88
                                        value_122 = value_120.capacity
                                        try:
                                            value_120.cells.append(_Cell(value_121))
                                            value_123 = len(value_120.cells)
                                            value_120.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                            if value_120.capacity != value_122:
                                                value_120.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    with _roots.heap.statement_context:
                                        value_124 = local_t2p_l941_c4eb588b19_76
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = local_t2p_l941_c4eb588b19_76
                                        if value_126 is None:
                                            raise PortableFault(1, None)
                                        value_127 = value_126.get()
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = local_t2p_l945_8ae1cd3c16_115
                                        value_129 = value_128
                                        if math.isnan(value_129):
                                            value_129 = 0
                                        elif math.isinf(value_129):
                                            value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                        else:
                                            value_129 = int(value_129)
                                        value_130 = int(value_129) & ((1 << 64) - 1)
                                        if value_130 < 0 or value_130 >= len(value_127.cells):
                                            raise PortableFault(1, None)
                                        value_131 = value_127.cells[value_130].get()
                                        value_132 = value_125.capacity
                                        try:
                                            value_125.cells.append(_Cell(value_131))
                                            value_133 = len(value_125.cells)
                                            value_125.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                                            if value_125.capacity != value_132:
                                                value_125.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        value_134 = None
                                        try:
                                            value_136 = local_t2p_l941_c4eb588b19_76
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            value_135 = value_137
                                        except PortableFault as value_138:
                                            value_134 = value_138
                                            value_135 = None
                                        value_139 = local_t2p_l945_8ae1cd3c16_115
                                        value_140 = value_139
                                        if math.isnan(value_140):
                                            value_140 = 0
                                        elif math.isinf(value_140):
                                            value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                        else:
                                            value_140 = int(value_140)
                                        value_141 = int(value_140) & ((1 << 64) - 1)
                                        value_142 = local_t2p_l943_4bfd2f2df0_88
                                        if value_134 is not None:
                                            raise value_134
                                        if value_141 < 0 or value_141 >= len(value_135.cells):
                                            raise PortableFault(1, None)
                                        value_135.cells[value_141].value = value_142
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
                                value_143 = None
                                try:
                                    value_145 = local_t2p_l940_d44095e315_73
                                    if value_145 is None:
                                        raise PortableFault(1, None)
                                    value_146 = value_145.get()
                                    value_144 = value_146
                                except PortableFault as value_147:
                                    value_143 = value_147
                                    value_144 = None
                                value_148 = local_t2p_l944_216d3a158f_108
                                value_149 = value_148
                                if math.isnan(value_149):
                                    value_149 = 0
                                elif math.isinf(value_149):
                                    value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                else:
                                    value_149 = int(value_149)
                                value_150 = int(value_149) & ((1 << 64) - 1)
                                value_151 = local_t2p_l943_4bfd2f2df0_88
                                if value_143 is not None:
                                    raise value_143
                                if value_150 < 0 or value_150 >= len(value_144.cells):
                                    raise PortableFault(1, None)
                                value_144.cells[value_150].value = value_151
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
                                value_152 = local_t2p_l943_4bfd2f2df0_88
                                value_153 = value_152 + 1.0
                                local_t2p_l943_4bfd2f2df0_88 = value_153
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
                value_154 = local_t2p_l940_d44095e315_73
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154.get()
                _stmt_stack[-1].append(value_155)
                value_156 = local_t2p_l931_ee078de018_1.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = local_t2p_l942_ac09700e8a_82
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, value_158, value_160)
                value_162 = local_t2p_l942_ac09700e8a_82
                if value_162 == 0.0:
                    value_163 = float('nan')
                else:
                    try:
                        value_163 = math.fmod(value_161, value_162)
                    except ValueError:
                        value_163 = float('nan')
                value_164 = value_163
                if math.isnan(value_164):
                    value_164 = 0
                elif math.isinf(value_164):
                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                else:
                    value_164 = int(value_164)
                value_165 = int(value_164) & ((1 << 64) - 1)
                if value_165 < 0 or value_165 >= len(value_155.cells):
                    raise PortableFault(1, None)
                value_166 = value_155.cells[value_165].get()
                local_t2p_l946_98d75d0a2a_166 = value_166
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l946_98d75d0a2a_166
                value_169 = value_168 < 0.0
                if value_169:
                    try:
                        value_170 = -(1.0)
                        return value_170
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
                value_171 = local_t2p_l941_c4eb588b19_76
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171.get()
                value_173 = local_t2p_l946_98d75d0a2a_166
                value_174 = value_173
                if math.isnan(value_174):
                    value_174 = 0
                elif math.isinf(value_174):
                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                else:
                    value_174 = int(value_174)
                value_175 = int(value_174) & ((1 << 64) - 1)
                if value_175 < 0 or value_175 >= len(value_172.cells):
                    raise PortableFault(1, None)
                value_176 = value_172.cells[value_175].get()
                local_t2p_l947_dfaeb78d22_176 = value_176
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_178 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_178:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_179 = local_t2p_l933_33669da8e1_10
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    value_181 = local_t2p_l947_dfaeb78d22_176
                                    value_182 = value_181
                                    if math.isnan(value_182):
                                        value_182 = 0
                                    elif math.isinf(value_182):
                                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                    else:
                                        value_182 = int(value_182)
                                    value_183 = int(value_182) & ((1 << 64) - 1)
                                    if value_183 < 0 or value_183 >= len(value_180.cells):
                                        raise PortableFault(1, None)
                                    value_184 = value_180.cells[value_183].get()
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    value_186 = (value_185._fields[0].get() if value_185._addressed & (1 << 0) else value_185._fields[0])
                                    value_187 = _storage._copy_722c8d56560652(value_186, False)
                                    local_t2p_l948_6a49b6293e_187 = value_187
                                    _roots.scopes[-1].append(local_t2p_l948_6a49b6293e_187)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l931_ee078de018_1.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _storage._read_tag_722c8d56560652(value_189, _roots.operands[-1])
                                    value_191 = value_190 == 4
                                    value_192 = value_191
                                    if value_191:
                                        value_193 = local_t2p_l948_6a49b6293e_187
                                        value_194 = _storage._read_tag_722c8d56560652(value_193, _roots.operands[-1])
                                        value_195 = value_194 == 4
                                        value_192 = value_195
                                    value_196 = value_192
                                    if value_192:
                                        value_197 = local_t2p_l948_6a49b6293e_187
                                        if value_197.tag != 4:
                                            raise PortableFault(1, None)
                                        value_198 = value_197._read(0)
                                        value_199 = local_t2p_l931_ee078de018_1.get()
                                        _stmt_stack[-1].append(value_199)
                                        if value_199.tag != 4:
                                            raise PortableFault(1, None)
                                        value_200 = value_199._read(0)
                                        value_201 = value_198 == value_200
                                        value_196 = value_201
                                    if value_196:
                                        def value_202():
                                            nonlocal local_t2p_l934_aad8be63d6_16, local_t2p_l942_ac09700e8a_82, local_t2p_l946_98d75d0a2a_166, local_t2p_l947_dfaeb78d22_176
                                            with _roots.heap.statement_context:
                                                value_203 = local_t2p_l947_dfaeb78d22_176
                                                return (value_203,)
                                        _forwarded = value_202()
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
                                    value_204 = local_t2p_l931_ee078de018_1.get()
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _storage._read_tag_722c8d56560652(value_204, _roots.operands[-1])
                                    value_206 = value_205 == 6
                                    value_207 = value_206
                                    if value_206:
                                        value_208 = local_t2p_l948_6a49b6293e_187
                                        value_209 = _storage._read_tag_722c8d56560652(value_208, _roots.operands[-1])
                                        value_210 = value_209 == 6
                                        value_207 = value_210
                                    value_211 = value_207
                                    if value_207:
                                        value_212 = local_t2p_l948_6a49b6293e_187
                                        if value_212.tag != 6:
                                            raise PortableFault(1, None)
                                        value_213 = value_212._read(0)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = local_t2p_l931_ee078de018_1.get()
                                        _stmt_stack[-1].append(value_214)
                                        if value_214.tag != 6:
                                            raise PortableFault(1, None)
                                        value_215 = value_214._read(0)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = _reference_identity(value_213) == _reference_identity(value_215)
                                        value_211 = value_216
                                    if value_211:
                                        def value_217():
                                            nonlocal local_t2p_l934_aad8be63d6_16, local_t2p_l942_ac09700e8a_82, local_t2p_l946_98d75d0a2a_166, local_t2p_l947_dfaeb78d22_176
                                            with _roots.heap.statement_context:
                                                value_218 = local_t2p_l947_dfaeb78d22_176
                                                return (value_218,)
                                        _forwarded = value_217()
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
                                    value_219 = local_t2p_l947_dfaeb78d22_176
                                    value_220 = local_t2p_l946_98d75d0a2a_166
                                    value_221 = value_219 == value_220
                                    if value_221:
                                        def value_222():
                                            nonlocal local_t2p_l934_aad8be63d6_16, local_t2p_l942_ac09700e8a_82, local_t2p_l946_98d75d0a2a_166, local_t2p_l947_dfaeb78d22_176
                                            with _roots.heap.statement_context:
                                                value_223 = -(1.0)
                                                return (value_223,)
                                        _forwarded = value_222()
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
                                    value_224 = local_t2p_l941_c4eb588b19_76
                                    if value_224 is None:
                                        raise PortableFault(1, None)
                                    value_225 = value_224.get()
                                    value_226 = local_t2p_l947_dfaeb78d22_176
                                    value_227 = value_226
                                    if math.isnan(value_227):
                                        value_227 = 0
                                    elif math.isinf(value_227):
                                        value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                                    else:
                                        value_227 = int(value_227)
                                    value_228 = int(value_227) & ((1 << 64) - 1)
                                    if value_228 < 0 or value_228 >= len(value_225.cells):
                                        raise PortableFault(1, None)
                                    value_229 = value_225.cells[value_228].get()
                                    local_t2p_l947_dfaeb78d22_176 = value_229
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc = False
def fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc"
    global _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc = True
    with state._heap.frame(state, (local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _descriptor_index.get_from(local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1056_07a6cac437_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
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
                value_8 = local_t2p_l1056_07a6cac437_0.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                value_12 = _storage._copy_bd2038ed2e069f(value_11, False)
                local_t2p_l1059_28710943fe_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1059_28710943fe_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1059_28710943fe_12
                value_15 = _storage._read_tag_bd2038ed2e069f(value_14, _roots.operands[-1])
                value_16 = value_15 == 1
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1056_07a6cac437_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1057_38a370793d_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1058_45c2ad1b1e_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9(state, value_19, value_22, value_25)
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
                value_27 = local_t2p_l1059_28710943fe_12
                value_28 = _storage._read_tag_bd2038ed2e069f(value_27, _roots.operands[-1])
                value_29 = value_28 == 30
                value_30 = value_29
                if value_29:
                    value_31 = local_t2p_l1057_38a370793d_1.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                    value_33 = value_32 == 4
                    value_30 = value_33
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1059_28710943fe_12
                        if value_34.tag != 30:
                            raise PortableFault(1, None)
                        value_35 = value_34._read(1)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l1057_38a370793d_1.get()
                        _stmt_stack[-1].append(value_37)
                        if value_37.tag != 4:
                            raise PortableFault(1, None)
                        value_38 = value_37._read(0)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_36, value_39)
                        local_t2p_l1060_b52a25be5c_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l1060_b52a25be5c_40
                        value_43 = value_42 < 0.0
                        if value_43:
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_45)
                            state._heap.poll()
                            value_44 = value_45
                        else:
                            value_46 = local_t2p_l1059_28710943fe_12
                            if value_46.tag != 30:
                                raise PortableFault(1, None)
                            value_47 = value_46._read(0)
                            _stmt_stack[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l1060_b52a25be5c_40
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
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(False)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_53, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_44 = value_55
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
                value_56 = local_t2p_l1059_28710943fe_12
                value_57 = _storage._read_tag_bd2038ed2e069f(value_56, _roots.operands[-1])
                value_58 = value_57 == 3
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l1057_38a370793d_1.get()
                    _stmt_stack[-1].append(value_60)
                    value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                    value_62 = value_61 == 4
                    value_59 = value_62
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l1057_38a370793d_1.get()
                        _stmt_stack[-1].append(value_63)
                        if value_63.tag != 4:
                            raise PortableFault(1, None)
                        value_64 = value_63._read(0)
                        value_65 = value_64 == "length"
                        if value_65:
                            _stmt_stack.append([])
                            try:
                                value_66 = local_t2p_l1059_28710943fe_12
                                if value_66.tag != 3:
                                    raise PortableFault(1, None)
                                value_67 = value_66._read(2)
                                _stmt_stack[-1].append(value_67)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                                value_70 = value_69
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                                _stmt_stack[-1].append(value_71)
                                state._heap.poll()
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
                        value_72 = local_t2p_l1057_38a370793d_1.get()
                        _stmt_stack[-1].append(value_72)
                        if value_72.tag != 4:
                            raise PortableFault(1, None)
                        value_73 = value_72._read(0)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_74)
                        local_t2p_l1061_5e89641294_75 = value_75
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l1061_5e89641294_75
                        value_78 = value_77 >= 0.0
                        value_79 = value_78
                        if value_78:
                            value_80 = local_t2p_l1061_5e89641294_75
                            value_81 = local_t2p_l1059_28710943fe_12
                            if value_81.tag != 3:
                                raise PortableFault(1, None)
                            value_82 = value_81._read(0)
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_80 < value_86
                            value_79 = value_87
                        value_88 = value_79
                        if value_79:
                            value_89 = local_t2p_l1059_28710943fe_12
                            if value_89.tag != 3:
                                raise PortableFault(1, None)
                            value_90 = value_89._read(1)
                            _stmt_stack[-1].append(value_90)
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l1061_5e89641294_75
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
                            value_88 = value_95
                        if value_88:
                            try:
                                value_96 = local_t2p_l1059_28710943fe_12
                                if value_96.tag != 3:
                                    raise PortableFault(1, None)
                                value_97 = value_96._read(0)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                value_99 = local_t2p_l1061_5e89641294_75
                                value_100 = value_99
                                if math.isnan(value_100):
                                    value_100 = 0
                                elif math.isinf(value_100):
                                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                else:
                                    value_100 = int(value_100)
                                value_101 = int(value_100) & ((1 << 64) - 1)
                                if value_101 < 0 or value_101 >= len(value_98.cells):
                                    raise PortableFault(1, None)
                                value_102 = value_98.cells[value_101].get()
                                value_103 = _storage._copy_722c8d56560652(value_102, False)
                                _roots.operands[0].append(value_103)
                                return value_103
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
                value_104 = local_t2p_l1059_28710943fe_12
                value_105 = _storage._read_tag_bd2038ed2e069f(value_104, _roots.operands[-1])
                value_106 = value_105 == 33
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l1059_28710943fe_12
                        if value_107.tag != 33:
                            raise PortableFault(1, None)
                        value_108 = value_107._read(0)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l1057_38a370793d_1.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_109, value_112)
                        local_t2p_l1062_6b4fc901c6_113 = value_113
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l1062_6b4fc901c6_113
                        value_116 = -(2.0)
                        value_117 = value_115 != value_116
                        if value_117:
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l1059_28710943fe_12
                                if value_118.tag != 33:
                                    raise PortableFault(1, None)
                                value_119 = value_118._read(0)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l1062_6b4fc901c6_113
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, value_120, value_122)
                                _stmt_stack[-1].append(value_123)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_124 = local_t2p_l1056_07a6cac437_0.get()
                if value_124.tag != 7:
                    raise PortableFault(1, None)
                value_125 = value_124._read(0)
                local_t2p_l1063_0832bcb60b_125 = _roots.bind(_Cell(value_125))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_127 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_127:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l1063_0832bcb60b_125.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l1057_38a370793d_1.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _storage._copy_722c8d56560652(value_130, False)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_129, value_132)
                                    local_t2p_l1064_86bb99a3f7_133 = value_133
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_135 = local_t2p_l1064_86bb99a3f7_133
                                    value_136 = value_135 >= 0.0
                                    if value_136:
                                        def value_137():
                                            nonlocal local_t2p_l1064_86bb99a3f7_133
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_138 = local_t2p_l1063_0832bcb60b_125.get()
                                                    if value_138 is None:
                                                        raise PortableFault(1, None)
                                                    value_139 = value_138.get()
                                                    value_140 = (value_139._fields[3].get() if value_139._addressed & (1 << 3) else value_139._fields[3])
                                                    if value_140 is None:
                                                        raise PortableFault(1, None)
                                                    value_141 = value_140.get()
                                                    value_142 = local_t2p_l1064_86bb99a3f7_133
                                                    value_143 = value_142
                                                    if math.isnan(value_143):
                                                        value_143 = 0
                                                    elif math.isinf(value_143):
                                                        value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                                                    else:
                                                        value_143 = int(value_143)
                                                    value_144 = int(value_143) & ((1 << 64) - 1)
                                                    if value_144 < 0 or value_144 >= len(value_141.cells):
                                                        raise PortableFault(1, None)
                                                    value_145 = value_141.cells[value_144].get()
                                                    local_t2p_l1065_b6437e2bdf_145 = value_145
                                                    _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_145)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_147 = local_t2p_l1065_b6437e2bdf_145
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = (value_148._fields[8].get() if value_148._addressed & (1 << 8) else value_148._fields[8])
                                                    value_150 = value_149 == ""
                                                    value_151 = value_150
                                                    if value_150:
                                                        value_152 = local_t2p_l1065_b6437e2bdf_145
                                                        if value_152 is None:
                                                            raise PortableFault(1, None)
                                                        value_153 = value_152.get()
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = (value_153._fields[4].get() if value_153._addressed & (1 << 4) else value_153._fields[4])
                                                        value_155 = not (value_154)
                                                        value_151 = value_155
                                                    value_156 = value_151
                                                    if value_151:
                                                        value_157 = local_t2p_l1063_0832bcb60b_125.get()
                                                        _stmt_stack[-1].append(value_157)
                                                        if value_157 is None:
                                                            raise PortableFault(1, None)
                                                        value_158 = value_157.get()
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = (value_158._fields[6].get() if value_158._addressed & (1 << 6) else value_158._fields[6])
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = _storage._read_tag_bd2038ed2e069f(value_159, _roots.operands[-1])
                                                        value_161 = value_160 != 31
                                                        value_156 = value_161
                                                    if value_156:
                                                        with _roots.heap.statement_context:
                                                            value_162 = local_t2p_l1065_b6437e2bdf_145
                                                            if value_162 is None:
                                                                raise PortableFault(1, None)
                                                            value_163 = value_162.get()
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _storage._copy_722c8d56560652(value_164, False)
                                                            _stmt_stack[-1].append(value_165)
                                                            _roots.operands[0].append(value_165)
                                                            return (value_165,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_166 = local_t2p_l1065_b6437e2bdf_145
                                                    if value_166 is None:
                                                        raise PortableFault(1, None)
                                                    value_167 = value_166.get()
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = (value_167._fields[8].get() if value_167._addressed & (1 << 8) else value_167._fields[8])
                                                    value_169 = value_168 != ""
                                                    if value_169:
                                                        with _roots.heap.statement_context:
                                                            value_170 = local_t2p_l1063_0832bcb60b_125.get()
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = local_t2p_l1065_b6437e2bdf_145
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_171, value_173)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_175 = local_t2p_l1065_b6437e2bdf_145
                                                    if value_175 is None:
                                                        raise PortableFault(1, None)
                                                    value_176 = value_175.get()
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = (value_176._fields[8].get() if value_176._addressed & (1 << 8) else value_176._fields[8])
                                                    value_178 = value_177 != ""
                                                    if value_178:
                                                        with _roots.heap.statement_context:
                                                            value_179 = local_t2p_l1065_b6437e2bdf_145
                                                            if value_179 is None:
                                                                raise PortableFault(1, None)
                                                            value_180 = value_179.get()
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = (value_180._fields[8].get() if value_180._addressed & (1 << 8) else value_180._fields[8])
                                                            value_182 = value_181 + " needs its original builtin value protocol"
                                                            value_183 = "t2p: " + value_182
                                                            value_184 = _Cell(value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            _roots.operands[0].append(value_185)
                                                            return (value_185,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_186 = local_t2p_l1065_b6437e2bdf_145
                                                    if value_186 is None:
                                                        raise PortableFault(1, None)
                                                    value_187 = value_186.get()
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = (value_187._fields[4].get() if value_187._addressed & (1 << 4) else value_187._fields[4])
                                                    value_189 = not (value_188)
                                                    if value_189:
                                                        with _roots.heap.statement_context:
                                                            value_190 = local_t2p_l1063_0832bcb60b_125.get()
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = local_t2p_l1065_b6437e2bdf_145
                                                            value_193 = _Cell(value_192)
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_191, value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            _roots.operands[0].append(value_194)
                                                            return (value_194,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_195 = local_t2p_l1065_b6437e2bdf_145
                                                    if value_195 is None:
                                                        raise PortableFault(1, None)
                                                    value_196 = value_195.get()
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = (value_196._fields[2].get() if value_196._addressed & (1 << 2) else value_196._fields[2])
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = _storage._read_tag_722c8d56560652(value_197, _roots.operands[-1])
                                                    value_199 = value_198 == 0
                                                    if value_199:
                                                        with _roots.heap.statement_context:
                                                            value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_200)
                                                            state._heap.poll()
                                                            _roots.operands[0].append(value_200)
                                                            return (value_200,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_201 = local_t2p_l1065_b6437e2bdf_145
                                                    if value_201 is None:
                                                        raise PortableFault(1, None)
                                                    value_202 = value_201.get()
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = (value_202._fields[2].get() if value_202._addressed & (1 << 2) else value_202._fields[2])
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = _storage._copy_722c8d56560652(value_203, False)
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = _Cell(value_204)
                                                    _stmt_stack[-1].append(value_205)
                                                    value_206 = local_t2p_l1058_45c2ad1b1e_2.get()
                                                    _stmt_stack[-1].append(value_206)
                                                    value_207 = _storage._copy_722c8d56560652(value_206, False)
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = _Cell(value_207)
                                                    _stmt_stack[-1].append(value_208)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_209 = _Vector([], 0)
                                                            local_t2p_l1066_a9cef2f0ee_209 = _roots.bind(_Cell(value_209))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_211 = _roots.keep(local_t2p_l1066_a9cef2f0ee_209)
                                                        value_212 = value_211
                                                    value_213 = _Cell(value_212)
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_205, value_208, value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    _roots.operands[0].append(value_214)
                                                    return (value_214,)
                                        _forwarded = value_137()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_215 = local_t2p_l1063_0832bcb60b_125.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    local_t2p_l1067_c3e4b71e2a_217 = _roots.bind(_Cell(value_217))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_219 = local_t2p_l1067_c3e4b71e2a_217.get()
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _storage._read_tag_722c8d56560652(value_219, _roots.operands[-1])
                                    value_221 = value_220 != 7
                                    if value_221:
                                        def value_222():
                                            nonlocal local_t2p_l1064_86bb99a3f7_133
                                            _stmt_stack.append([])
                                            try:
                                                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_223)
                                                state._heap.poll()
                                                _roots.operands[0].append(value_223)
                                                return (value_223,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_222()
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
                                    value_224 = local_t2p_l1067_c3e4b71e2a_217.get()
                                    if value_224.tag != 7:
                                        raise PortableFault(1, None)
                                    value_225 = value_224._read(0)
                                    local_t2p_l1063_0832bcb60b_125.value = value_225
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_226 = local_t2p_l1063_0832bcb60b_125.get()
                                    if value_226 is None:
                                        raise PortableFault(1, None)
                                    value_227 = value_226.get()
                                    value_228 = (value_227._fields[6].get() if value_227._addressed & (1 << 6) else value_227._fields[6])
                                    value_229 = _storage._copy_bd2038ed2e069f(value_228, False)
                                    local_t2p_l1068_9c6f4a6a20_229 = value_229
                                    _roots.scopes[-1].append(local_t2p_l1068_9c6f4a6a20_229)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_231 = local_t2p_l1068_9c6f4a6a20_229
                                    value_232 = _storage._read_tag_bd2038ed2e069f(value_231, _roots.operands[-1])
                                    value_233 = value_232 == 3
                                    value_234 = value_233
                                    if not value_233:
                                        value_235 = local_t2p_l1068_9c6f4a6a20_229
                                        value_236 = _storage._read_tag_bd2038ed2e069f(value_235, _roots.operands[-1])
                                        value_237 = value_236 == 30
                                        value_234 = value_237
                                    value_238 = value_234
                                    if not value_234:
                                        value_239 = local_t2p_l1068_9c6f4a6a20_229
                                        value_240 = _storage._read_tag_bd2038ed2e069f(value_239, _roots.operands[-1])
                                        value_241 = value_240 == 1
                                        value_238 = value_241
                                    value_242 = value_238
                                    if not value_238:
                                        value_243 = local_t2p_l1068_9c6f4a6a20_229
                                        value_244 = _storage._read_tag_bd2038ed2e069f(value_243, _roots.operands[-1])
                                        value_245 = value_244 == 33
                                        value_242 = value_245
                                    if value_242:
                                        def value_246():
                                            nonlocal local_t2p_l1064_86bb99a3f7_133
                                            _stmt_stack.append([])
                                            try:
                                                value_247 = local_t2p_l1067_c3e4b71e2a_217.get()
                                                _stmt_stack[-1].append(value_247)
                                                value_248 = _storage._copy_722c8d56560652(value_247, False)
                                                _stmt_stack[-1].append(value_248)
                                                value_249 = _Cell(value_248)
                                                _stmt_stack[-1].append(value_249)
                                                value_250 = local_t2p_l1057_38a370793d_1.get()
                                                _stmt_stack[-1].append(value_250)
                                                value_251 = _storage._copy_722c8d56560652(value_250, False)
                                                _stmt_stack[-1].append(value_251)
                                                value_252 = _Cell(value_251)
                                                _stmt_stack[-1].append(value_252)
                                                value_253 = local_t2p_l1058_45c2ad1b1e_2.get()
                                                _stmt_stack[-1].append(value_253)
                                                value_254 = _storage._copy_722c8d56560652(value_253, False)
                                                _stmt_stack[-1].append(value_254)
                                                value_255 = _Cell(value_254)
                                                _stmt_stack[-1].append(value_255)
                                                value_256 = fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_249, value_252, value_255)
                                                _stmt_stack[-1].append(value_256)
                                                _roots.operands[0].append(value_256)
                                                return (value_256,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_246()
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

_linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e = False
def fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e(state, local_t2p_l1196_a0afc2fcaa_0, local_t2p_l1197_7d28133d04_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e"
    global _linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e = True
    with state._heap.frame(state, (local_t2p_l1196_a0afc2fcaa_0, local_t2p_l1197_7d28133d04_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l1196_a0afc2fcaa_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                value_6 = _storage._copy_bd2038ed2e069f(value_5, False)
                local_t2p_l1198_5d4ea10ee2_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1198_5d4ea10ee2_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_bd2038ed2e069f(value_8, _roots.operands[-1])
                value_10 = value_9 != 3
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: missing array resize storage")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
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
                        value_13 = -(1.0)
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
            try:
                value_14 = -(1.0)
                local_t2p_l1199_490996e109_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_16 = local_t2p_l1197_7d28133d04_1.get()
                value_17 = local_t2p_l1198_5d4ea10ee2_6.get()
                _stmt_stack[-1].append(value_17)
                if value_17.tag != 3:
                    raise PortableFault(1, None)
                value_18 = value_17._read(2)
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = value_16 < value_20
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l1198_5d4ea10ee2_6.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22.tag != 3:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(2)
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                        if value_25:
                            with _roots.heap.statement_context:
                                try:
                                    value_26 = local_t2p_l1197_7d28133d04_1.get()
                                    local_t2p_l1200_450631a926_26 = value_26
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_28 = local_t2p_l1200_450631a926_26
                                            value_29 = local_t2p_l1198_5d4ea10ee2_6.get()
                                            if value_29.tag != 3:
                                                raise PortableFault(1, None)
                                            value_30 = value_29._read(0)
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            value_32 = len(value_31.cells)
                                            value_33 = int(value_32) & ((1 << 64) - 1)
                                            value_34 = float(value_33)
                                            value_35 = value_28 < value_34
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
                                                nonlocal local_t2p_l1199_490996e109_14, local_t2p_l1200_450631a926_26
                                                with _roots.heap.statement_context:
                                                    value_38 = local_t2p_l1198_5d4ea10ee2_6.get()
                                                    _stmt_stack[-1].append(value_38)
                                                    if value_38.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_39 = value_38._read(1)
                                                    _stmt_stack[-1].append(value_39)
                                                    if value_39 is None:
                                                        raise PortableFault(1, None)
                                                    value_40 = value_39.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = local_t2p_l1200_450631a926_26
                                                    value_42 = value_41
                                                    if math.isnan(value_42):
                                                        value_42 = 0
                                                    elif math.isinf(value_42):
                                                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                                    else:
                                                        value_42 = int(value_42)
                                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                                    if value_43 < 0 or value_43 >= len(value_40.cells):
                                                        raise PortableFault(1, None)
                                                    value_44 = value_40.cells[value_43].get()
                                                    if value_44:
                                                        try:
                                                            value_45 = local_t2p_l1200_450631a926_26
                                                            local_t2p_l1199_490996e109_14 = value_45
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_37()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_46():
                                                nonlocal local_t2p_l1199_490996e109_14, local_t2p_l1200_450631a926_26
                                                try:
                                                    value_47 = local_t2p_l1200_450631a926_26
                                                    value_48 = value_47 + 1.0
                                                    local_t2p_l1200_450631a926_26 = value_48
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_46()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l1201_bfcf2f5176_48 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_50 = local_t2p_l1201_bfcf2f5176_48
                                    value_51 = local_t2p_l1196_a0afc2fcaa_0.get()
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_55 = len(value_54.cells)
                                    value_56 = int(value_55) & ((1 << 64) - 1)
                                    value_57 = float(value_56)
                                    value_58 = value_50 < value_57
                                    value_59 = value_58
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_59:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_60 = local_t2p_l1196_a0afc2fcaa_0.get()
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62.get()
                                            value_64 = local_t2p_l1201_bfcf2f5176_48
                                            value_65 = value_64
                                            if math.isnan(value_65):
                                                value_65 = 0
                                            elif math.isinf(value_65):
                                                value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                            else:
                                                value_65 = int(value_65)
                                            value_66 = int(value_65) & ((1 << 64) - 1)
                                            if value_66 < 0 or value_66 >= len(value_63.cells):
                                                raise PortableFault(1, None)
                                            value_67 = value_63.cells[value_66].get()
                                            local_t2p_l1202_1dbed34ea7_67 = value_67
                                            _roots.scopes[-1].append(local_t2p_l1202_1dbed34ea7_67)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_69 = local_t2p_l1202_1dbed34ea7_67
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _storage._read_tag_722c8d56560652(value_71, _roots.operands[-1])
                                            value_73 = value_72 == 4
                                            if value_73:
                                                value_75 = local_t2p_l1202_1dbed34ea7_67
                                                if value_75 is None:
                                                    raise PortableFault(1, None)
                                                value_76 = value_75.get()
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                _stmt_stack[-1].append(value_77)
                                                if value_77.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_78 = value_77._read(0)
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_79)
                                                value_74 = value_80
                                            else:
                                                value_81 = -(1.0)
                                                value_74 = value_81
                                            local_t2p_l1203_39f90e2dc3_81 = value_74
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_83 = local_t2p_l1203_39f90e2dc3_81
                                            value_84 = local_t2p_l1197_7d28133d04_1.get()
                                            value_85 = value_83 >= value_84
                                            value_86 = value_85
                                            if value_85:
                                                value_87 = local_t2p_l1202_1dbed34ea7_67
                                                if value_87 is None:
                                                    raise PortableFault(1, None)
                                                value_88 = value_87.get()
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = (value_88._fields[7].get() if value_88._addressed & (1 << 7) else value_88._fields[7])
                                                value_90 = not (value_89)
                                                value_86 = value_90
                                            value_91 = value_86
                                            if value_86:
                                                value_92 = local_t2p_l1203_39f90e2dc3_81
                                                value_93 = local_t2p_l1199_490996e109_14
                                                value_94 = value_92 > value_93
                                                value_91 = value_94
                                            if value_91:
                                                def value_95():
                                                    nonlocal local_t2p_l1199_490996e109_14, local_t2p_l1201_bfcf2f5176_48, local_t2p_l1203_39f90e2dc3_81
                                                    try:
                                                        value_96 = local_t2p_l1203_39f90e2dc3_81
                                                        local_t2p_l1199_490996e109_14 = value_96
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_95()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_97 = local_t2p_l1201_bfcf2f5176_48
                                        value_98 = value_97 + 1.0
                                        local_t2p_l1201_bfcf2f5176_48 = value_98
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
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l1199_490996e109_14
                value_100 = value_99 < 0.0
                if value_100:
                    value_102 = local_t2p_l1197_7d28133d04_1.get()
                    value_101 = value_102
                else:
                    value_103 = local_t2p_l1199_490996e109_14
                    value_104 = value_103 + 1.0
                    value_101 = value_104
                local_t2p_l1204_5d71d4aaad_104 = value_101
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l1204_5d71d4aaad_104
                value_107 = local_t2p_l1198_5d4ea10ee2_6.get()
                _stmt_stack[-1].append(value_107)
                if value_107.tag != 3:
                    raise PortableFault(1, None)
                value_108 = value_107._read(2)
                _stmt_stack[-1].append(value_108)
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _stmt_stack[-1].append(value_109)
                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                value_111 = value_106 > value_110
                if value_111:
                    try:
                        value_112 = None
                        try:
                            value_114 = local_t2p_l1198_5d4ea10ee2_6.get()
                            if value_114.tag != 3:
                                raise PortableFault(1, None)
                            value_115 = value_114._read(2)
                            if value_115 is None:
                                raise PortableFault(1, None)
                            value_116 = value_115.get()
                            value_113 = value_116
                        except PortableFault as value_117:
                            value_112 = value_117
                            value_113 = None
                        if value_112 is not None:
                            raise value_112
                        value_113._cell(1).value = False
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
                        value_118 = local_t2p_l1198_5d4ea10ee2_6.get()
                        if value_118.tag != 3:
                            raise PortableFault(1, None)
                        value_119 = value_118._read(0)
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119.get()
                        value_121 = len(value_120.cells)
                        value_122 = int(value_121) & ((1 << 64) - 1)
                        value_123 = float(value_122)
                        value_124 = local_t2p_l1204_5d71d4aaad_104
                        value_125 = value_123 > value_124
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
                            value_127 = local_t2p_l1198_5d4ea10ee2_6.get()
                            _stmt_stack[-1].append(value_127)
                            if value_127.tag != 3:
                                raise PortableFault(1, None)
                            value_128 = value_127._read(0)
                            _stmt_stack[-1].append(value_128)
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = len(value_129.cells)
                            value_131 = int(value_130) & ((1 << 64) - 1)
                            value_132 = value_131 > 0
                            if value_132:
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l1198_5d4ea10ee2_6.get()
                                    _stmt_stack[-1].append(value_133)
                                    if value_133.tag != 3:
                                        raise PortableFault(1, None)
                                    value_134 = value_133._read(0)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l1198_5d4ea10ee2_6.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135.tag != 3:
                                        raise PortableFault(1, None)
                                    value_136 = value_135._read(0)
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = len(value_137.cells)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    value_140 = value_139 - 1
                                    value_141 = int(value_140) & ((1 << 64) - 1)
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_134.get()
                                    _stmt_stack[-1].append(value_142)
                                    if value_141 < 0 or value_141 > len(value_142.cells):
                                        raise PortableFault(1, None)
                                    for value_143 in value_142.cells[value_141:]:
                                        value_143.clear()
                                    del value_142.cells[value_141:]
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_144 = local_t2p_l1198_5d4ea10ee2_6.get()
                            _stmt_stack[-1].append(value_144)
                            if value_144.tag != 3:
                                raise PortableFault(1, None)
                            value_145 = value_144._read(1)
                            _stmt_stack[-1].append(value_145)
                            if value_145 is None:
                                raise PortableFault(1, None)
                            value_146 = value_145.get()
                            _stmt_stack[-1].append(value_146)
                            value_147 = len(value_146.cells)
                            value_148 = int(value_147) & ((1 << 64) - 1)
                            value_149 = value_148 > 0
                            if value_149:
                                _stmt_stack.append([])
                                try:
                                    value_150 = local_t2p_l1198_5d4ea10ee2_6.get()
                                    _stmt_stack[-1].append(value_150)
                                    if value_150.tag != 3:
                                        raise PortableFault(1, None)
                                    value_151 = value_150._read(1)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = local_t2p_l1198_5d4ea10ee2_6.get()
                                    _stmt_stack[-1].append(value_152)
                                    if value_152.tag != 3:
                                        raise PortableFault(1, None)
                                    value_153 = value_152._read(1)
                                    _stmt_stack[-1].append(value_153)
                                    if value_153 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_153.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = len(value_154.cells)
                                    value_156 = int(value_155) & ((1 << 64) - 1)
                                    value_157 = value_156 - 1
                                    value_158 = int(value_157) & ((1 << 64) - 1)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_151.get()
                                    _stmt_stack[-1].append(value_159)
                                    if value_158 < 0 or value_158 > len(value_159.cells):
                                        raise PortableFault(1, None)
                                    for value_160 in value_159.cells[value_158:]:
                                        value_160.clear()
                                    del value_159.cells[value_158:]
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_161 = _Vector([], 0)
                        local_t2p_l1205_51ff5ca962_161 = _roots.bind(_Cell(value_161))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_163 = _roots.keep(local_t2p_l1205_51ff5ca962_161)
                    value_164 = value_163
                local_t2p_l1206_497353d60a_164 = _roots.bind(_Cell(value_164))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1207_58134b0d4f_165 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_167 = local_t2p_l1207_58134b0d4f_165
                            value_168 = local_t2p_l1196_a0afc2fcaa_0.get()
                            if value_168 is None:
                                raise PortableFault(1, None)
                            value_169 = value_168.get()
                            value_170 = (value_169._fields[3].get() if value_169._addressed & (1 << 3) else value_169._fields[3])
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            value_172 = len(value_171.cells)
                            value_173 = int(value_172) & ((1 << 64) - 1)
                            value_174 = float(value_173)
                            value_175 = value_167 < value_174
                            value_176 = value_175
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_176:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_177 = local_t2p_l1196_a0afc2fcaa_0.get()
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    value_179 = (value_178._fields[3].get() if value_178._addressed & (1 << 3) else value_178._fields[3])
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    value_181 = local_t2p_l1207_58134b0d4f_165
                                    value_182 = value_181
                                    if math.isnan(value_182):
                                        value_182 = 0
                                    elif math.isinf(value_182):
                                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                                    else:
                                        value_182 = int(value_182)
                                    value_183 = int(value_182) & ((1 << 64) - 1)
                                    if value_183 < 0 or value_183 >= len(value_180.cells):
                                        raise PortableFault(1, None)
                                    value_184 = value_180.cells[value_183].get()
                                    local_t2p_l1208_bb5100fe78_184 = _roots.bind(_Cell(value_184))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l1208_bb5100fe78_184.get()
                                    _stmt_stack[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _storage._read_tag_722c8d56560652(value_188, _roots.operands[-1])
                                    value_190 = value_189 == 4
                                    if value_190:
                                        value_192 = local_t2p_l1208_bb5100fe78_184.get()
                                        _stmt_stack[-1].append(value_192)
                                        if value_192 is None:
                                            raise PortableFault(1, None)
                                        value_193 = value_192.get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
                                        _stmt_stack[-1].append(value_194)
                                        if value_194.tag != 4:
                                            raise PortableFault(1, None)
                                        value_195 = value_194._read(0)
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_196)
                                        value_191 = value_197
                                    else:
                                        value_198 = -(1.0)
                                        value_191 = value_198
                                    local_t2p_l1209_2e2e786e38_198 = value_191
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_200 = local_t2p_l1209_2e2e786e38_198
                                    value_201 = value_200 < 0.0
                                    value_202 = value_201
                                    if not value_201:
                                        value_203 = local_t2p_l1209_2e2e786e38_198
                                        value_204 = local_t2p_l1204_5d71d4aaad_104
                                        value_205 = value_203 < value_204
                                        value_202 = value_205
                                    if value_202:
                                        def value_206():
                                            nonlocal local_t2p_l1199_490996e109_14, local_t2p_l1204_5d71d4aaad_104, local_t2p_l1207_58134b0d4f_165, local_t2p_l1209_2e2e786e38_198
                                            with _roots.heap.statement_context:
                                                value_207 = local_t2p_l1206_497353d60a_164.get()
                                                _stmt_stack[-1].append(value_207)
                                                if value_207 is None:
                                                    raise PortableFault(1, None)
                                                value_208 = value_207.get()
                                                _stmt_stack[-1].append(value_208)
                                                value_209 = local_t2p_l1208_bb5100fe78_184.get()
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = value_208.capacity
                                                try:
                                                    value_208.cells.append(_Cell(value_209))
                                                    value_211 = len(value_208.cells)
                                                    value_208.capacity = value_210 if value_211 <= value_210 else max(value_211, max(1, value_210 * 2))
                                                    if value_208.capacity != value_210:
                                                        value_208.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_206()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_212 = local_t2p_l1207_58134b0d4f_165
                                value_213 = value_212 + 1.0
                                local_t2p_l1207_58134b0d4f_165 = value_213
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
                value_214 = local_t2p_l1196_a0afc2fcaa_0.get()
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = local_t2p_l1206_497353d60a_164.get()
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_215, value_217)
            except (_Return, _Thrown) as _stmt_error:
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
                value_219 = None
                try:
                    value_221 = local_t2p_l1198_5d4ea10ee2_6.get()
                    if value_221.tag != 3:
                        raise PortableFault(1, None)
                    value_222 = value_221._read(2)
                    if value_222 is None:
                        raise PortableFault(1, None)
                    value_223 = value_222.get()
                    value_220 = value_223
                except PortableFault as value_224:
                    value_219 = value_224
                    value_220 = None
                value_225 = local_t2p_l1204_5d71d4aaad_104
                if value_219 is not None:
                    raise value_219
                value_220._cell(0).value = value_225
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_226 = local_t2p_l1199_490996e109_14
                return value_226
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

_linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823 = False
def fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, local_t2p_l1673_422f307572_0):
    "Generated function: fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823"
    global _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823 = True
    with state._heap.frame(state, (local_t2p_l1673_422f307572_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1674_9f13339adc_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l1674_9f13339adc_1
                            value_4 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l1674_9f13339adc_1
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                value_19 = local_t2p_l1673_422f307572_0.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l1674_9f13339adc_1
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
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                                        _roots.operands[0].append(value_29)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l1674_9f13339adc_1
                                value_31 = value_30 + 1.0
                                local_t2p_l1674_9f13339adc_1 = value_31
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
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1673_422f307572_0.get()
                value_34 = "Symbol." + value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, value_32, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l1675_fb8b5f4f14_37 = value_37
                _roots.scopes[-1].append(local_t2p_l1675_fb8b5f4f14_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = local_t2p_l1673_422f307572_0.get()
                        value_42 = local_t2p_l1675_fb8b5f4f14_37
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(value_41, value_43)
                        local_t2p_l1676_cd24b91367_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l1676_cd24b91367_44)
                    value_47 = value_46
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
            try:
                value_50 = local_t2p_l1675_fb8b5f4f14_37
                value_51 = _storage._copy_722c8d56560652(value_50, False)
                _roots.operands[0].append(value_51)
                return value_51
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

def fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, local_t2p_l1826_6cd1953177_0):
    "Generated function: fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b"
    with state._heap.frame(state, (local_t2p_l1826_6cd1953177_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1826_6cd1953177_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1827_f7662526a7_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1827_f7662526a7_5)
                    value_8 = value_7
                local_t2p_l1828_cf725f22ef_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1828_cf725f22ef_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l1829_2c9532b21a_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1829_2c9532b21a_10)
                    value_13 = value_12
                local_t2p_l1830_6c6df83558_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1830_6c6df83558_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    value_15 = local_t2p_l1828_cf725f22ef_8
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_20 = value_19 > 0.0
                    value_21 = value_20
                    if value_20:
                        value_22 = local_t2p_l1828_cf725f22ef_8
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = 0.0
                        if math.isnan(value_24):
                            value_24 = 0
                        elif math.isinf(value_24):
                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                        else:
                            value_24 = int(value_24)
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        if value_25 < 0 or value_25 >= len(value_23.cells):
                            raise PortableFault(1, None)
                        value_26 = value_23.cells[value_25].get()
                        value_27 = value_26 == 45.0
                        value_21 = value_27
                    if value_21:
                        value_28 = 1.0
                    else:
                        value_28 = 0.0
                    local_t2p_l1831_e26e602319_28 = value_28
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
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
                            value_30 = local_t2p_l1831_e26e602319_28
                            value_31 = local_t2p_l1828_cf725f22ef_8
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_30 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l1830_6c6df83558_13
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l1828_cf725f22ef_8
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l1831_e26e602319_28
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
                                value_46 = value_45 - 48.0
                                value_47 = value_39.capacity
                                try:
                                    value_39.cells.append(_Cell(value_46))
                                    value_48 = len(value_39.cells)
                                    value_39.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                                    if value_39.capacity != value_47:
                                        value_39.owner = object()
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
                                value_49 = local_t2p_l1831_e26e602319_28
                                value_50 = value_49 + 1.0
                                local_t2p_l1831_e26e602319_28 = value_50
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
                value_51 = local_t2p_l1830_6c6df83558_13
                _roots.operands[0].append(value_51)
                return value_51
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

def fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, local_t2p_l1832_71b22adde8_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11"
    with state._heap.frame(state, (local_t2p_l1832_71b22adde8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1832_71b22adde8_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1833_9d67f16946_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1833_9d67f16946_5)
                    value_8 = value_7
                local_t2p_l1834_3aa752bfd6_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1834_3aa752bfd6_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1834_3aa752bfd6_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l1834_3aa752bfd6_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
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
                    value_22 = value_21 == 45.0
                    value_16 = value_22
                return value_16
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

_linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f = False
def fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f(state, local_t2p_l1911_b649cd1f4c_0, local_t2p_l1912_3acad03da0_1):
    "Generated function: fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f"
    global _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f = True
    with state._heap.frame(state, (local_t2p_l1911_b649cd1f4c_0, local_t2p_l1912_3acad03da0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: BigInt.prototype.toLocaleString needs its ICU number format")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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

_linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c = False
def fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state):
    "Generated function: fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c"
    global _linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = "0"
            value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_1,))
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885 = False
def fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, local_t2p_l1982_6cf48d280e_0):
    "Generated function: fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885"
    global _linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885 = True
    with state._heap.frame(state, (local_t2p_l1982_6cf48d280e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1982_6cf48d280e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    value_6 = local_t2p_l1982_6cf48d280e_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._copy_722c8d56560652(value_6, False)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell("number")
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_8, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_5 = value_10
                else:
                    value_11 = local_t2p_l1982_6cf48d280e_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_5 = value_12
                local_t2p_l1983_bde9d906fe_12 = value_5
                _roots.scopes[-1].append(local_t2p_l1983_bde9d906fe_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1983_bde9d906fe_12
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 8
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l1983_bde9d906fe_12
                    value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                    value_20 = value_19 == 3
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = local_t2p_l1983_bde9d906fe_12
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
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
                value_23 = local_t2p_l1983_bde9d906fe_12
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_25)
                value_27 = value_26
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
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

_linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb = False
def fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, local_t2p_l1993_5c4acc44af_0, local_t2p_l1994_71b75ba5a0_1):
    "Generated function: fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb"
    global _linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb = True
    with state._heap.frame(state, (local_t2p_l1993_5c4acc44af_0, local_t2p_l1994_71b75ba5a0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1993_5c4acc44af_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1994_71b75ba5a0_1.get()
                        value_7 = value_6 > 0.0
                        if value_7:
                            value_8 = "Add"
                        else:
                            value_8 = "Sub"
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1993_5c4acc44af_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 8:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("1")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781(state, value_9, value_12, value_13)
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
                value_15 = local_t2p_l1993_5c4acc44af_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_17)
                value_19 = local_t2p_l1994_71b75ba5a0_1.get()
                value_20 = value_18 + value_19
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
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

_linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300 = False
def fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, local_t2p_l2002_46b133a14b_0):
    "Generated function: fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300"
    global _linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300 = True
    with state._heap.frame(state, (local_t2p_l2002_46b133a14b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l2002_46b133a14b_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l2003_7af383778a_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l2003_7af383778a_5)
                    value_8 = value_7
                local_t2p_l2004_c38ca3cb0f_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l2005_5e6587bdf0_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l2005_5e6587bdf0_10)
                    value_13 = value_12
                local_t2p_l2006_4eeafad773_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2004_c38ca3cb0f_8.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = len(value_16.cells)
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                if 4.0 == 0.0:
                    value_20 = float('nan')
                else:
                    try:
                        value_20 = math.fmod(value_19, 4.0)
                    except ValueError:
                        value_20 = float('nan')
                value_21 = value_20 != 0.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: invalid code unit payload")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22)
                        _stmt_stack[-1].append(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l2006_4eeafad773_13.get()
                        _roots.operands[0].append(value_24)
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2007_8fcd3faea7_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l2007_8fcd3faea7_24
                            value_27 = local_t2p_l2004_c38ca3cb0f_8.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            try:
                                local_t2p_l2008_5f870fe065_33 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l2009_f670b30780_34 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_36 = local_t2p_l2009_f670b30780_34
                                            value_37 = value_36 < 4.0
                                            value_38 = value_37
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_38:
                                            break
                                        try:
                                            def value_39():
                                                nonlocal local_t2p_l2007_8fcd3faea7_24, local_t2p_l2008_5f870fe065_33, local_t2p_l2009_f670b30780_34
                                                with _roots.heap.statement_context:
                                                    value_40 = local_t2p_l2004_c38ca3cb0f_8.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    if value_40 is None:
                                                        raise PortableFault(1, None)
                                                    value_41 = value_40.get()
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l2007_8fcd3faea7_24
                                                    value_43 = local_t2p_l2009_f670b30780_34
                                                    value_44 = value_42 + value_43
                                                    value_45 = value_44
                                                    if math.isnan(value_45):
                                                        value_45 = 0
                                                    elif math.isinf(value_45):
                                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                    else:
                                                        value_45 = int(value_45)
                                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                                    if value_46 < 0 or value_46 >= len(value_41.cells):
                                                        raise PortableFault(1, None)
                                                    value_47 = value_41.cells[value_46].get()
                                                    value_48 = _Cell(value_47)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(16.0)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_48, value_49)
                                                    local_t2p_l2010_212b194a15_50 = value_50
                                                with _roots.heap.statement_context:
                                                    value_52 = local_t2p_l2010_212b194a15_50
                                                    value_53 = value_52 < 0.0
                                                    if value_53:
                                                        with _roots.heap.statement_context:
                                                            value_54 = _Cell("t2p: invalid code unit digit")
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_54)
                                                            _stmt_stack[-1].append(value_55)
                                                        with _roots.heap.statement_context:
                                                            value_56 = local_t2p_l2006_4eeafad773_13.get()
                                                            _stmt_stack[-1].append(value_56)
                                                            _roots.operands[0].append(value_56)
                                                            return (value_56,)
                                                    else:
                                                        pass
                                                try:
                                                    value_57 = local_t2p_l2008_5f870fe065_33
                                                    value_58 = value_57 * 16.0
                                                    value_59 = local_t2p_l2010_212b194a15_50
                                                    value_60 = value_58 + value_59
                                                    local_t2p_l2008_5f870fe065_33 = value_60
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_39()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_61():
                                                nonlocal local_t2p_l2007_8fcd3faea7_24, local_t2p_l2008_5f870fe065_33, local_t2p_l2009_f670b30780_34
                                                try:
                                                    value_62 = local_t2p_l2009_f670b30780_34
                                                    value_63 = value_62 + 1.0
                                                    local_t2p_l2009_f670b30780_34 = value_63
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_61()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l2006_4eeafad773_13.get()
                                _stmt_stack[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l2008_5f870fe065_33
                                value_67 = value_65.capacity
                                try:
                                    value_65.cells.append(_Cell(value_66))
                                    value_68 = len(value_65.cells)
                                    value_65.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                                    if value_65.capacity != value_67:
                                        value_65.owner = object()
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
                                value_69 = local_t2p_l2007_8fcd3faea7_24
                                value_70 = value_69 + 4.0
                                local_t2p_l2007_8fcd3faea7_24 = value_70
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
                value_71 = local_t2p_l2006_4eeafad773_13.get()
                _roots.operands[0].append(value_71)
                return value_71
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

_linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b = False
def fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b"
    global _linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b = True
    with state._heap.frame(state, (local_t2p_l2049_64bdd6372b_0, local_t2p_l2050_4153e5699b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2049_64bdd6372b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l2049_64bdd6372b_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l2050_4153e5699b_1.get()
                        value_11 = value_10 + " called on null or undefined"
                        value_12 = "String.prototype." + value_11
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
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
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2049_64bdd6372b_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17)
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

_linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6 = False
def fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6(state, local_t2p_l2094_42c33c169c_0, local_t2p_l2095_3d3e3e9249_1):
    "Generated function: fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6"
    global _linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6 = True
    with state._heap.frame(state, (local_t2p_l2094_42c33c169c_0, local_t2p_l2095_3d3e3e9249_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2094_42c33c169c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("codePointAt")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2096_4af9f99203_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2096_4af9f99203_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2095_3d3e3e9249_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13)
                local_t2p_l2097_bcef4ff140_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2097_bcef4ff140_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l2097_bcef4ff140_14
                    value_20 = local_t2p_l2096_4af9f99203_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 >= value_24
                    value_18 = value_25
                if value_18:
                    try:
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_27 = local_t2p_l2096_4af9f99203_7
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = local_t2p_l2097_bcef4ff140_14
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
                local_t2p_l2098_c450038df6_32 = value_32
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l2098_c450038df6_32
                value_35 = value_34 >= 55296.0
                value_36 = value_35
                if value_35:
                    value_37 = local_t2p_l2098_c450038df6_32
                    value_38 = value_37 <= 56319.0
                    value_36 = value_38
                value_39 = value_36
                if value_36:
                    value_40 = local_t2p_l2097_bcef4ff140_14
                    value_41 = value_40 + 1.0
                    value_42 = local_t2p_l2096_4af9f99203_7
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = len(value_43.cells)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = value_41 < value_46
                    value_39 = value_47
                if value_39:
                    try:
                        value_48 = local_t2p_l2096_4af9f99203_7
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = local_t2p_l2097_bcef4ff140_14
                        value_51 = value_50 + 1.0
                        value_52 = value_51
                        if math.isnan(value_52):
                            value_52 = 0
                        elif math.isinf(value_52):
                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                        else:
                            value_52 = int(value_52)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        if value_53 < 0 or value_53 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_54 = value_49.cells[value_53].get()
                        local_t2p_l2099_6c4d28240f_54 = value_54
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2099_6c4d28240f_54
                        value_57 = value_56 >= 56320.0
                        value_58 = value_57
                        if value_57:
                            value_59 = local_t2p_l2099_6c4d28240f_54
                            value_60 = value_59 <= 57343.0
                            value_58 = value_60
                        if value_58:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l2098_c450038df6_32
                                value_62 = value_61 - 55296.0
                                value_63 = value_62 * 1024.0
                                value_64 = local_t2p_l2099_6c4d28240f_54
                                value_65 = value_64 - 56320.0
                                value_66 = value_63 + value_65
                                value_67 = value_66 + 65536.0
                                value_68 = value_67
                                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                                _stmt_stack[-1].append(value_69)
                                state._heap.poll()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l2098_c450038df6_32
                value_71 = value_70
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_71,))
                _stmt_stack[-1].append(value_72)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b = False
def fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b(state, local_t2p_l2182_0f3b409b9e_0, local_t2p_l2183_8bc93859a1_1):
    "Generated function: fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b"
    global _linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b = True
    with state._heap.frame(state, (local_t2p_l2182_0f3b409b9e_0, local_t2p_l2183_8bc93859a1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2182_0f3b409b9e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2183_8bc93859a1_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("padStart")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_padUnits_171757____6931cfff10(state, value_5, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7 = False
def fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7(state, local_t2p_l2295_2ec9f2604d_0, local_t2p_l2296_d3d0ec5a00_1):
    "Generated function: fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7"
    global _linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7 = True
    with state._heap.frame(state, (local_t2p_l2295_2ec9f2604d_0, local_t2p_l2296_d3d0ec5a00_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2295_2ec9f2604d_0.get()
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
                value_7 = local_t2p_l2296_d3d0ec5a00_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2297_0ef6dc4434_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2297_0ef6dc4434_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2297_0ef6dc4434_10
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_14)
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l2297_0ef6dc4434_10
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("flags")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l2298_63e6832a76_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l2298_63e6832a76_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_24 = local_t2p_l2298_63e6832a76_22
                                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_26)
                                    value_28 = value_27.encode('utf-16-le')
                                    def value_29(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_30 = _roots.keep(value_29(value_28))
                                    local_t2p_l2299_4284c996c6_30 = _roots.bind(_Cell(value_30))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l2299_4284c996c6_30)
                                value_33 = value_32
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = _Cell(103.0)
                                    value_36 = _Vector([value_35], 1)
                                    local_t2p_l2300_4d77deacbf_36 = _roots.bind(_Cell(value_36))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_38 = _roots.keep(local_t2p_l2300_4d77deacbf_36)
                                value_39 = value_38
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(0.0)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_34, value_40, value_41)
                            value_43 = value_42 < 0.0
                            if value_43:
                                _stmt_stack.append([])
                                try:
                                    value_44 = _Cell("String.prototype.matchAll called with a non-global RegExp argument")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_44)
                                    _stmt_stack[-1].append(value_45)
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l2297_0ef6dc4434_10
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("matchAll")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l2301_c96c311476_50 = value_50
                _roots.scopes[-1].append(local_t2p_l2301_c96c311476_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l2301_c96c311476_50
                value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                value_54 = value_53 != 0
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l2301_c96c311476_50
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2297_0ef6dc4434_10
                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = local_t2p_l2295_2ec9f2604d_0.get()
                                value_62 = _storage._copy_722c8d56560652(value_61, False)
                                value_63 = _Cell(value_62)
                                value_64 = _Vector([value_63], 1)
                                local_t2p_l2302_1c26a75962_64 = _roots.bind(_Cell(value_64))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_66 = _roots.keep(local_t2p_l2302_1c26a75962_64)
                            value_67 = value_66
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_57, value_60, value_68)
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
                value_70 = local_t2p_l2295_2ec9f2604d_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _storage._copy_722c8d56560652(value_70, False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_72)
                value_74 = value_73
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                _stmt_stack[-1].append(value_75)
                state._heap.poll()
                local_t2p_l2303_3138060387_75 = value_75
                _roots.scopes[-1].append(local_t2p_l2303_3138060387_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                _stmt_stack[-1].append(value_79)
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_80)
                state._heap.poll()
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l2297_0ef6dc4434_10
                        value_82 = _storage._copy_722c8d56560652(value_81, False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = "g"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        state._heap.poll()
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _roots.keep(_Vector([value_83, value_86], 2))
                        local_t2p_l2304_d2981250c3_87 = _roots.bind(_Cell(value_87))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l2304_d2981250c3_87)
                    value_90 = value_89
                if value_79 is None:
                    raise PortableFault(1, None)
                value_91 = value_79.invoke(value_80, value_90)
                _stmt_stack[-1].append(value_91)
                local_t2p_l2305_2b7feb29ae_91 = value_91
                _roots.scopes[-1].append(local_t2p_l2305_2b7feb29ae_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l2305_2b7feb29ae_91
                value_94 = _storage._copy_722c8d56560652(value_93, False)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("matchAll")
                _stmt_stack[-1].append(value_96)
                value_97 = fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_95, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l2305_2b7feb29ae_91
                value_102 = _storage._copy_722c8d56560652(value_101, False)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                with _roots.heap.scope_context:
                    try:
                        value_104 = local_t2p_l2303_3138060387_75
                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                        value_106 = _Cell(value_105)
                        value_107 = _Vector([value_106], 1)
                        local_t2p_l2306_b959f12cc5_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l2306_b959f12cc5_107)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_100, value_103, value_111)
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

_linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889 = False
def fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889(state, local_t2p_l2307_84702502d9_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889"
    global _linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889 = True
    with state._heap.frame(state, (local_t2p_l2307_84702502d9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2307_84702502d9_0.get()
                value_3 = value_2 >= 97.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l2307_84702502d9_0.get()
                    value_6 = value_5 <= 122.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l2307_84702502d9_0.get()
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
                value_8 = local_t2p_l2307_84702502d9_0.get()
                value_9 = value_8 >= 65.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l2307_84702502d9_0.get()
                    value_12 = value_11 <= 90.0
                    value_10 = value_12
                if value_10:
                    try:
                        value_13 = local_t2p_l2307_84702502d9_0.get()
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
                    local_t2p_l2308_5d6e7580c6_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l2308_5d6e7580c6_14
                            value_17 = state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c.get()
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
                                value_24 = state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l2308_5d6e7580c6_14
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
                                value_30 = local_t2p_l2307_84702502d9_0.get()
                                value_31 = value_29 == value_30
                                if value_31:
                                    try:
                                        value_32 = local_t2p_l2308_5d6e7580c6_14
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
                                value_34 = local_t2p_l2308_5d6e7580c6_14
                                value_35 = value_34 + 1.0
                                local_t2p_l2308_5d6e7580c6_14 = value_35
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

_linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a = False
def fn_t2p_rt_core_ts_stringCall_192712____15b404923a(state, local_t2p_l2404_3c43f612dd_0, local_t2p_l2405_4b627aeded_1):
    "Generated function: fn_t2p_rt_core_ts_stringCall_192712____15b404923a"
    global _linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a = True
    with state._heap.frame(state, (local_t2p_l2404_3c43f612dd_0, local_t2p_l2405_4b627aeded_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2405_4b627aeded_1.get()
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
                        value_9 = ""
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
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
            try:
                value_11 = local_t2p_l2405_4b627aeded_1.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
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
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                local_t2p_l2406_fa14c38769_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2406_fa14c38769_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2406_fa14c38769_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 == 5
                if value_20:
                    try:
                        value_21 = local_t2p_l2406_fa14c38769_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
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
                value_23 = local_t2p_l2406_fa14c38769_16
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 == 6
                if value_25:
                    value_27 = local_t2p_l2406_fa14c38769_16
                    if value_27.tag != 6:
                        raise PortableFault(1, None)
                    value_28 = value_27._read(0)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_29)
                    value_26 = value_30
                else:
                    value_31 = local_t2p_l2406_fa14c38769_16
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_33)
                    value_26 = value_34
                value_35 = value_26
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                _stmt_stack[-1].append(value_36)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722 = False
def fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722(state, local_t2p_l2594_ea5c1a321f_0, local_t2p_l2595_59b0245e7d_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722"
    global _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722 = True
    with state._heap.frame(state, (local_t2p_l2594_ea5c1a321f_0, local_t2p_l2595_59b0245e7d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2594_ea5c1a321f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2596_227c040324_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2595_59b0245e7d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2597_9d3a32059e_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2597_9d3a32059e_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2597_9d3a32059e_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_17 = local_t2p_l2596_227c040324_6
                    value_18 = value_17 - 1.0
                    local_t2p_l2598_5110a52ad7_18 = value_18
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l2598_5110a52ad7_18
                            value_21 = value_20 >= 0.0
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l2597_9d3a32059e_11
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l2595_59b0245e7d_1.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(1.0)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l2594_ea5c1a321f_0.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l2598_5110a52ad7_18
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_33, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l2598_5110a52ad7_18
                                        value_39 = value_38
                                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
                                        _stmt_stack[-1].append(value_40)
                                        state._heap.poll()
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l2594_ea5c1a321f_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _roots.keep(_Vector([value_37, value_41, value_44], 3))
                                        local_t2p_l2599_945dfb595f_45 = _roots.bind(_Cell(value_45))
                                    value_47 = _roots.keep(local_t2p_l2599_945dfb595f_45)
                                    value_48 = value_47
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_30, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51)
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l2598_5110a52ad7_18
                                        value_54 = value_53
                                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                                        _stmt_stack[-1].append(value_55)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_55)
                                        return value_55
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_56 = local_t2p_l2598_5110a52ad7_18
                                value_57 = value_56 - 1.0
                                local_t2p_l2598_5110a52ad7_18 = value_57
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
                value_58 = -(1.0)
                value_59 = value_58
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
                _stmt_stack[-1].append(value_60)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d = False
def fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, local_t2p_l2633_f1f79225a8_0, local_t2p_l2634_62fc095f2f_1, local_t2p_l2635_bd99457d47_2, local_t2p_l2636_043cf7a3dc_3, local_t2p_l2637_e1b25702c3_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d"
    global _linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d = True
    with state._heap.frame(state, (local_t2p_l2633_f1f79225a8_0, local_t2p_l2634_62fc095f2f_1, local_t2p_l2635_bd99457d47_2, local_t2p_l2636_043cf7a3dc_3, local_t2p_l2637_e1b25702c3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l2637_e1b25702c3_4.get()
                value_7 = local_t2p_l2636_043cf7a3dc_3.get()
                value_8 = value_6 < value_7
                if value_8:
                    with _roots.heap.statement_context:
                        try:
                            value_9 = local_t2p_l2635_bd99457d47_2.get()
                            local_t2p_l2638_aeecc47dc1_9 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_11 = local_t2p_l2638_aeecc47dc1_9
                                    value_12 = local_t2p_l2634_62fc095f2f_1.get()
                                    value_13 = local_t2p_l2636_043cf7a3dc_3.get()
                                    value_14 = value_12 - value_13
                                    value_15 = value_11 < value_14
                                    value_16 = value_15
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_16:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_17():
                                                nonlocal local_t2p_l2638_aeecc47dc1_9
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_18 = local_t2p_l2638_aeecc47dc1_9
                                                        value_19 = local_t2p_l2636_043cf7a3dc_3.get()
                                                        value_20 = value_18 + value_19
                                                        local_t2p_l2639_5ac30c922b_20 = value_20
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_22 = local_t2p_l2639_5ac30c922b_20
                                                    value_23 = value_22 == 0.0
                                                    if value_23:
                                                        value_24 = "0"
                                                    else:
                                                        value_25 = local_t2p_l2639_5ac30c922b_20
                                                        value_26 = _roots.keep(_t2p_float_text(value_25, 64, "Decimal"))
                                                        value_24 = value_26
                                                    value_27 = _roots.keep(value_24)
                                                return value_27
                                            value_28 = _roots.keep(value_17())
                                            value_29 = "" + value_28
                                            value_30 = value_29
                                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                            _stmt_stack[-1].append(value_31)
                                            state._heap.poll()
                                            local_t2p_l2640_114ba95d4a_31 = _roots.bind(_Cell(value_31))
                                        with _roots.heap.statement_context:
                                            def value_33():
                                                nonlocal local_t2p_l2638_aeecc47dc1_9
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_34 = local_t2p_l2638_aeecc47dc1_9
                                                        value_35 = local_t2p_l2637_e1b25702c3_4.get()
                                                        value_36 = value_34 + value_35
                                                        local_t2p_l2641_2af6a898cf_36 = value_36
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_38 = local_t2p_l2641_2af6a898cf_36
                                                    value_39 = value_38 == 0.0
                                                    if value_39:
                                                        value_40 = "0"
                                                    else:
                                                        value_41 = local_t2p_l2641_2af6a898cf_36
                                                        value_42 = _roots.keep(_t2p_float_text(value_41, 64, "Decimal"))
                                                        value_40 = value_42
                                                    value_43 = _roots.keep(value_40)
                                                return value_43
                                            value_44 = _roots.keep(value_33())
                                            value_45 = "" + value_44
                                            value_46 = value_45
                                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                            _stmt_stack[-1].append(value_47)
                                            state._heap.poll()
                                            local_t2p_l2642_8807389f7f_47 = _roots.bind(_Cell(value_47))
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l2633_f1f79225a8_0.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = local_t2p_l2640_114ba95d4a_31.get()
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_51, value_54)
                                            if value_55:
                                                def value_56():
                                                    nonlocal local_t2p_l2638_aeecc47dc1_9
                                                    with _roots.heap.statement_context:
                                                        value_57 = local_t2p_l2633_f1f79225a8_0.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l2642_8807389f7f_47.get()
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _storage._copy_722c8d56560652(value_60, False)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l2633_f1f79225a8_0.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = local_t2p_l2640_114ba95d4a_31.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_65, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(True)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_59, value_62, value_70, value_71)
                                                value_56()
                                            else:
                                                def value_73():
                                                    nonlocal local_t2p_l2638_aeecc47dc1_9
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l2633_f1f79225a8_0.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = local_t2p_l2642_8807389f7f_47.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(True)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_76, value_79, value_80)
                                                value_73()
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_82 = local_t2p_l2638_aeecc47dc1_9
                                        value_83 = value_82 + 1.0
                                        local_t2p_l2638_aeecc47dc1_9 = value_83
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
                            value_84 = local_t2p_l2634_62fc095f2f_1.get()
                            local_t2p_l2643_b630276fe1_84 = value_84
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_86 = local_t2p_l2643_b630276fe1_84
                                    value_87 = local_t2p_l2634_62fc095f2f_1.get()
                                    value_88 = local_t2p_l2636_043cf7a3dc_3.get()
                                    value_89 = value_87 - value_88
                                    value_90 = local_t2p_l2637_e1b25702c3_4.get()
                                    value_91 = value_89 + value_90
                                    value_92 = value_86 > value_91
                                    value_93 = value_92
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_93:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_94 = local_t2p_l2633_f1f79225a8_0.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        def value_97():
                                            nonlocal local_t2p_l2643_b630276fe1_84
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_98 = local_t2p_l2643_b630276fe1_84
                                                    value_99 = value_98 - 1.0
                                                    local_t2p_l2644_0ead6f4b59_99 = value_99
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_101 = local_t2p_l2644_0ead6f4b59_99
                                                value_102 = value_101 == 0.0
                                                if value_102:
                                                    value_103 = "0"
                                                else:
                                                    value_104 = local_t2p_l2644_0ead6f4b59_99
                                                    value_105 = _roots.keep(_t2p_float_text(value_104, 64, "Decimal"))
                                                    value_103 = value_105
                                                value_106 = _roots.keep(value_103)
                                            return value_106
                                        value_107 = _roots.keep(value_97())
                                        value_108 = "" + value_107
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(True)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63(state, value_96, value_109, value_110)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_112 = local_t2p_l2643_b630276fe1_84
                                        value_113 = value_112 - 1.0
                                        local_t2p_l2643_b630276fe1_84 = value_113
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
                    with _roots.heap.statement_context:
                        value_114 = local_t2p_l2637_e1b25702c3_4.get()
                        value_115 = local_t2p_l2636_043cf7a3dc_3.get()
                        value_116 = value_114 > value_115
                        if value_116:
                            with _roots.heap.statement_context:
                                try:
                                    value_117 = local_t2p_l2634_62fc095f2f_1.get()
                                    value_118 = local_t2p_l2636_043cf7a3dc_3.get()
                                    value_119 = value_117 - value_118
                                    local_t2p_l2645_da16324bab_119 = value_119
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_121 = local_t2p_l2645_da16324bab_119
                                            value_122 = local_t2p_l2635_bd99457d47_2.get()
                                            value_123 = value_121 > value_122
                                            value_124 = value_123
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_124:
                                            break
                                        try:
                                            def value_125():
                                                nonlocal local_t2p_l2645_da16324bab_119
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_126 = local_t2p_l2645_da16324bab_119
                                                                value_127 = local_t2p_l2636_043cf7a3dc_3.get()
                                                                value_128 = value_126 + value_127
                                                                value_129 = value_128 - 1.0
                                                                local_t2p_l2646_8ecc23b773_129 = value_129
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_131 = local_t2p_l2646_8ecc23b773_129
                                                            value_132 = value_131 == 0.0
                                                            if value_132:
                                                                value_133 = "0"
                                                            else:
                                                                value_134 = local_t2p_l2646_8ecc23b773_129
                                                                value_135 = _roots.keep(_t2p_float_text(value_134, 64, "Decimal"))
                                                                value_133 = value_135
                                                            value_136 = _roots.keep(value_133)
                                                        value_137 = "" + value_136
                                                        value_138 = value_137
                                                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                                        _stmt_stack[-1].append(value_139)
                                                        state._heap.poll()
                                                        local_t2p_l2647_a934dd05c8_139 = value_139
                                                        _roots.scopes[-1].append(local_t2p_l2647_a934dd05c8_139)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_141 = local_t2p_l2645_da16324bab_119
                                                                value_142 = local_t2p_l2637_e1b25702c3_4.get()
                                                                value_143 = value_141 + value_142
                                                                value_144 = value_143 - 1.0
                                                                local_t2p_l2648_5156f2e91c_144 = value_144
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_146 = local_t2p_l2648_5156f2e91c_144
                                                            value_147 = value_146 == 0.0
                                                            if value_147:
                                                                value_148 = "0"
                                                            else:
                                                                value_149 = local_t2p_l2648_5156f2e91c_144
                                                                value_150 = _roots.keep(_t2p_float_text(value_149, 64, "Decimal"))
                                                                value_148 = value_150
                                                            value_151 = _roots.keep(value_148)
                                                        value_152 = "" + value_151
                                                        value_153 = value_152
                                                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                                        _stmt_stack[-1].append(value_154)
                                                        state._heap.poll()
                                                        local_t2p_l2649_3240fbff18_154 = value_154
                                                        _roots.scopes[-1].append(local_t2p_l2649_3240fbff18_154)
                                                    with _roots.heap.statement_context:
                                                        value_156 = local_t2p_l2633_f1f79225a8_0.get()
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l2647_a934dd05c8_139
                                                        value_160 = _storage._copy_722c8d56560652(value_159, False)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = _Cell(value_160)
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_158, value_161)
                                                        if value_162:
                                                            with _roots.heap.statement_context:
                                                                value_163 = local_t2p_l2633_f1f79225a8_0.get()
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = _storage._copy_722c8d56560652(value_163, False)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = local_t2p_l2649_3240fbff18_154
                                                                value_167 = _storage._copy_722c8d56560652(value_166, False)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = _Cell(value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = local_t2p_l2633_f1f79225a8_0.get()
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _storage._copy_722c8d56560652(value_169, False)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = _Cell(value_170)
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = local_t2p_l2647_a934dd05c8_139
                                                                value_173 = _storage._copy_722c8d56560652(value_172, False)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = _Cell(value_173)
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_171, value_174)
                                                                _stmt_stack[-1].append(value_175)
                                                                value_176 = _Cell(value_175)
                                                                _stmt_stack[-1].append(value_176)
                                                                value_177 = _Cell(True)
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_165, value_168, value_176, value_177)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_179 = local_t2p_l2633_f1f79225a8_0.get()
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = _storage._copy_722c8d56560652(value_179, False)
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = local_t2p_l2649_3240fbff18_154
                                                                value_183 = _storage._copy_722c8d56560652(value_182, False)
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(True)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_181, value_184, value_185)
                                            value_125()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_187():
                                                nonlocal local_t2p_l2645_da16324bab_119
                                                try:
                                                    value_188 = local_t2p_l2645_da16324bab_119
                                                    value_189 = value_188 - 1.0
                                                    local_t2p_l2645_da16324bab_119 = value_189
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_187()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        else:
                            pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9 = False
def fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9(state, local_t2p_l2692_e1e290e3f5_0, local_t2p_l2693_d067ca8720_1):
    "Generated function: fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9"
    global _linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9 = True
    with state._heap.frame(state, (local_t2p_l2692_e1e290e3f5_0, local_t2p_l2693_d067ca8720_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2692_e1e290e3f5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2694_94d6806fe5_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2693_d067ca8720_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2695_12184df097_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2695_12184df097_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2695_12184df097_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2696_da3bdc5dc8_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                state._heap.poll()
                local_t2p_l2697_70b55e7beb_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2693_d067ca8720_1.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = len(value_21.cells)
                value_23 = int(value_22) & ((1 << 64) - 1)
                value_24 = float(value_23)
                value_25 = value_24 >= 2.0
                if value_25:
                    try:
                        value_26 = local_t2p_l2693_d067ca8720_1.get()
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        value_28 = 1.0
                        if math.isnan(value_28):
                            value_28 = 0
                        elif math.isinf(value_28):
                            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                        else:
                            value_28 = int(value_28)
                        value_29 = int(value_28) & ((1 << 64) - 1)
                        if value_29 < 0 or value_29 >= len(value_27.cells):
                            raise PortableFault(1, None)
                        value_30 = value_27.cells[value_29].get()
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        local_t2p_l2697_70b55e7beb_18.value = _storage._store_722c8d56560652(local_t2p_l2697_70b55e7beb_18.value, value_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l2696_da3bdc5dc8_16
                                value_33 = local_t2p_l2694_94d6806fe5_6
                                value_34 = value_32 < value_33
                                value_35 = value_34
                                if value_34:
                                    value_36 = local_t2p_l2692_e1e290e3f5_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = local_t2p_l2696_da3bdc5dc8_16
                                            local_t2p_l2698_3ee82b5c41_39 = value_39
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_41 = local_t2p_l2698_3ee82b5c41_39
                                        value_42 = value_41 == 0.0
                                        if value_42:
                                            value_43 = "0"
                                        else:
                                            value_44 = local_t2p_l2698_3ee82b5c41_39
                                            value_45 = _roots.keep(_t2p_float_text(value_44, 64, "Decimal"))
                                            value_43 = value_45
                                        value_46 = _roots.keep(value_43)
                                    value_47 = "" + value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_38, value_48)
                                    value_50 = not (value_49)
                                    value_35 = value_50
                                value_51 = value_35
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_51:
                                break
                            try:
                                try:
                                    value_52 = local_t2p_l2696_da3bdc5dc8_16
                                    value_53 = value_52 + 1.0
                                    local_t2p_l2696_da3bdc5dc8_16 = value_53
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
                        value_54 = local_t2p_l2696_da3bdc5dc8_16
                        value_55 = local_t2p_l2694_94d6806fe5_6
                        value_56 = value_54 == value_55
                        if value_56:
                            _stmt_stack.append([])
                            try:
                                value_57 = _Cell("Reduce of empty array with no initial value")
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_57)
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
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l2692_e1e290e3f5_0.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _storage._copy_722c8d56560652(value_59, False)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l2696_da3bdc5dc8_16
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_61, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l2697_70b55e7beb_18.value = _storage._store_722c8d56560652(local_t2p_l2697_70b55e7beb_18.value, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_65 = local_t2p_l2696_da3bdc5dc8_16
                        value_66 = value_65 + 1.0
                        local_t2p_l2696_da3bdc5dc8_16 = value_66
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_67 = local_t2p_l2696_da3bdc5dc8_16
                            value_68 = local_t2p_l2694_94d6806fe5_6
                            value_69 = value_67 < value_68
                            value_70 = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_70:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l2692_e1e290e3f5_0.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                with _roots.heap.scope_context:
                                    try:
                                        value_74 = local_t2p_l2696_da3bdc5dc8_16
                                        local_t2p_l2699_dcd247604c_74 = value_74
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_76 = local_t2p_l2699_dcd247604c_74
                                    value_77 = value_76 == 0.0
                                    if value_77:
                                        value_78 = "0"
                                    else:
                                        value_79 = local_t2p_l2699_dcd247604c_74
                                        value_80 = _roots.keep(_t2p_float_text(value_79, 64, "Decimal"))
                                        value_78 = value_80
                                    value_81 = _roots.keep(value_78)
                                value_82 = "" + value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_73, value_83)
                                if value_84:
                                    with _roots.heap.statement_context:
                                        value_85 = local_t2p_l2695_12184df097_11
                                        value_86 = _storage._copy_722c8d56560652(value_85, False)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_88)
                                        state._heap.poll()
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        def value_90():
                                            nonlocal local_t2p_l2694_94d6806fe5_6, local_t2p_l2696_da3bdc5dc8_16
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_91 = local_t2p_l2697_70b55e7beb_18.get()
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _storage._copy_722c8d56560652(value_91, False)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = _Cell(value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = local_t2p_l2692_e1e290e3f5_0.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = local_t2p_l2696_da3bdc5dc8_16
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_96, value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = local_t2p_l2696_da3bdc5dc8_16
                                                    value_102 = value_101
                                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_102,))
                                                    _stmt_stack[-1].append(value_103)
                                                    state._heap.poll()
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = local_t2p_l2692_e1e290e3f5_0.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _storage._copy_722c8d56560652(value_105, False)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _roots.keep(_Vector([value_93, value_100, value_104, value_107], 4))
                                                    local_t2p_l2700_963f2ce52c_108 = _roots.bind(_Cell(value_108))
                                                value_110 = _roots.keep(local_t2p_l2700_963f2ce52c_108)
                                                value_111 = value_110
                                            return value_111
                                        value_112 = _roots.keep(value_90())
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_87, value_89, value_113)
                                        _stmt_stack[-1].append(value_114)
                                        local_t2p_l2697_70b55e7beb_18.value = _storage._store_722c8d56560652(local_t2p_l2697_70b55e7beb_18.value, value_114)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_115 = local_t2p_l2696_da3bdc5dc8_16
                                value_116 = value_115 + 1.0
                                local_t2p_l2696_da3bdc5dc8_16 = value_116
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
                value_117 = local_t2p_l2697_70b55e7beb_18.get()
                value_118 = _storage._copy_722c8d56560652(value_117, False)
                _roots.operands[0].append(value_118)
                return value_118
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

_linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06 = False
def fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1, local_t2p_l2703_35e1611b86_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06"
    global _linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06 = True
    with state._heap.frame(state, (local_t2p_l2701_0416e5801a_0, local_t2p_l2702_74a5f46753_1, local_t2p_l2703_35e1611b86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2701_0416e5801a_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 == 0
                if value_8:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l2702_74a5f46753_1.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = _storage._copy_722c8d56560652(value_9, False)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_11)
                            value_13 = value_12
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                            _stmt_stack[-1].append(value_14)
                            state._heap.poll()
                            local_t2p_l2704_e3d5486f4a_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l2704_e3d5486f4a_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l2703_35e1611b86_2.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_18)
                            value_20 = value_19
                            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                            _stmt_stack[-1].append(value_21)
                            state._heap.poll()
                            local_t2p_l2705_9b2d67f8e4_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l2705_9b2d67f8e4_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l2704_e3d5486f4a_14
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l2705_9b2d67f8e4_21
                            value_27 = _storage._copy_722c8d56560652(value_26, False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("Lt")
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_25, value_28, value_29)
                            if value_30:
                                try:
                                    value_31 = -(1.0)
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
                            value_32 = local_t2p_l2705_9b2d67f8e4_21
                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l2704_e3d5486f4a_14
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("Lt")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_34, value_37, value_38)
                            if value_39:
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
                value_40 = local_t2p_l2701_0416e5801a_0.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                _stmt_stack[-1].append(value_42)
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                state._heap.poll()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l2702_74a5f46753_1.get()
                        value_48 = _storage._copy_722c8d56560652(value_47, False)
                        value_49 = _Cell(value_48)
                        value_50 = local_t2p_l2703_35e1611b86_2.get()
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        value_52 = _Cell(value_51)
                        value_53 = _Vector([value_49, value_52], 2)
                        local_t2p_l2706_55f5b296e8_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l2706_55f5b296e8_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_46, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_59)
                local_t2p_l2707_133509a3b6_60 = value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l2707_133509a3b6_60
                value_63 = local_t2p_l2707_133509a3b6_60
                value_64 = value_62 != value_63
                if value_64:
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
                value_65 = local_t2p_l2707_133509a3b6_60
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

_linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3 = False
def fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3(state, local_t2p_l2866_fc3f3a72d8_0, local_t2p_l2867_8f9bdcf0d5_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3"
    global _linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3 = True
    with state._heap.frame(state, (local_t2p_l2866_fc3f3a72d8_0, local_t2p_l2867_8f9bdcf0d5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2867_8f9bdcf0d5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2868_b317765c19_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2868_b317765c19_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2868_b317765c19_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                state._heap.poll()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2866_fc3f3a72d8_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_18], 1))
                        local_t2p_l2869_ddd0305f97_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l2869_ddd0305f97_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_13, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2870_2aee5315ee_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2870_2aee5315ee_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2870_2aee5315ee_24
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_28)
                local_t2p_l2871_691a6d4acb_29 = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l2871_691a6d4acb_29
                value_32 = value_31 > 4294967295.0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_37)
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
                with _roots.heap.scope_context:
                    try:
                        value_39 = _Vector([], 0)
                        local_t2p_l2872_70ca752c9f_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l2872_70ca752c9f_39)
                    value_42 = value_41
                local_t2p_l2873_c16f6eaadb_42 = _roots.bind(_Cell(value_42))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2874_8fdb0a19c9_43 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2875_fa6bfcd261_44 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_46 = local_t2p_l2875_fa6bfcd261_44
                            value_47 = local_t2p_l2871_691a6d4acb_29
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
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l2870_2aee5315ee_24
                                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_53 = local_t2p_l2875_fa6bfcd261_44
                                            local_t2p_l2876_52add3e195_53 = value_53
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_55 = local_t2p_l2876_52add3e195_53
                                        value_56 = value_55 == 0.0
                                        if value_56:
                                            value_57 = "0"
                                        else:
                                            value_58 = local_t2p_l2876_52add3e195_53
                                            value_59 = _roots.keep(_t2p_float_text(value_58, 64, "Decimal"))
                                            value_57 = value_59
                                        value_60 = _roots.keep(value_57)
                                    value_61 = "" + value_60
                                    value_62 = value_61
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    state._heap.poll()
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l2877_b1b7ff14a7_65 = _roots.bind(_Cell(value_65))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_67 = local_t2p_l2877_b1b7ff14a7_65.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _storage._read_tag_722c8d56560652(value_67, _roots.operands[-1])
                                    value_69 = value_68 == 0
                                    if value_69:
                                        def value_70():
                                            nonlocal local_t2p_l2871_691a6d4acb_29, local_t2p_l2874_8fdb0a19c9_43, local_t2p_l2875_fa6bfcd261_44
                                            try:
                                                value_71 = local_t2p_l2874_8fdb0a19c9_43
                                                value_72 = value_71 + 1.0
                                                local_t2p_l2874_8fdb0a19c9_43 = value_72
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_70()
                                    else:
                                        def value_73():
                                            nonlocal local_t2p_l2871_691a6d4acb_29, local_t2p_l2874_8fdb0a19c9_43, local_t2p_l2875_fa6bfcd261_44
                                            with _roots.heap.statement_context:
                                                value_74 = local_t2p_l2873_c16f6eaadb_42.get()
                                                _stmt_stack[-1].append(value_74)
                                                if value_74 is None:
                                                    raise PortableFault(1, None)
                                                value_75 = value_74.get()
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = local_t2p_l2877_b1b7ff14a7_65.get()
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _storage._copy_722c8d56560652(value_76, False)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = value_75.capacity
                                                try:
                                                    value_75.cells.append(_Cell(value_77))
                                                    value_79 = len(value_75.cells)
                                                    value_75.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                                    if value_75.capacity != value_78:
                                                        value_75.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_73()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_80 = local_t2p_l2875_fa6bfcd261_44
                                value_81 = value_80 + 1.0
                                local_t2p_l2875_fa6bfcd261_44 = value_81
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
                value_82 = local_t2p_l2873_c16f6eaadb_42.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l2868_b317765c19_6
                value_85 = _storage._copy_722c8d56560652(value_84, False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortWork_228014____a0c8607360(state, value_83, value_86)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2878_02cfe5e390_87 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_89 = local_t2p_l2878_02cfe5e390_87
                            value_90 = local_t2p_l2874_8fdb0a19c9_43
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
                            _stmt_stack.append([])
                            try:
                                value_93 = local_t2p_l2873_c16f6eaadb_42.get()
                                _stmt_stack[-1].append(value_93)
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_95)
                                state._heap.poll()
                                value_96 = value_94.capacity
                                try:
                                    value_94.cells.append(_Cell(value_95))
                                    value_97 = len(value_94.cells)
                                    value_94.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                                    if value_94.capacity != value_96:
                                        value_94.owner = object()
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
                                value_98 = local_t2p_l2878_02cfe5e390_87
                                value_99 = value_98 + 1.0
                                local_t2p_l2878_02cfe5e390_87 = value_99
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
                value_100 = local_t2p_l2873_c16f6eaadb_42.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_101)
                _stmt_stack[-1].append(value_102)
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

_linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613 = False
def fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613(state, local_t2p_l3071_13aeff033f_0, local_t2p_l3072_0e774b8190_1, local_t2p_l3073_c6859974d5_2):
    "Generated function: fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613"
    global _linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613 = True
    with state._heap.frame(state, (local_t2p_l3071_13aeff033f_0, local_t2p_l3072_0e774b8190_1, local_t2p_l3073_c6859974d5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3071_13aeff033f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("construct")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3074_088d5522ce_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3074_088d5522ce_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3074_088d5522ce_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                local_t2p_l3075_6087d86eba_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3075_6087d86eba_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3074_088d5522ce_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                local_t2p_l3076_2d7ffab9e3_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3076_2d7ffab9e3_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3076_2d7ffab9e3_18
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("construct")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l3077_38f4d7bd52_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3077_38f4d7bd52_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3077_38f4d7bd52_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l3075_6087d86eba_13
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l3072_0e774b8190_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3073_c6859974d5_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_31, value_33, value_36)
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
                value_38 = local_t2p_l3077_38f4d7bd52_24
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3076_2d7ffab9e3_18
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l3075_6087d86eba_13
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l3072_0e774b8190_1.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l3073_c6859974d5_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _roots.keep(_Vector([value_46, value_50, value_53], 3))
                        local_t2p_l3078_560962236a_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l3078_560962236a_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_40, value_43, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l3079_26785843ae_59 = value_59
                _roots.scopes[-1].append(local_t2p_l3079_26785843ae_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l3079_26785843ae_59
                value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                value_63 = value_62 != 7
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l3079_26785843ae_59
                        value_65 = _storage._copy_722c8d56560652(value_64, False)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_66)
                        value_68 = "'construct' on proxy: trap returned non-object ('" + value_67
                        value_69 = value_68 + "')"
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_70)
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
            try:
                value_72 = local_t2p_l3079_26785843ae_59
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _roots.operands[0].append(value_73)
                return value_73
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

_linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604 = False
def fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604(state, local_t2p_l3097_bc729bb12d_0, local_t2p_l3098_e963d931f1_1, local_t2p_l3099_6e934119fd_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604"
    global _linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604 = True
    with state._heap.frame(state, (local_t2p_l3097_bc729bb12d_0, local_t2p_l3098_e963d931f1_1, local_t2p_l3099_6e934119fd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3097_bc729bb12d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3098_e963d931f1_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3099_6e934119fd_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, value_6, value_9, value_12, value_13)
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

_linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09 = False
def fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, local_t2p_l3120_f328fcec97_0):
    "Generated function: fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09"
    global _linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09 = True
    with state._heap.frame(state, (local_t2p_l3120_f328fcec97_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3120_f328fcec97_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ownKeys")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3121_ba47a88579_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3121_ba47a88579_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l3121_ba47a88579_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                local_t2p_l3122_b8f189c34b_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3122_b8f189c34b_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l3121_ba47a88579_6
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                local_t2p_l3123_8779e9e419_16 = value_16
                _roots.scopes[-1].append(local_t2p_l3123_8779e9e419_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3123_8779e9e419_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("ownKeys")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3124_e78ff10980_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3124_e78ff10980_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3124_e78ff10980_22
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 == 0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3122_b8f189c34b_11
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_29)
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
                value_31 = local_t2p_l3124_e78ff10980_22
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3123_8779e9e419_16
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l3122_b8f189c34b_11
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        value_39 = _Cell(value_38)
                        value_40 = _Vector([value_39], 1)
                        local_t2p_l3125_a94cffe735_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l3125_a94cffe735_40)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_36, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l3126_7f01332f94_45 = value_45
                _roots.scopes[-1].append(local_t2p_l3126_7f01332f94_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_47 = _Vector([], 0)
                        local_t2p_l3127_07d2b2bf3b_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l3127_07d2b2bf3b_47)
                    value_50 = value_49
                local_t2p_l3128_288a314170_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l3126_7f01332f94_45
                value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                value_54 = value_53 != 7
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = _Cell("CreateListFromArrayLike called on non-object")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_55)
                        _stmt_stack[-1].append(value_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = local_t2p_l3128_288a314170_50.get()
                        _roots.operands[0].append(value_57)
                        return value_57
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
                value_58 = local_t2p_l3126_7f01332f94_45
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("length")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_63)
                local_t2p_l3129_0def057774_64 = value_64
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l3129_0def057774_64
                value_67 = value_66 > 0.0
                if value_67:
                    value_69 = local_t2p_l3129_0def057774_64
                    value_70 = local_t2p_l3129_0def057774_64
                    if 1.0 == 0.0:
                        value_71 = float('nan')
                    else:
                        try:
                            value_71 = math.fmod(value_70, 1.0)
                        except ValueError:
                            value_71 = float('nan')
                    value_72 = value_69 - value_71
                    value_68 = value_72
                else:
                    value_68 = 0.0
                local_t2p_l3130_8f4c83a7d4_72 = value_68
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l3129_0def057774_64
                if 0.0 == 0.0:
                    value_75 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_75 = 1.0 / 0.0
                value_76 = value_74 == value_75
                value_77 = value_76
                if not value_76:
                    value_78 = local_t2p_l3130_8f4c83a7d4_72
                    value_79 = value_78 > 65536.0
                    value_77 = value_79
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_80 = _Cell("t2p: Proxy ownKeys exceeds the admitted 65536-element resource bound")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_80)
                        _stmt_stack[-1].append(value_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = local_t2p_l3128_288a314170_50.get()
                        _roots.operands[0].append(value_82)
                        return value_82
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
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_83)
                state._heap.poll()
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_84, value_86)
                _stmt_stack[-1].append(value_87)
                local_t2p_l3131_e1b3bfe0e1_87 = _roots.bind(_Cell(value_87))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l3132_f69f176201_88 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3133_a75fd1c092_89 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_91 = local_t2p_l3133_a75fd1c092_89
                            value_92 = local_t2p_l3130_8f4c83a7d4_72
                            value_93 = value_91 < value_92
                            value_94 = value_93
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_94:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l3126_7f01332f94_45
                                    value_96 = _storage._copy_722c8d56560652(value_95, False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_98 = local_t2p_l3133_a75fd1c092_89
                                            local_t2p_l3134_42be3cc762_98 = value_98
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_100 = local_t2p_l3134_42be3cc762_98
                                        value_101 = value_100 == 0.0
                                        if value_101:
                                            value_102 = "0"
                                        else:
                                            value_103 = local_t2p_l3134_42be3cc762_98
                                            value_104 = _roots.keep(_t2p_float_text(value_103, 64, "Decimal"))
                                            value_102 = value_104
                                        value_105 = _roots.keep(value_102)
                                    value_106 = value_105 + ""
                                    value_107 = "" + value_106
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_97, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    local_t2p_l3135_f26e03e406_109 = _roots.bind(_Cell(value_109))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l3135_f26e03e406_109.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _storage._read_tag_722c8d56560652(value_111, _roots.operands[-1])
                                    value_113 = value_112 != 4
                                    value_114 = value_113
                                    if value_113:
                                        value_115 = local_t2p_l3135_f26e03e406_109.get()
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _storage._read_tag_722c8d56560652(value_115, _roots.operands[-1])
                                        value_117 = value_116 != 6
                                        value_114 = value_117
                                    if value_114:
                                        def value_118():
                                            nonlocal local_t2p_l3129_0def057774_64, local_t2p_l3130_8f4c83a7d4_72, local_t2p_l3132_f69f176201_88, local_t2p_l3133_a75fd1c092_89
                                            with _roots.heap.statement_context:
                                                value_119 = local_t2p_l3135_f26e03e406_109.get()
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = _Cell(value_120)
                                                _stmt_stack[-1].append(value_121)
                                                value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_121)
                                                value_123 = value_122 + " is not a valid property name"
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_124)
                                                _stmt_stack[-1].append(value_125)
                                            with _roots.heap.statement_context:
                                                value_126 = local_t2p_l3128_288a314170_50.get()
                                                _stmt_stack[-1].append(value_126)
                                                _roots.operands[0].append(value_126)
                                                return (value_126,)
                                        _forwarded = value_118()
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
                                    value_127 = local_t2p_l3131_e1b3bfe0e1_87.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = local_t2p_l3135_f26e03e406_109.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _storage._copy_722c8d56560652(value_129, False)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_128, value_131)
                                    value_133 = value_132 >= 0.0
                                    if value_133:
                                        def value_134():
                                            nonlocal local_t2p_l3129_0def057774_64, local_t2p_l3130_8f4c83a7d4_72, local_t2p_l3132_f69f176201_88, local_t2p_l3133_a75fd1c092_89
                                            try:
                                                local_t2p_l3132_f69f176201_88 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_134()
                                    else:
                                        def value_135():
                                            nonlocal local_t2p_l3129_0def057774_64, local_t2p_l3130_8f4c83a7d4_72, local_t2p_l3132_f69f176201_88, local_t2p_l3133_a75fd1c092_89
                                            with _roots.heap.statement_context:
                                                value_136 = local_t2p_l3131_e1b3bfe0e1_87.get()
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = _Cell(value_136)
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = local_t2p_l3135_f26e03e406_109.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = _storage._copy_722c8d56560652(value_138, False)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = _Cell(value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_141)
                                                state._heap.poll()
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = _Cell(False)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = _Cell(True)
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = _Cell(True)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_137, value_140, value_142, value_143, value_144, value_145)
                                        value_135()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l3128_288a314170_50.get()
                                    _stmt_stack[-1].append(value_147)
                                    if value_147 is None:
                                        raise PortableFault(1, None)
                                    value_148 = value_147.get()
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = local_t2p_l3135_f26e03e406_109.get()
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _storage._copy_722c8d56560652(value_149, False)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = value_148.capacity
                                    try:
                                        value_148.cells.append(_Cell(value_150))
                                        value_152 = len(value_148.cells)
                                        value_148.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                                        if value_148.capacity != value_151:
                                            value_148.owner = object()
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
                                value_153 = local_t2p_l3133_a75fd1c092_89
                                value_154 = value_153 + 1.0
                                local_t2p_l3133_a75fd1c092_89 = value_154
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
                value_155 = local_t2p_l3132_f69f176201_88
                if value_155:
                    _stmt_stack.append([])
                    try:
                        value_156 = _Cell("'ownKeys' on proxy: trap returned duplicate entries")
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_156)
                        _stmt_stack[-1].append(value_157)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_158 = local_t2p_l3128_288a314170_50.get()
                        _roots.operands[0].append(value_158)
                        return value_158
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
                value_159 = local_t2p_l3122_b8f189c34b_11
                value_160 = _storage._copy_722c8d56560652(value_159, False)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_161)
                local_t2p_l3136_f0667162d2_162 = value_162
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l3122_b8f189c34b_11
                value_165 = _storage._copy_722c8d56560652(value_164, False)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_166)
                _stmt_stack[-1].append(value_167)
                local_t2p_l3137_373920fb86_167 = value_167
                _roots.scopes[-1].append(local_t2p_l3137_373920fb86_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_169 = _Vector([], 0)
                        local_t2p_l3138_40c572acc3_169 = _roots.bind(_Cell(value_169))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = _roots.keep(local_t2p_l3138_40c572acc3_169)
                    value_172 = value_171
                local_t2p_l3139_1c128a7f5b_172 = _roots.bind(_Cell(value_172))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_174 = _Vector([], 0)
                        local_t2p_l3140_e1b1d42ad3_174 = _roots.bind(_Cell(value_174))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_176 = _roots.keep(local_t2p_l3140_e1b1d42ad3_174)
                    value_177 = value_176
                local_t2p_l3141_d6bdd36336_177 = _roots.bind(_Cell(value_177))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3142_26e6b42e41_178 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_180 = local_t2p_l3142_26e6b42e41_178
                            value_181 = local_t2p_l3137_373920fb86_167
                            if value_181 is None:
                                raise PortableFault(1, None)
                            value_182 = value_181.get()
                            value_183 = len(value_182.cells)
                            value_184 = int(value_183) & ((1 << 64) - 1)
                            value_185 = float(value_184)
                            value_186 = value_180 < value_185
                            value_187 = value_186
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_187:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_188 = local_t2p_l3137_373920fb86_167
                                    if value_188 is None:
                                        raise PortableFault(1, None)
                                    value_189 = value_188.get()
                                    value_190 = local_t2p_l3142_26e6b42e41_178
                                    value_191 = value_190
                                    if math.isnan(value_191):
                                        value_191 = 0
                                    elif math.isinf(value_191):
                                        value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                    else:
                                        value_191 = int(value_191)
                                    value_192 = int(value_191) & ((1 << 64) - 1)
                                    if value_192 < 0 or value_192 >= len(value_189.cells):
                                        raise PortableFault(1, None)
                                    value_193 = value_189.cells[value_192].get()
                                    value_194 = _storage._copy_722c8d56560652(value_193, False)
                                    local_t2p_l3143_0c6658a7c8_194 = _roots.bind(_Cell(value_194))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_196)
                                    state._heap.poll()
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_198 = local_t2p_l3122_b8f189c34b_11
                                            value_199 = _storage._copy_722c8d56560652(value_198, False)
                                            value_200 = _Cell(value_199)
                                            value_201 = local_t2p_l3143_0c6658a7c8_194.get()
                                            value_202 = _storage._copy_722c8d56560652(value_201, False)
                                            value_203 = _Cell(value_202)
                                            value_204 = _Vector([value_200, value_203], 2)
                                            local_t2p_l3144_61af49c519_204 = _roots.bind(_Cell(value_204))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_206 = _roots.keep(local_t2p_l3144_61af49c519_204)
                                        value_207 = value_206
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_197, value_208)
                                    _stmt_stack[-1].append(value_209)
                                    local_t2p_l3145_8fe8ab4370_209 = value_209
                                    _roots.scopes[-1].append(local_t2p_l3145_8fe8ab4370_209)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_211 = local_t2p_l3145_8fe8ab4370_209
                                    value_212 = _storage._read_tag_722c8d56560652(value_211, _roots.operands[-1])
                                    value_213 = value_212 == 7
                                    value_214 = value_213
                                    if value_213:
                                        value_215 = local_t2p_l3145_8fe8ab4370_209
                                        value_216 = _storage._copy_722c8d56560652(value_215, False)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _Cell("configurable")
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_217, value_218)
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_220)
                                        value_222 = not (value_221)
                                        value_214 = value_222
                                    if value_214:
                                        def value_223():
                                            nonlocal local_t2p_l3129_0def057774_64, local_t2p_l3130_8f4c83a7d4_72, local_t2p_l3132_f69f176201_88, local_t2p_l3136_f0667162d2_162, local_t2p_l3142_26e6b42e41_178
                                            with _roots.heap.statement_context:
                                                value_224 = local_t2p_l3139_1c128a7f5b_172.get()
                                                _stmt_stack[-1].append(value_224)
                                                if value_224 is None:
                                                    raise PortableFault(1, None)
                                                value_225 = value_224.get()
                                                _stmt_stack[-1].append(value_225)
                                                value_226 = local_t2p_l3143_0c6658a7c8_194.get()
                                                _stmt_stack[-1].append(value_226)
                                                value_227 = _storage._copy_722c8d56560652(value_226, False)
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = value_225.capacity
                                                try:
                                                    value_225.cells.append(_Cell(value_227))
                                                    value_229 = len(value_225.cells)
                                                    value_225.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                                    if value_225.capacity != value_228:
                                                        value_225.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_223()
                                    else:
                                        def value_230():
                                            nonlocal local_t2p_l3129_0def057774_64, local_t2p_l3130_8f4c83a7d4_72, local_t2p_l3132_f69f176201_88, local_t2p_l3136_f0667162d2_162, local_t2p_l3142_26e6b42e41_178
                                            with _roots.heap.statement_context:
                                                value_231 = local_t2p_l3141_d6bdd36336_177.get()
                                                _stmt_stack[-1].append(value_231)
                                                if value_231 is None:
                                                    raise PortableFault(1, None)
                                                value_232 = value_231.get()
                                                _stmt_stack[-1].append(value_232)
                                                value_233 = local_t2p_l3143_0c6658a7c8_194.get()
                                                _stmt_stack[-1].append(value_233)
                                                value_234 = _storage._copy_722c8d56560652(value_233, False)
                                                _stmt_stack[-1].append(value_234)
                                                value_235 = value_232.capacity
                                                try:
                                                    value_232.cells.append(_Cell(value_234))
                                                    value_236 = len(value_232.cells)
                                                    value_232.capacity = value_235 if value_236 <= value_235 else max(value_236, max(1, value_235 * 2))
                                                    if value_232.capacity != value_235:
                                                        value_232.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_230()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_237 = local_t2p_l3142_26e6b42e41_178
                                value_238 = value_237 + 1.0
                                local_t2p_l3142_26e6b42e41_178 = value_238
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
                    local_t2p_l3146_dd96ffb509_238 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_240 = local_t2p_l3146_dd96ffb509_238
                            value_241 = local_t2p_l3139_1c128a7f5b_172.get()
                            if value_241 is None:
                                raise PortableFault(1, None)
                            value_242 = value_241.get()
                            value_243 = len(value_242.cells)
                            value_244 = int(value_243) & ((1 << 64) - 1)
                            value_245 = float(value_244)
                            value_246 = value_240 < value_245
                            value_247 = value_246
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_247:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_248 = local_t2p_l3131_e1b3bfe0e1_87.get()
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = local_t2p_l3139_1c128a7f5b_172.get()
                                _stmt_stack[-1].append(value_250)
                                if value_250 is None:
                                    raise PortableFault(1, None)
                                value_251 = value_250.get()
                                _stmt_stack[-1].append(value_251)
                                value_252 = local_t2p_l3146_dd96ffb509_238
                                value_253 = value_252
                                if math.isnan(value_253):
                                    value_253 = 0
                                elif math.isinf(value_253):
                                    value_253 = ((1 << 64) - 1) if value_253 > 0 else 0
                                else:
                                    value_253 = int(value_253)
                                value_254 = int(value_253) & ((1 << 64) - 1)
                                if value_254 < 0 or value_254 >= len(value_251.cells):
                                    raise PortableFault(1, None)
                                value_255 = value_251.cells[value_254].get()
                                _stmt_stack[-1].append(value_255)
                                value_256 = _storage._copy_722c8d56560652(value_255, False)
                                _stmt_stack[-1].append(value_256)
                                value_257 = _Cell(value_256)
                                _stmt_stack[-1].append(value_257)
                                value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2(state, value_249, value_257)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_259 = local_t2p_l3146_dd96ffb509_238
                                value_260 = value_259 + 1.0
                                local_t2p_l3146_dd96ffb509_238 = value_260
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
                value_261 = local_t2p_l3136_f0667162d2_162
                value_262 = not (value_261)
                if value_262:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l3147_4b245c88ca_262 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_264 = local_t2p_l3147_4b245c88ca_262
                                    value_265 = local_t2p_l3141_d6bdd36336_177.get()
                                    if value_265 is None:
                                        raise PortableFault(1, None)
                                    value_266 = value_265.get()
                                    value_267 = len(value_266.cells)
                                    value_268 = int(value_267) & ((1 << 64) - 1)
                                    value_269 = float(value_268)
                                    value_270 = value_264 < value_269
                                    value_271 = value_270
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_271:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_272 = local_t2p_l3131_e1b3bfe0e1_87.get()
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _Cell(value_272)
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = local_t2p_l3141_d6bdd36336_177.get()
                                        _stmt_stack[-1].append(value_274)
                                        if value_274 is None:
                                            raise PortableFault(1, None)
                                        value_275 = value_274.get()
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = local_t2p_l3147_4b245c88ca_262
                                        value_277 = value_276
                                        if math.isnan(value_277):
                                            value_277 = 0
                                        elif math.isinf(value_277):
                                            value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                                        else:
                                            value_277 = int(value_277)
                                        value_278 = int(value_277) & ((1 << 64) - 1)
                                        if value_278 < 0 or value_278 >= len(value_275.cells):
                                            raise PortableFault(1, None)
                                        value_279 = value_275.cells[value_278].get()
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _storage._copy_722c8d56560652(value_279, False)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _Cell(value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2(state, value_273, value_281)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_283 = local_t2p_l3147_4b245c88ca_262
                                        value_284 = value_283 + 1.0
                                        local_t2p_l3147_4b245c88ca_262 = value_284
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
                        value_285 = local_t2p_l3128_288a314170_50.get()
                        _stmt_stack[-1].append(value_285)
                        if value_285 is None:
                            raise PortableFault(1, None)
                        value_286 = value_285.get()
                        _stmt_stack[-1].append(value_286)
                        value_287 = len(value_286.cells)
                        value_288 = int(value_287) & ((1 << 64) - 1)
                        value_289 = float(value_288)
                        value_290 = local_t2p_l3137_373920fb86_167
                        if value_290 is None:
                            raise PortableFault(1, None)
                        value_291 = value_290.get()
                        _stmt_stack[-1].append(value_291)
                        value_292 = len(value_291.cells)
                        value_293 = int(value_292) & ((1 << 64) - 1)
                        value_294 = float(value_293)
                        value_295 = value_289 != value_294
                        if value_295:
                            _stmt_stack.append([])
                            try:
                                value_296 = _Cell("'ownKeys' on proxy: trap returned extra keys but proxy target is non-extensible")
                                _stmt_stack[-1].append(value_296)
                                value_297 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_296)
                                _stmt_stack[-1].append(value_297)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_298 = local_t2p_l3128_288a314170_50.get()
                _roots.operands[0].append(value_298)
                return value_298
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

_linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8 = False
def fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8(state, local_t2p_l3202_703f550d76_0, local_t2p_l3203_dc7cdf746b_1, local_t2p_l3204_6d3c2657b4_2, local_t2p_l3205_57510d8be1_3):
    "Generated function: fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8"
    global _linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8 = True
    with state._heap.frame(state, (local_t2p_l3202_703f550d76_0, local_t2p_l3203_dc7cdf746b_1, local_t2p_l3204_6d3c2657b4_2, local_t2p_l3205_57510d8be1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_6,))
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3203_dc7cdf746b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_8, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3206_86e2320245_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3206_86e2320245_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l3206_86e2320245_13
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(8).value = "Arguments"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3207_a50bf9ca46_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l3207_a50bf9ca46_19
                            value_22 = local_t2p_l3202_703f550d76_0.get()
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
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l3206_86e2320245_13
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = local_t2p_l3207_a50bf9ca46_19
                                        local_t2p_l3208_8c1ef64650_31 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_33 = local_t2p_l3208_8c1ef64650_31
                                    value_34 = value_33 == 0.0
                                    if value_34:
                                        value_35 = "0"
                                    else:
                                        value_36 = local_t2p_l3208_8c1ef64650_31
                                        value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                        value_35 = value_37
                                    value_38 = _roots.keep(value_35)
                                value_39 = "" + value_38
                                value_40 = value_39
                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                _stmt_stack[-1].append(value_41)
                                state._heap.poll()
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l3202_703f550d76_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l3207_a50bf9ca46_19
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_44.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_44.cells[value_47].get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _storage._copy_722c8d56560652(value_48, False)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(True)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_30, value_42, value_50, value_51)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_53 = local_t2p_l3207_a50bf9ca46_19
                                value_54 = value_53 + 1.0
                                local_t2p_l3207_a50bf9ca46_19 = value_54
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
                value_55 = local_t2p_l3206_86e2320245_13
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = "length"
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l3202_703f550d76_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = len(value_61.cells)
                value_63 = int(value_62) & ((1 << 64) - 1)
                value_64 = float(value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_56, value_59, value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l3206_86e2320245_13
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("iterator")
                _stmt_stack[-1].append(value_72)
                value_73 = fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("values")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(False)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_71, value_74, value_81, value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l3204_6d3c2657b4_2.get()
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l3206_86e2320245_13
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                        _stmt_stack[-1].append(value_87)
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_89 = "callee"
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                _stmt_stack[-1].append(value_90)
                                state._heap.poll()
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_91)
                                value_92 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _storage._copy_722c8d56560652(value_92, False)
                                _stmt_stack[-1].append(value_93)
                                value_94 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _storage._copy_722c8d56560652(value_94, False)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_90, value_91, value_93, value_95, True, False, False, False, ""))
                                local_t2p_l3209_b4a043f9b4_96 = _roots.bind(_Cell(value_96))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l3209_b4a043f9b4_96)
                            value_99 = value_98
                        value_100 = value_88.capacity
                        try:
                            value_88.cells.append(_Cell(value_99))
                            value_101 = len(value_88.cells)
                            value_88.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                            if value_88.capacity != value_100:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l3206_86e2320245_13
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = "callee"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        _stmt_stack[-1].append(value_105)
                        state._heap.poll()
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l3205_57510d8be1_3.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _storage._copy_722c8d56560652(value_107, False)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_103, value_106, value_109, value_110)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l3206_86e2320245_13
                value_113 = value_112
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_113,))
                _roots.operands[0].append(value_114)
                return value_114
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

_linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c = False
def fn_t2p_rt_core_ts_t2p_top_272379____c92979317c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272379____c92979317c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3 = False
def fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3 = False
def fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3 = True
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
                value_3 = _Cell("shift")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1 = False
def fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1 = True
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
                value_3 = _Cell("flat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a = False
def fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a = True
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
                value_3 = _Cell("find")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayFind_205235____8433afb508(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayFind_205235____8433afb508, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayFind_205235____8433afb508), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a = False
def fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a = True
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
                value_3 = _Cell("toReversed")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toReversed")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03), (state, ))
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

_linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5 = False
def fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5(state, local_t2p_l3439_52c1a563ac_0):
    "Generated function: fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5"
    global _linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5 = True
    with state._heap.frame(state, (local_t2p_l3439_52c1a563ac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3439_52c1a563ac_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 3
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l3439_52c1a563ac_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 3:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == 0.0
                    value_5 = value_8
                if value_5:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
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
            try:
                value_11 = local_t2p_l3439_52c1a563ac_0.get()
                value_12 = _storage._copy_722c8d56560652(value_11, False)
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

_linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091 = False
def fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091(state, local_t2p_l3482_dd2b0a5e65_0, local_t2p_l3483_3c1bd7feed_1):
    "Generated function: fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091"
    global _linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091 = True
    with state._heap.frame(state, (local_t2p_l3482_dd2b0a5e65_0, local_t2p_l3483_3c1bd7feed_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3482_dd2b0a5e65_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("has")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3483_3c1bd7feed_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_8, value_13)
                value_15 = value_14 >= 0.0
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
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

_linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38 = False
def fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, local_t2p_l3635_7c7cc2293b_0, local_t2p_l3636_373a0adb2b_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38"
    global _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38 = True
    with state._heap.frame(state, (local_t2p_l3635_7c7cc2293b_0, local_t2p_l3636_373a0adb2b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3635_7c7cc2293b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3636_373a0adb2b_1.get()
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_5, value_9)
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

_linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516 = False
def fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516(state, local_t2p_l3820_81a148516e_0, local_t2p_l3821_146beb81b8_1):
    "Generated function: fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516"
    global _linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516, unit_51fda80c043a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516 = True
    with state._heap.frame(state, (local_t2p_l3820_81a148516e_0, local_t2p_l3821_146beb81b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3821_146beb81b8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, value_7)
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

_linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7 = False
def fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7(state, local_t2p_l3853_5291c51fc2_0, local_t2p_l3854_210158c21c_1):
    "Generated function: fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7"
    global _linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7 = True
    with state._heap.frame(state, (local_t2p_l3853_5291c51fc2_0, local_t2p_l3854_210158c21c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3855_1a51f03080_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3855_1a51f03080_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3854_210158c21c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3856_d61eed37bc_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3856_d61eed37bc_10.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_722c8d56560652(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_16, value_17)
                            local_t2p_l3857_cee0c1278d_18 = value_18
                        except (_Return, _Thrown) as _stmt_error:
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
                            while True:
                                try:
                                    value_20 = local_t2p_l3857_cee0c1278d_18
                                    value_21 = value_20 >= 0.0
                                    value_22 = value_21
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_22:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_23 = local_t2p_l3856_d61eed37bc_10.get()
                                            _stmt_stack[-1].append(value_23)
                                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                                            _stmt_stack[-1].append(value_24)
                                            value_25 = _Cell(value_24)
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = local_t2p_l3857_cee0c1278d_18
                                            value_27 = _Cell(value_26)
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_25, value_27)
                                            _stmt_stack[-1].append(value_28)
                                            local_t2p_l3858_0abf269fd6_28 = _roots.bind(_Cell(value_28))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_30 = local_t2p_l3858_0abf269fd6_28.get()
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                                            value_32 = value_31 != 7
                                            if value_32:
                                                def value_33():
                                                    nonlocal local_t2p_l3857_cee0c1278d_18
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l3858_0abf269fd6_28.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                                                        value_36 = value_35 == 6
                                                        if value_36:
                                                            value_38 = local_t2p_l3858_0abf269fd6_28.get()
                                                            _stmt_stack[-1].append(value_38)
                                                            if value_38.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_39 = value_38._read(0)
                                                            _stmt_stack[-1].append(value_39)
                                                            value_40 = _Cell(value_39)
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_40)
                                                            value_37 = value_41
                                                        else:
                                                            value_42 = local_t2p_l3858_0abf269fd6_28.get()
                                                            _stmt_stack[-1].append(value_42)
                                                            value_43 = _storage._copy_722c8d56560652(value_42, False)
                                                            _stmt_stack[-1].append(value_43)
                                                            value_44 = _Cell(value_43)
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_44)
                                                            value_37 = value_45
                                                        local_t2p_l3859_f6d8d74848_45 = value_37
                                                    with _roots.heap.statement_context:
                                                        value_47 = local_t2p_l3859_f6d8d74848_45
                                                        value_48 = value_47 + " is not an entry object"
                                                        value_49 = "Iterator value " + value_48
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        raise _Return(value_51)
                                                value_33()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_52 = local_t2p_l3858_0abf269fd6_28.get()
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell("0")
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_55)
                                            _stmt_stack[-1].append(value_56)
                                            local_t2p_l3860_fa04b1060c_56 = value_56
                                            _roots.scopes[-1].append(local_t2p_l3860_fa04b1060c_56)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_58 = local_t2p_l3858_0abf269fd6_28.get()
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _storage._copy_722c8d56560652(value_58, False)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell("1")
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, value_61)
                                            _stmt_stack[-1].append(value_62)
                                            local_t2p_l3861_92adf6d81c_62 = value_62
                                            _roots.scopes[-1].append(local_t2p_l3861_92adf6d81c_62)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_64 = local_t2p_l3855_1a51f03080_3
                                            value_65 = _storage._copy_722c8d56560652(value_64, False)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = local_t2p_l3860_fa04b1060c_56
                                            value_68 = _storage._copy_722c8d56560652(value_67, False)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = local_t2p_l3861_92adf6d81c_62
                                            value_73 = _storage._copy_722c8d56560652(value_72, False)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_66, value_71, value_74)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_76 = local_t2p_l3856_d61eed37bc_10.get()
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _storage._copy_722c8d56560652(value_76, False)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = local_t2p_l3857_cee0c1278d_18
                                            value_80 = value_79 + 1.0
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_78, value_81)
                                            local_t2p_l3857_cee0c1278d_18 = value_82
                                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l3862_a481ae4b29_82 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_84 = local_t2p_l3856_d61eed37bc_10.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _storage._read_tag_722c8d56560652(value_84, _roots.operands[-1])
                                    value_86 = value_85 == 7
                                    if value_86:
                                        def value_87():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_88 = local_t2p_l3856_d61eed37bc_10.get()
                                                    if value_88.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_89 = value_88._read(0)
                                                    if value_89 is None:
                                                        raise PortableFault(1, None)
                                                    value_90 = value_89.get()
                                                    value_91 = (value_90._fields[6].get() if value_90._addressed & (1 << 6) else value_90._fields[6])
                                                    value_92 = _storage._copy_bd2038ed2e069f(value_91, False)
                                                    local_t2p_l3863_7ccb64ff63_92 = value_92
                                                    _roots.scopes[-1].append(local_t2p_l3863_7ccb64ff63_92)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_94 = local_t2p_l3863_7ccb64ff63_92
                                                    value_95 = _storage._read_tag_bd2038ed2e069f(value_94, _roots.operands[-1])
                                                    value_96 = value_95 == 26
                                                    if value_96:
                                                        try:
                                                            value_97 = None
                                                            try:
                                                                value_99 = local_t2p_l3863_7ccb64ff63_92
                                                                if value_99.tag != 26:
                                                                    raise PortableFault(1, None)
                                                                value_100 = value_99._read(0)
                                                                if value_100 is None:
                                                                    raise PortableFault(1, None)
                                                                value_101 = value_100.get()
                                                                value_98 = value_101
                                                            except PortableFault as value_102:
                                                                value_97 = value_102
                                                                value_98 = None
                                                            if value_97 is not None:
                                                                raise value_97
                                                            value_98._cell(3).value = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                        value_87()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_103 = None
                                    try:
                                        try:
                                            def value_105():
                                                _stmt_stack.append([])
                                                try:
                                                    value_106 = local_t2p_l3856_d61eed37bc_10.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _storage._copy_722c8d56560652(value_106, False)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_108)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        except _Thrown as value_104:
                                            if value_104.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l3864_a42751628a_109 = _roots.bind(_Cell(value_104.value))
                                            else:
                                                raise
                                    except BaseException as value_104:
                                        value_103 = value_104
                                    if not isinstance(value_103, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_103):
                                                pass
                                        except BaseException as value_104:
                                            value_103 = value_104
                                    if value_103 is not None:
                                        raise value_103
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l3862_a481ae4b29_82.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _storage._copy_722c8d56560652(value_111, False)
                                    _stmt_stack[-1].append(value_112)
                                    raise _Thrown("_exception_722c8d56560652", value_112, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l3855_1a51f03080_3
                value_114 = _storage._copy_722c8d56560652(value_113, False)
                _stmt_stack[-1].append(value_114)
                raise _Return(value_114)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1 = False
def fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, local_t2p_l3953_56a970fccb_0, local_t2p_l3954_edf888695b_1):
    "Generated function: fn_t2p_rt_core_ts_objectCall_362232____326c3607a1"
    global _linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1 = True
    with state._heap.frame(state, (local_t2p_l3953_56a970fccb_0, local_t2p_l3954_edf888695b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3954_edf888695b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3955_8a8e7a6926_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3955_8a8e7a6926_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3955_8a8e7a6926_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l3955_8a8e7a6926_6
                    value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                    value_14 = value_13 == 1
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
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
                value_16 = local_t2p_l3955_8a8e7a6926_6
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 7
                if value_18:
                    try:
                        value_19 = local_t2p_l3955_8a8e7a6926_6
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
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
                value_21 = local_t2p_l3955_8a8e7a6926_6
                value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                value_23 = value_22 == 6
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l3955_8a8e7a6926_6
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_30])
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_27, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_34)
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
                value_36 = _Cell("t2p: Object constructor primitive boxing is not translated yet")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_36)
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

_linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b = False
def fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b"
    global _linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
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
                                    return fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_6()
                                return _Function(fn_t2p_rt_core_ts_objectCall_362232____326c3607a1, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectCall_362232____326c3607a1), (state, ))
                            value_7 = _roots.keep(value_6())
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, value_4, value_5, value_8, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l3962_492dc2e43c_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l3962_492dc2e43c_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l3962_492dc2e43c_12
                            value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                            value_16 = value_15 == 7
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_35, value_36, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f), (state, ))
                                    value_46 = _roots.keep(value_45())
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_43, value_44, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942), (state, ))
                                    value_54 = _roots.keep(value_53())
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_51, value_52, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26), (state, ))
                                    value_62 = _roots.keep(value_61())
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_59, value_60, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_69, value_70, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(True)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(True)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_67, value_68, value_75, value_76, value_77, value_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_86()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f), (state, ))
                                    value_87 = _roots.keep(value_86())
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_84, value_85, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(False)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(True)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_82, value_83, value_90, value_91, value_92, value_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l3962_492dc2e43c_12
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
                                            return fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_99()
                                        return _Function(fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7), (state, ))
                                    value_100 = _roots.keep(value_99())
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_97, value_98, value_101)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_107()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6), (state, ))
                                    value_108 = _roots.keep(value_107())
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_105, value_106, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_115()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da), (state, ))
                                    value_116 = _roots.keep(value_115())
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_113, value_114, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_123()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5), (state, ))
                                    value_124 = _roots.keep(value_123())
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_121, value_122, value_125)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_131()
                                        return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8), (state, ))
                                    value_132 = _roots.keep(value_131())
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_129, value_130, value_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_135 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_139()
                                        return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57), (state, ))
                                    value_140 = _roots.keep(value_139())
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_137, value_138, value_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_143 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_147()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a), (state, ))
                                    value_148 = _roots.keep(value_147())
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_145, value_146, value_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_332935____a413ade538(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_155()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_332935____a413ade538, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_332935____a413ade538), (state, ))
                                    value_156 = _roots.keep(value_155())
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_153, value_154, value_157)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_163()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c), (state, ))
                                    value_164 = _roots.keep(value_163())
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_161, value_162, value_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_167 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_171()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb), (state, ))
                                    value_172 = _roots.keep(value_171())
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_169, value_170, value_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_73e301235121.fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_179()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f), (state, ))
                                    value_180 = _roots.keep(value_179())
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_177, value_178, value_181)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_183 = local_t2p_l3962_492dc2e43c_12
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
                                            return fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_187()
                                        return _Function(fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516), (state, ))
                                    value_188 = _roots.keep(value_187())
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_185, value_186, value_189)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_195()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b), (state, ))
                                    value_196 = _roots.keep(value_195())
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_193, value_194, value_197)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_199 = local_t2p_l3962_492dc2e43c_12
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
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_203()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754), (state, ))
                                    value_204 = _roots.keep(value_203())
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_201, value_202, value_205)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_207 = local_t2p_l3962_492dc2e43c_12
                                    if value_207.tag != 7:
                                        raise PortableFault(1, None)
                                    value_208 = value_207._read(0)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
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
                                    value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_209, value_210, value_214, value_215, value_216, value_217)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_219 = local_t2p_l3962_492dc2e43c_12
                            value_220 = _storage._read_tag_722c8d56560652(value_219, _roots.operands[-1])
                            value_221 = value_220 == 7
                            if value_221:
                                _stmt_stack.append([])
                                try:
                                    value_222 = local_t2p_l3962_492dc2e43c_12
                                    if value_222.tag != 7:
                                        raise PortableFault(1, None)
                                    value_223 = value_222._read(0)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell("Object")
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_224, value_225)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_227 = local_t2p_l3962_492dc2e43c_12
                            value_228 = _storage._copy_722c8d56560652(value_227, False)
                            state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.value, value_228)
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
                value_229 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.get()
                value_230 = _storage._copy_722c8d56560652(value_229, False)
                _roots.operands[0].append(value_230)
                return value_230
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

_linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd = False
def fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd(state, local_t2p_l4008_046f2d74c6_0, local_t2p_l4009_cdf33ca5a2_1, local_t2p_l4010_b5252ddb4f_2):
    "Generated function: fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd"
    global _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd = True
    with state._heap.frame(state, (local_t2p_l4008_046f2d74c6_0, local_t2p_l4009_cdf33ca5a2_1, local_t2p_l4010_b5252ddb4f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4008_046f2d74c6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    try:
                        value_7 = local_t2p_l4008_046f2d74c6_0.get()
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _roots.operands[0].append(value_8)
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
                value_9 = local_t2p_l4008_046f2d74c6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4009_cdf33ca5a2_1.get()
                if value_12:
                    value_13 = "toString"
                else:
                    value_13 = "valueOf"
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l4011_c61b790fac_15 = value_15
                _roots.scopes[-1].append(local_t2p_l4011_c61b790fac_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l4011_c61b790fac_15
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_19)
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l4011_c61b790fac_15
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l4008_046f2d74c6_0.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _storage._copy_722c8d56560652(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = _Vector([], 0)
                                    local_t2p_l4012_59799e1755_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l4012_59799e1755_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_26, value_31)
                            _stmt_stack[-1].append(value_32)
                            local_t2p_l4013_213f19be97_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l4013_213f19be97_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l4013_213f19be97_32
                            value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                            value_36 = value_35 != 7
                            if value_36:
                                try:
                                    value_37 = local_t2p_l4013_213f19be97_32
                                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                                    _roots.operands[0].append(value_38)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l4008_046f2d74c6_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4009_cdf33ca5a2_1.get()
                if value_42:
                    value_43 = "valueOf"
                else:
                    value_43 = "toString"
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l4014_ca4dec885d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l4014_ca4dec885d_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l4014_ca4dec885d_45
                value_48 = _storage._copy_722c8d56560652(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_49)
                if value_50:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l4014_ca4dec885d_45
                            value_52 = _storage._copy_722c8d56560652(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l4008_046f2d74c6_0.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _storage._copy_722c8d56560652(value_54, False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = _Vector([], 0)
                                    local_t2p_l4015_896f53eff5_57 = _roots.bind(_Cell(value_57))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_59 = _roots.keep(local_t2p_l4015_896f53eff5_57)
                                value_60 = value_59
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_53, value_56, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l4016_97cbceb547_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l4016_97cbceb547_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l4016_97cbceb547_62
                            value_65 = _storage._read_tag_722c8d56560652(value_64, _roots.operands[-1])
                            value_66 = value_65 != 7
                            if value_66:
                                try:
                                    value_67 = local_t2p_l4016_97cbceb547_62
                                    value_68 = _storage._copy_722c8d56560652(value_67, False)
                                    _roots.operands[0].append(value_68)
                                    return value_68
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
                value_69 = local_t2p_l4010_b5252ddb4f_2.get()
                value_70 = value_69 + "Cannot convert object to primitive value"
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_71)
                _stmt_stack[-1].append(value_72)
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

_linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636 = False
def fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636(state, local_t2p_l4173_52b6423e01_0, local_t2p_l4174_f3975c7735_1):
    "Generated function: fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636"
    global _linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636 = True
    with state._heap.frame(state, (local_t2p_l4173_52b6423e01_0, local_t2p_l4174_f3975c7735_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4174_f3975c7735_1.get()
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
                local_t2p_l4175_535f7753a5_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4175_535f7753a5_8
                value_11 = value_10 < 0.0
                if value_11:
                    if 0.0 == 0.0:
                        value_13 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_13 = 0.0 / 0.0
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l4175_535f7753a5_8
                    value_15 = value_14 == 0.0
                    if value_15:
                        value_17 = local_t2p_l4175_535f7753a5_8
                        value_16 = value_17
                    else:
                        value_18 = local_t2p_l4175_535f7753a5_8
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(0.5)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_power_385957____87d4206a12(state, value_19, value_20)
                        value_16 = value_21
                    value_12 = value_16
                value_22 = value_12
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
                _stmt_stack[-1].append(value_23)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3 = False
def fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, local_t2p_l4197_5c10c27231_0, local_t2p_l4198_1b4684e31d_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3"
    global _linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3 = True
    with state._heap.frame(state, (local_t2p_l4197_5c10c27231_0, local_t2p_l4198_1b4684e31d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4197_5c10c27231_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 3
                if value_5:
                    try:
                        value_6 = local_t2p_l4197_5c10c27231_0.get()
                        if value_6.tag != 3:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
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
                value_8 = local_t2p_l4197_5c10c27231_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l4197_5c10c27231_0.get()
                            if value_11.tag != 7:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                            value_15 = _storage._copy_bd2038ed2e069f(value_14, False)
                            local_t2p_l4199_b8f3c66a10_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l4199_b8f3c66a10_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l4199_b8f3c66a10_15
                            value_18 = _storage._read_tag_bd2038ed2e069f(value_17, _roots.operands[-1])
                            value_19 = value_18 == 21
                            value_20 = value_19
                            if value_19:
                                value_21 = local_t2p_l4199_b8f3c66a10_15
                                if value_21.tag != 21:
                                    raise PortableFault(1, None)
                                value_22 = value_21._read(0)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                                value_24 = value_23 == 3
                                value_20 = value_24
                            if value_20:
                                try:
                                    value_25 = local_t2p_l4199_b8f3c66a10_15
                                    if value_25.tag != 21:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    if value_26.tag != 3:
                                        raise PortableFault(1, None)
                                    value_27 = value_26._read(0)
                                    return value_27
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
                value_28 = local_t2p_l4198_1b4684e31d_1.get()
                value_29 = "Number.prototype." + value_28
                value_30 = value_29 + " requires that 'this' be a Number"
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_31)
                _stmt_stack[-1].append(value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95 = False
def fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95(state, local_t2p_l4236_f57f35920f_0, local_t2p_l4237_3c4a466ad6_1):
    "Generated function: fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95"
    global _linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95 = True
    with state._heap.frame(state, (local_t2p_l4236_f57f35920f_0, local_t2p_l4237_3c4a466ad6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4237_3c4a466ad6_1.get()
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
                local_t2p_l4238_faa1db3e32_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l4238_faa1db3e32_8
                value_11 = local_t2p_l4238_faa1db3e32_8
                value_12 = value_10 != value_11
                value_13 = value_12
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

_linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63 = False
def fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63(state, local_t2p_l4250_44b32217f4_0, local_t2p_l4251_6a86f525d6_1, local_t2p_l4252_fea0afc20e_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63"
    global _linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63 = True
    with state._heap.frame(state, (local_t2p_l4250_44b32217f4_0, local_t2p_l4251_6a86f525d6_1, local_t2p_l4252_fea0afc20e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4250_44b32217f4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4251_6a86f525d6_1.get()
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4252_fea0afc20e_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_6, value_10, value_12)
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

def fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8(state, local_t2p_l4268_6a1e7d0e44_0, local_t2p_l4269_8145876937_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8"
    with state._heap.frame(state, (local_t2p_l4268_6a1e7d0e44_0, local_t2p_l4269_8145876937_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4268_6a1e7d0e44_0.get()
                value_4 = local_t2p_l4269_8145876937_1.get()
                value_5 = value_3 == value_4
                if value_5:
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
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l4268_6a1e7d0e44_0.get()
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l4270_0a9a859562_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l4270_0a9a859562_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l4269_8145876937_1.get()
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = value_16(value_15)
                        local_t2p_l4271_6545b11008_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l4271_6545b11008_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060(state, value_13, value_21)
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

def fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060(state, local_t2p_l4272_dfcda0a17f_0, local_t2p_l4273_33d9de1bca_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060"
    with state._heap.frame(state, (local_t2p_l4272_dfcda0a17f_0, local_t2p_l4273_33d9de1bca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4272_dfcda0a17f_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l4273_33d9de1bca_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 < value_12
                if value_13:
                    value_15 = local_t2p_l4272_dfcda0a17f_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_14 = value_19
                else:
                    value_20 = local_t2p_l4273_33d9de1bca_1.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_14 = value_24
                local_t2p_l4274_301e01ba8d_24 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l4275_4887de9b97_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_27 = local_t2p_l4275_4887de9b97_25
                            value_28 = local_t2p_l4274_301e01ba8d_24
                            value_29 = value_27 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l4272_dfcda0a17f_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l4275_4887de9b97_25
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                value_37 = local_t2p_l4273_33d9de1bca_1.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l4275_4887de9b97_25
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                value_43 = value_36 != value_42
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l4272_dfcda0a17f_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l4275_4887de9b97_25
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
                                        value_50 = local_t2p_l4273_33d9de1bca_1.get()
                                        _stmt_stack[-1].append(value_50)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l4275_4887de9b97_25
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
                                        value_56 = value_49 < value_55
                                        if value_56:
                                            value_58 = -(1.0)
                                            value_57 = value_58
                                        else:
                                            value_57 = 1.0
                                        return value_57
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_59 = local_t2p_l4275_4887de9b97_25
                                value_60 = value_59 + 1.0
                                local_t2p_l4275_4887de9b97_25 = value_60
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
                value_61 = local_t2p_l4272_dfcda0a17f_0.get()
                _stmt_stack[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _stmt_stack[-1].append(value_62)
                value_63 = len(value_62.cells)
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_66 = local_t2p_l4273_33d9de1bca_1.get()
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = len(value_67.cells)
                value_69 = int(value_68) & ((1 << 64) - 1)
                value_70 = float(value_69)
                value_71 = value_65 == value_70
                if value_71:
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
                value_72 = local_t2p_l4272_dfcda0a17f_0.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = len(value_73.cells)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = float(value_75)
                value_77 = local_t2p_l4273_33d9de1bca_1.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = float(value_80)
                value_82 = value_76 < value_81
                if value_82:
                    value_84 = -(1.0)
                    value_83 = value_84
                else:
                    value_83 = 1.0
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

_linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087 = False
def fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, local_t2p_l4287_78a9bb7e94_0, local_t2p_l4288_bb71eeed3c_1):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087"
    global _linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087 = True
    with state._heap.frame(state, (local_t2p_l4287_78a9bb7e94_0, local_t2p_l4288_bb71eeed3c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4287_78a9bb7e94_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4289_96c43f19d3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4289_96c43f19d3_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l4289_96c43f19d3_6
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                        value_11 = not (value_10)
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l4289_96c43f19d3_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            value_16 = local_t2p_l4288_bb71eeed3c_1.get()
                            value_17 = value_15 <= value_16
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
                            value_19 = local_t2p_l4289_96c43f19d3_6
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l4289_96c43f19d3_6
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_23, value_27)
                            local_t2p_l4290_48f6d03f1f_28 = value_28
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l4290_48f6d03f1f_28
                            value_31 = value_30 < 0.0
                            if value_31:
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l4289_96c43f19d3_6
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_39 = local_t2p_l4289_96c43f19d3_6
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_38 = value_40
                            except PortableFault as value_41:
                                value_37 = value_41
                                value_38 = None
                            value_42 = local_t2p_l4290_48f6d03f1f_28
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
                            value_44 = local_t2p_l4289_96c43f19d3_6
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                            local_t2p_l4291_a93d966478_46 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_48 = None
                            try:
                                value_50 = local_t2p_l4289_96c43f19d3_6
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_49 = value_51
                            except PortableFault as value_52:
                                value_48 = value_52
                                value_49 = None
                            value_53 = local_t2p_l4289_96c43f19d3_6
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                            value_56 = value_55 + 1.0
                            if value_48 is not None:
                                raise value_48
                            value_49._cell(2).value = value_56
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l4291_a93d966478_46
                            value_58 = local_t2p_l4288_bb71eeed3c_1.get()
                            value_59 = value_57 == value_58
                            if value_59:
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l4289_96c43f19d3_6
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l4290_48f6d03f1f_28
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_64, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    _roots.operands[0].append(value_67)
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_68)
                return value_68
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

_linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141 = False
def fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141(state, local_t2p_l4292_f2f1684746_0, local_t2p_l4293_e9a95daf35_1):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141"
    global _linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141, unit_4d89f1d7a209, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141 = True
    with state._heap.frame(state, (local_t2p_l4292_f2f1684746_0, local_t2p_l4293_e9a95daf35_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4292_f2f1684746_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4294_6c49dd3e9d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4294_6c49dd3e9d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l4294_6c49dd3e9d_6
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                        value_11 = not (value_10)
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l4294_6c49dd3e9d_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            value_16 = local_t2p_l4293_e9a95daf35_1.get()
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
                            value_19 = local_t2p_l4294_6c49dd3e9d_6
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l4294_6c49dd3e9d_6
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_23, value_27)
                            local_t2p_l4295_72d754f6b5_28 = value_28
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l4295_72d754f6b5_28
                            value_31 = value_30 < 0.0
                            if value_31:
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l4294_6c49dd3e9d_6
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
                                        value_39 = local_t2p_l4294_6c49dd3e9d_6
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_38 = value_40
                                    except PortableFault as value_41:
                                        value_37 = value_41
                                        value_38 = None
                                    value_42 = local_t2p_l4295_72d754f6b5_28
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
                                        value_46 = local_t2p_l4294_6c49dd3e9d_6
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = local_t2p_l4294_6c49dd3e9d_6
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
                with _roots.heap.scope_context:
                    try:
                        value_53 = _Vector([], 0)
                        local_t2p_l4296_4536c748fc_53 = _roots.bind(_Cell(value_53))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l4296_4536c748fc_53)
                    value_56 = value_55
                local_t2p_l4297_842e97df38_56 = value_56
                _roots.scopes[-1].append(local_t2p_l4297_842e97df38_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l4294_6c49dd3e9d_6
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                        value_61 = not (value_60)
                        value_62 = value_61
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_62:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l4292_f2f1684746_0.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _storage._copy_722c8d56560652(value_63, False)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l4294_6c49dd3e9d_6
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_65, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l4298_4e0839c57d_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l4298_4e0839c57d_70)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l4294_6c49dd3e9d_6
                                if value_72 is None:
                                    raise PortableFault(1, None)
                                value_73 = value_72.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = (value_73._fields[3].get() if value_73._addressed & (1 << 3) else value_73._fields[3])
                                value_75 = not (value_74)
                                if value_75:
                                    _stmt_stack.append([])
                                    try:
                                        value_76 = local_t2p_l4297_842e97df38_56
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = local_t2p_l4298_4e0839c57d_70
                                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = value_77.capacity
                                        try:
                                            value_77.cells.append(_Cell(value_79))
                                            value_81 = len(value_77.cells)
                                            value_77.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                                            if value_77.capacity != value_80:
                                                value_77.owner = object()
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
                value_82 = local_t2p_l4297_842e97df38_56
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_83)
                _stmt_stack[-1].append(value_84)
                _roots.operands[0].append(value_84)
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

_linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf = False
def fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf(state, local_t2p_l4311_48b617a487_0, local_t2p_l4312_a46070ef31_1):
    "Generated function: fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf"
    global _linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf = True
    with state._heap.frame(state, (local_t2p_l4311_48b617a487_0, local_t2p_l4312_a46070ef31_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l4313_6f09dfef19_3 = value_3
                _roots.scopes[-1].append(local_t2p_l4313_6f09dfef19_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4313_6f09dfef19_3
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4311_48b617a487_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4312_a46070ef31_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, value_7, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l4313_6f09dfef19_3
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d = False
def fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d(state, local_t2p_l4330_20a0f63e1a_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d"
    global _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d = True
    with state._heap.frame(state, (local_t2p_l4330_20a0f63e1a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l4330_20a0f63e1a_0.get()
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

_linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce = False
def fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8 = False
def fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8(state):
    "Generated function: fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8"
    global _linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8 = False
def fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8(state):
    "Generated function: fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8"
    global _linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874 = False
def fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0(state)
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

def fn_t2p_rt_core_ts_t2p_top_272978_done___ini_6b737f1361(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272978_done___ini_6b737f1361"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c = False
def fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6 = False
def fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275589____ea63834306(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3 = False
def fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_408857____1423f38824(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e4dcaa4e52 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e4dcaa4e52(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e4dcaa4e52"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e4dcaa4e52, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e4dcaa4e52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e4dcaa4e52 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_035c953b28 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_035c953b28(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_035c953b28"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_035c953b28, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_035c953b28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_035c953b28 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_485a7cceb0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_485a7cceb0(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_485a7cceb0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_485a7cceb0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_485a7cceb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_485a7cceb0 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5833b1b00 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5833b1b00(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5833b1b00"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5833b1b00, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5833b1b00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c5833b1b00 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d98e73c0b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d98e73c0b(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d98e73c0b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d98e73c0b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d98e73c0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9d98e73c0b = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aacf3ad93 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aacf3ad93(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aacf3ad93"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aacf3ad93, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aacf3ad93:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aacf3ad93 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_functionPrototype_66392___7c8f9d04e9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8df4fec43 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8df4fec43(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8df4fec43"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8df4fec43, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8df4fec43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a8df4fec43 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d18f041d8c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d18f041d8c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d18f041d8c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d18f041d8c, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d18f041d8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d18f041d8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272417_done___ini_d984d8425b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3b20eec579 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3b20eec579(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3b20eec579"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3b20eec579, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3b20eec579:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3b20eec579 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81d6dc4961 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81d6dc4961(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81d6dc4961"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81d6dc4961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81d6dc4961:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_81d6dc4961 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_272890_done___ini_ca705664d3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2eabb9f0dc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2eabb9f0dc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2eabb9f0dc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2eabb9f0dc, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2eabb9f0dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2eabb9f0dc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9e23690fbc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9e23690fbc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9e23690fbc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9e23690fbc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9e23690fbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9e23690fbc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275069_done___ini_6410fc9f11(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_70d1887acd = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_70d1887acd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_70d1887acd"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_70d1887acd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_70d1887acd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_70d1887acd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cd697d71ec = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cd697d71ec(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cd697d71ec"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cd697d71ec, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cd697d71ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_cd697d71ec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5d11c7c61f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5d11c7c61f(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5d11c7c61f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5d11c7c61f, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5d11c7c61f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5d11c7c61f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_realmHostInstalled_404937_808381be74(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_83b7c67c04 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_83b7c67c04(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_83b7c67c04"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_83b7c67c04, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_83b7c67c04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_83b7c67c04 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_408485_done___ini_0be1643ba4(state)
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
