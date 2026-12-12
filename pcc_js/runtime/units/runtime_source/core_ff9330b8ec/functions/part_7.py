# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _descriptor_index

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e = False
def fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e(state, local_t2p_l632_8be0073996_0):
    "Generated function: fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e"
    global _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSwapExecutionScope_1716_b0398c301e = True
    with state._heap.frame(state, (local_t2p_l632_8be0073996_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_executionScope_1518____db11b10ff8.get()
                local_t2p_l633_e0a42c7c9f_2 = value_2
                _roots.scopes[-1].append(local_t2p_l633_e0a42c7c9f_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l632_8be0073996_0.get()
                state.global_t2p_rt_core_ts_executionScope_1518____db11b10ff8.value = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l633_e0a42c7c9f_2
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

_linked_fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d = False
def fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d(state, local_t2p_l682_ba80ab6d2f_0):
    "Generated function: fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d"
    global _linked_fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d = True
    with state._heap.frame(state, (local_t2p_l682_ba80ab6d2f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l683_80b808841d_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l683_80b808841d_2)
                    value_5 = value_4
                local_t2p_l684_6b13b4dad6_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l685_bed57af6b0_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l685_bed57af6b0_6
                            value_9 = local_t2p_l682_ba80ab6d2f_0.get()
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
                                    value_16 = local_t2p_l682_ba80ab6d2f_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l685_bed57af6b0_6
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
                                    local_t2p_l686_92366ffb5a_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l686_92366ffb5a_21)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_23 = local_t2p_l684_6b13b4dad6_5.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = len(value_24.cells)
                                    value_26 = int(value_25) & ((1 << 64) - 1)
                                    value_27 = float(value_26)
                                    local_t2p_l687_bc56bf406b_27 = value_27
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
                                            value_29 = local_t2p_l687_bc56bf406b_27
                                            value_30 = value_29 > 0.0
                                            value_31 = value_30
                                            if value_30:
                                                value_32 = local_t2p_l684_6b13b4dad6_5.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = local_t2p_l687_bc56bf406b_27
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
                                                value_42 = local_t2p_l686_92366ffb5a_21
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStringCompare_284259____9fe7a8da1e(state, value_41, value_45)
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
                                                nonlocal local_t2p_l685_bed57af6b0_6, local_t2p_l687_bc56bf406b_27
                                                try:
                                                    value_50 = local_t2p_l687_bc56bf406b_27
                                                    value_51 = value_50 - 1.0
                                                    local_t2p_l687_bc56bf406b_27 = value_51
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
                                    value_52 = local_t2p_l687_bc56bf406b_27
                                    value_53 = value_52 > 0.0
                                    value_54 = value_53
                                    if value_53:
                                        value_55 = local_t2p_l684_6b13b4dad6_5.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l687_bc56bf406b_27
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
                                        value_64 = local_t2p_l686_92366ffb5a_21
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                        value_67 = value_63 == value_66
                                        value_54 = value_67
                                    value_68 = value_54
                                    if not value_54:
                                        value_69 = local_t2p_l687_bc56bf406b_27
                                        value_70 = local_t2p_l684_6b13b4dad6_5.get()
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
                                            value_77 = local_t2p_l684_6b13b4dad6_5.get()
                                            _stmt_stack[-1].append(value_77)
                                            if value_77 is None:
                                                raise PortableFault(1, None)
                                            value_78 = value_77.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = local_t2p_l687_bc56bf406b_27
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
                                            value_85 = local_t2p_l686_92366ffb5a_21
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
                                            nonlocal local_t2p_l685_bed57af6b0_6, local_t2p_l687_bc56bf406b_27
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = _Cell("t2p: duplicate module namespace export")
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_90)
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
                                    value_92 = local_t2p_l684_6b13b4dad6_5.get()
                                    _stmt_stack[-1].append(value_92)
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _stmt_stack[-1].append(value_93)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_94 = local_t2p_l686_92366ffb5a_21
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                                            value_97 = local_t2p_l686_92366ffb5a_21
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97.get()
                                            value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                            value_100 = local_t2p_l686_92366ffb5a_21
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(value_96, value_99, value_102)
                                            local_t2p_l688_493fa9e565_103 = _roots.bind(_Cell(value_103))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = _roots.keep(local_t2p_l688_493fa9e565_103)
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
                                        value_109 = local_t2p_l684_6b13b4dad6_5.get()
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_111 = len(value_110.cells)
                                        value_112 = int(value_111) & ((1 << 64) - 1)
                                        value_113 = float(value_112)
                                        value_114 = value_113 - 1.0
                                        local_t2p_l689_b1b645e8d3_114 = value_114
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_116 = local_t2p_l689_b1b645e8d3_114
                                                value_117 = local_t2p_l687_bc56bf406b_27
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
                                                    nonlocal local_t2p_l685_bed57af6b0_6, local_t2p_l687_bc56bf406b_27, local_t2p_l689_b1b645e8d3_114
                                                    try:
                                                        value_121 = None
                                                        try:
                                                            value_123 = local_t2p_l684_6b13b4dad6_5.get()
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            value_122 = value_124
                                                        except PortableFault as value_125:
                                                            value_121 = value_125
                                                            value_122 = None
                                                        value_126 = local_t2p_l689_b1b645e8d3_114
                                                        value_127 = value_126
                                                        if math.isnan(value_127):
                                                            value_127 = 0
                                                        elif math.isinf(value_127):
                                                            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                                        else:
                                                            value_127 = int(value_127)
                                                        value_128 = int(value_127) & ((1 << 64) - 1)
                                                        value_129 = local_t2p_l684_6b13b4dad6_5.get()
                                                        if value_129 is None:
                                                            raise PortableFault(1, None)
                                                        value_130 = value_129.get()
                                                        value_131 = local_t2p_l689_b1b645e8d3_114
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
                                                    nonlocal local_t2p_l685_bed57af6b0_6, local_t2p_l687_bc56bf406b_27, local_t2p_l689_b1b645e8d3_114
                                                    try:
                                                        value_137 = local_t2p_l689_b1b645e8d3_114
                                                        value_138 = value_137 - 1.0
                                                        local_t2p_l689_b1b645e8d3_114 = value_138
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
                                        value_141 = local_t2p_l684_6b13b4dad6_5.get()
                                        _stmt_stack[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_140 = value_142
                                    except PortableFault as value_143:
                                        value_139 = value_143
                                        value_140 = None
                                    value_144 = local_t2p_l687_bc56bf406b_27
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
                                            value_147 = local_t2p_l686_92366ffb5a_21
                                            if value_147 is None:
                                                raise PortableFault(1, None)
                                            value_148 = value_147.get()
                                            value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                            value_150 = local_t2p_l686_92366ffb5a_21
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150.get()
                                            value_152 = (value_151._fields[1].get() if value_151._addressed & (1 << 1) else value_151._fields[1])
                                            value_153 = local_t2p_l686_92366ffb5a_21
                                            if value_153 is None:
                                                raise PortableFault(1, None)
                                            value_154 = value_153.get()
                                            value_155 = (value_154._fields[2].get() if value_154._addressed & (1 << 2) else value_154._fields[2])
                                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(value_149, value_152, value_155)
                                            local_t2p_l690_e5fb00f723_156 = _roots.bind(_Cell(value_156))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_158 = _roots.keep(local_t2p_l690_e5fb00f723_156)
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
                                value_160 = local_t2p_l685_bed57af6b0_6
                                value_161 = value_160 + 1.0
                                local_t2p_l685_bed57af6b0_6 = value_161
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
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l684_6b13b4dad6_5.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(30, [value_165])
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_163, value_167)
                _stmt_stack[-1].append(value_168)
                local_t2p_l691_23161ab220_168 = value_168
                _roots.scopes[-1].append(local_t2p_l691_23161ab220_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_170 = None
                try:
                    value_172 = local_t2p_l691_23161ab220_168
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172.get()
                    value_171 = value_173
                except PortableFault as value_174:
                    value_170 = value_174
                    value_171 = None
                if value_170 is not None:
                    raise value_170
                value_171._cell(7).value = "Module"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_175 = local_t2p_l691_23161ab220_168
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_177)
                value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("Module")
                _stmt_stack[-1].append(value_180)
                value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(False)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(False)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(False)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_176, value_179, value_182, value_183, value_184, value_185)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_189 = local_t2p_l691_23161ab220_168
                    if value_189 is None:
                        raise PortableFault(1, None)
                    value_190 = value_189.get()
                    value_188 = value_190
                except PortableFault as value_191:
                    value_187 = value_191
                    value_188 = None
                if value_187 is not None:
                    raise value_187
                value_188._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_192 = local_t2p_l691_23161ab220_168
                value_193 = value_192
                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_193,))
                _roots.operands[0].append(value_194)
                return value_194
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

_linked_fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5 = False
def fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, local_t2p_l748_c69dc87999_0, local_t2p_l749_43b5bcfde9_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5"
    global _linked_fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5, unit_4d89f1d7a209, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _descriptor_index.ordinary_slot(local_t2p_l748_c69dc87999_0, local_t2p_l749_43b5bcfde9_1, raw_lookup=True)
            if _value is not None:
                _result = float(_value)
                state._heap.poll((state, local_t2p_l748_c69dc87999_0, local_t2p_l749_43b5bcfde9_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l748_c69dc87999_0, local_t2p_l749_43b5bcfde9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l748_c69dc87999_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_798546d244897c(value_5, False)
                local_t2p_l750_a99328a5cb_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l750_a99328a5cb_6.get()
                _stmt_stack[-1].append(value_8)
                value_10 = _storage._read_tag_798546d244897c(value_8, _stmt_stack[-1])
                value_11 = value_10 == 16
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l750_a99328a5cb_6.get()
                            _stmt_stack[-1].append(value_12)
                            if value_12.tag != 16:
                                raise PortableFault(1, None)
                            value_13 = value_12.cells[0].get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l749_43b5bcfde9_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                            _stmt_stack[-1].append(value_15)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_16 = value_13.invoke(value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l751_0ff01b33b6_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l751_0ff01b33b6_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l751_0ff01b33b6_16
                            value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                            value_20 = value_19 == 0
                            if value_20:
                                _stmt_stack.append([])
                                try:
                                    value_21 = None
                                    try:
                                        value_23 = local_t2p_l748_c69dc87999_0.get()
                                        _stmt_stack[-1].append(value_23)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        _stmt_stack[-1].append(value_24)
                                        value_22 = value_24
                                    except PortableFault as value_25:
                                        value_21 = value_25
                                        value_22 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_26 = _Vector([], 0)
                                            local_t2p_l752_f592c34038_26 = _roots.bind(_Cell(value_26))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_28 = _roots.keep(local_t2p_l752_f592c34038_26)
                                        value_29 = value_28
                                    if value_21 is not None:
                                        raise value_21
                                    value_22._cell(3).value = value_29
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_30 = -(1.0)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l749_43b5bcfde9_1.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l751_0ff01b33b6_16
                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_32, value_34, value_35, value_36, False, True, True, True, ""))
                                    local_t2p_l753_373fe7cb50_37 = _roots.bind(_Cell(value_37))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = _roots.keep(local_t2p_l753_373fe7cb50_37)
                                value_40 = value_39
                            local_t2p_l754_13cbea76dc_40 = value_40
                            _roots.scopes[-1].append(local_t2p_l754_13cbea76dc_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = None
                            try:
                                value_44 = local_t2p_l748_c69dc87999_0.get()
                                _stmt_stack[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            except PortableFault as value_46:
                                value_42 = value_46
                                value_43 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_47 = local_t2p_l754_13cbea76dc_40
                                    value_48 = _Cell(value_47)
                                    value_49 = _Vector([value_48], 1)
                                    local_t2p_l755_ee96717f92_49 = _roots.bind(_Cell(value_49))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = _roots.keep(local_t2p_l755_ee96717f92_49)
                                value_52 = value_51
                            if value_42 is not None:
                                raise value_42
                            value_43._cell(3).value = value_52
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_53 = local_t2p_l749_43b5bcfde9_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._read_tag_37f69ecb266d05(value_53, _roots.operands[-1])
                value_55 = value_54 != 4
                value_56 = value_55
                if value_55:
                    value_57 = local_t2p_l749_43b5bcfde9_1.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = _storage._read_tag_37f69ecb266d05(value_57, _roots.operands[-1])
                    value_59 = value_58 != 5
                    value_56 = value_59
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_60 = _Cell("t2p: property key must be String or Symbol")
                        _stmt_stack[-1].append(value_60)
                        value_61 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_60)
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
                        value_62 = -(1.0)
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
            with _roots.heap.statement_context:
                value_63 = local_t2p_l748_c69dc87999_0.get()
                _stmt_stack[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[10].get() if value_64._addressed & (1 << 10) else value_64._fields[10])
                value_66 = value_65 != ""
                if value_66:
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l749_43b5bcfde9_1.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _storage._read_tag_37f69ecb266d05(value_67, _roots.operands[-1])
                        value_69 = value_68 == 5
                        if value_69:
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l748_c69dc87999_0.get()
                                _stmt_stack[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = (value_71._fields[12].get() if value_71._addressed & (1 << 12) else value_71._fields[12])
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l749_43b5bcfde9_1.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866(state, value_73, value_76)
                                value_78 = not (value_77)
                                if value_78:
                                    _stmt_stack.append([])
                                    try:
                                        value_79 = local_t2p_l748_c69dc87999_0.get()
                                        _stmt_stack[-1].append(value_79)
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = (value_80._fields[10].get() if value_80._addressed & (1 << 10) else value_80._fields[10])
                                        value_82 = "t2p: " + value_81
                                        value_83 = value_82 + " symbol properties are not translated yet"
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_84)
                                        _stmt_stack[-1].append(value_85)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_86 = -(1.0)
                                        return value_86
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l756_af3588b420_86 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_88 = local_t2p_l756_af3588b420_86
                                            value_89 = local_t2p_l748_c69dc87999_0.get()
                                            if value_89 is None:
                                                raise PortableFault(1, None)
                                            value_90 = value_89.get()
                                            value_91 = (value_90._fields[11].get() if value_90._addressed & (1 << 11) else value_90._fields[11])
                                            if value_91 is None:
                                                raise PortableFault(1, None)
                                            value_92 = value_91.get()
                                            value_93 = len(value_92.cells)
                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                            value_95 = float(value_94)
                                            value_96 = value_88 < value_95
                                            value_97 = value_96
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_97:
                                            break
                                        try:
                                            def value_98():
                                                nonlocal local_t2p_l756_af3588b420_86
                                                with _roots.heap.statement_context:
                                                    value_99 = local_t2p_l748_c69dc87999_0.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    if value_99 is None:
                                                        raise PortableFault(1, None)
                                                    value_100 = value_99.get()
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = (value_100._fields[11].get() if value_100._addressed & (1 << 11) else value_100._fields[11])
                                                    _stmt_stack[-1].append(value_101)
                                                    if value_101 is None:
                                                        raise PortableFault(1, None)
                                                    value_102 = value_101.get()
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = local_t2p_l756_af3588b420_86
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
                                                    value_107 = local_t2p_l749_43b5bcfde9_1.get()
                                                    _stmt_stack[-1].append(value_107)
                                                    if value_107.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_108 = value_107._read(0)
                                                    value_109 = value_106 == value_108
                                                    if value_109:
                                                        with _roots.heap.statement_context:
                                                            value_110 = local_t2p_l748_c69dc87999_0.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            if value_110 is None:
                                                                raise PortableFault(1, None)
                                                            value_111 = value_110.get()
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = (value_111._fields[10].get() if value_111._addressed & (1 << 10) else value_111._fields[10])
                                                            value_113 = "t2p: " + value_112
                                                            value_114 = value_113 + "."
                                                            value_115 = local_t2p_l749_43b5bcfde9_1.get()
                                                            _stmt_stack[-1].append(value_115)
                                                            if value_115.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_116 = value_115._read(0)
                                                            value_117 = value_114 + value_116
                                                            value_118 = value_117 + " is not translated yet"
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                        with _roots.heap.statement_context:
                                                            value_121 = -(1.0)
                                                            return (value_121,)
                                                    else:
                                                        pass
                                            _forwarded = value_98()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_122():
                                                nonlocal local_t2p_l756_af3588b420_86
                                                try:
                                                    value_123 = local_t2p_l756_af3588b420_86
                                                    value_124 = value_123 + 1.0
                                                    local_t2p_l756_af3588b420_86 = value_124
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_122()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                else:
                    pass
            with _roots.heap.statement_context:
                value_125 = local_t2p_l750_a99328a5cb_6.get()
                _stmt_stack[-1].append(value_125)
                value_127 = _storage._read_tag_798546d244897c(value_125, _stmt_stack[-1])
                value_128 = value_127 == 32
                if value_128:
                    with _roots.heap.statement_context:
                        value_129 = local_t2p_l749_43b5bcfde9_1.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _storage._read_tag_37f69ecb266d05(value_129, _roots.operands[-1])
                        value_131 = value_130 == 5
                        if value_131:
                            _stmt_stack.append([])
                            try:
                                value_132 = local_t2p_l750_a99328a5cb_6.get()
                                _stmt_stack[-1].append(value_132)
                                if value_132.tag != 32:
                                    raise PortableFault(1, None)
                                value_133 = value_132.cells[5].get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l749_43b5bcfde9_1.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_knownSymbolKey_20067____a614958866(state, value_134, value_137)
                                value_139 = not (value_138)
                                if value_139:
                                    _stmt_stack.append([])
                                    try:
                                        value_140 = local_t2p_l750_a99328a5cb_6.get()
                                        _stmt_stack[-1].append(value_140)
                                        if value_140.tag != 32:
                                            raise PortableFault(1, None)
                                        value_141 = value_140.cells[0].get()
                                        value_142 = "t2p: " + value_141
                                        value_143 = value_142 + " symbol properties are not translated yet"
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_144)
                                        _stmt_stack[-1].append(value_145)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_146 = -(1.0)
                                        return value_146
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
                            try:
                                value_147 = local_t2p_l750_a99328a5cb_6.get()
                                if value_147.tag != 32:
                                    raise PortableFault(1, None)
                                value_148 = value_147.cells[3].get()
                                local_t2p_l757_7ae637eae5_148 = value_148
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l758_dbb6fcd482_149 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_151 = local_t2p_l758_dbb6fcd482_149
                                            value_152 = local_t2p_l750_a99328a5cb_6.get()
                                            if value_152.tag != 32:
                                                raise PortableFault(1, None)
                                            value_153 = value_152.cells[1].get()
                                            if value_153 is None:
                                                raise PortableFault(1, None)
                                            value_154 = value_153.get()
                                            value_155 = len(value_154.cells)
                                            value_156 = int(value_155) & ((1 << 64) - 1)
                                            value_157 = float(value_156)
                                            value_158 = value_151 < value_157
                                            value_159 = value_158
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_159:
                                            break
                                        try:
                                            def value_160():
                                                nonlocal local_t2p_l757_7ae637eae5_148, local_t2p_l758_dbb6fcd482_149
                                                with _roots.heap.statement_context:
                                                    value_161 = local_t2p_l750_a99328a5cb_6.get()
                                                    _stmt_stack[-1].append(value_161)
                                                    if value_161.tag != 32:
                                                        raise PortableFault(1, None)
                                                    value_162 = value_161.cells[1].get()
                                                    _stmt_stack[-1].append(value_162)
                                                    if value_162 is None:
                                                        raise PortableFault(1, None)
                                                    value_163 = value_162.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = local_t2p_l758_dbb6fcd482_149
                                                    value_165 = value_164
                                                    if math.isnan(value_165):
                                                        value_165 = 0
                                                    elif math.isinf(value_165):
                                                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                                    else:
                                                        value_165 = int(value_165)
                                                    value_166 = int(value_165) & ((1 << 64) - 1)
                                                    if value_166 < 0 or value_166 >= len(value_163.cells):
                                                        raise PortableFault(1, None)
                                                    value_167 = value_163.cells[value_166].get()
                                                    value_168 = local_t2p_l749_43b5bcfde9_1.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    if value_168.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168._read(0)
                                                    value_170 = value_167 == value_169
                                                    if value_170:
                                                        try:
                                                            local_t2p_l757_7ae637eae5_148 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_160()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_171():
                                                nonlocal local_t2p_l757_7ae637eae5_148, local_t2p_l758_dbb6fcd482_149
                                                try:
                                                    value_172 = local_t2p_l758_dbb6fcd482_149
                                                    value_173 = value_172 + 1.0
                                                    local_t2p_l758_dbb6fcd482_149 = value_173
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_171()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l759_cb36c8a1f3_173 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_175 = local_t2p_l759_cb36c8a1f3_173
                                            value_176 = local_t2p_l750_a99328a5cb_6.get()
                                            if value_176.tag != 32:
                                                raise PortableFault(1, None)
                                            value_177 = value_176.cells[4].get()
                                            if value_177 is None:
                                                raise PortableFault(1, None)
                                            value_178 = value_177.get()
                                            value_179 = len(value_178.cells)
                                            value_180 = int(value_179) & ((1 << 64) - 1)
                                            value_181 = float(value_180)
                                            value_182 = value_175 < value_181
                                            value_183 = value_182
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_183:
                                            break
                                        try:
                                            def value_184():
                                                nonlocal local_t2p_l757_7ae637eae5_148, local_t2p_l759_cb36c8a1f3_173
                                                with _roots.heap.statement_context:
                                                    value_185 = local_t2p_l750_a99328a5cb_6.get()
                                                    _stmt_stack[-1].append(value_185)
                                                    if value_185.tag != 32:
                                                        raise PortableFault(1, None)
                                                    value_186 = value_185.cells[4].get()
                                                    _stmt_stack[-1].append(value_186)
                                                    if value_186 is None:
                                                        raise PortableFault(1, None)
                                                    value_187 = value_186.get()
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = local_t2p_l759_cb36c8a1f3_173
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
                                                    value_192 = local_t2p_l749_43b5bcfde9_1.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    if value_192.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_193 = value_192._read(0)
                                                    value_194 = value_191 == value_193
                                                    if value_194:
                                                        try:
                                                            local_t2p_l757_7ae637eae5_148 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_184()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_195():
                                                nonlocal local_t2p_l757_7ae637eae5_148, local_t2p_l759_cb36c8a1f3_173
                                                try:
                                                    value_196 = local_t2p_l759_cb36c8a1f3_173
                                                    value_197 = value_196 + 1.0
                                                    local_t2p_l759_cb36c8a1f3_173 = value_197
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_195()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l757_7ae637eae5_148
                                value_199 = not (value_198)
                                if value_199:
                                    _stmt_stack.append([])
                                    try:
                                        value_200 = local_t2p_l750_a99328a5cb_6.get()
                                        _stmt_stack[-1].append(value_200)
                                        if value_200.tag != 32:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.cells[0].get()
                                        value_202 = "t2p: " + value_201
                                        value_203 = value_202 + "."
                                        value_204 = local_t2p_l749_43b5bcfde9_1.get()
                                        _stmt_stack[-1].append(value_204)
                                        if value_204.tag != 4:
                                            raise PortableFault(1, None)
                                        value_205 = value_204._read(0)
                                        value_206 = value_203 + value_205
                                        value_207 = value_206 + " is not translated yet"
                                        value_208 = _Cell(value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_208)
                                        _stmt_stack[-1].append(value_209)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_210 = -(1.0)
                                        return value_210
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
            try:
                value_211 = local_t2p_l748_c69dc87999_0.get()
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211.get()
                value_213 = (value_212._fields[3].get() if value_212._addressed & (1 << 3) else value_212._fields[3])
                local_t2p_l760_affd952862_213 = _roots.bind(_Cell(value_213))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_215 = local_t2p_l760_affd952862_213.get()
                if value_215 is None:
                    raise PortableFault(1, None)
                value_216 = value_215.get()
                value_217 = len(value_216.cells)
                value_218 = int(value_217) & ((1 << 64) - 1)
                value_219 = float(value_218)
                local_t2p_l761_f1fa3d661f_219 = value_219
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _key = local_t2p_l749_43b5bcfde9_1.get()
            if _key.tag == 4 and not _stmt_heap.force_collection:
                _slot = _descriptor_index.string_slot(value_212, value_216, _key._read(0))
                if _slot is not None:
                    _stmt_heap.poll()
                    return float(_slot)
            _stmt_stack.append([])
            try:
                value_221 = local_t2p_l761_f1fa3d661f_219
                value_222 = value_221 >= 12.0
                if value_222:
                    _stmt_stack.append([])
                    try:
                        value_223 = local_t2p_l748_c69dc87999_0.get()
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l749_43b5bcfde9_1.get()
                        _stmt_stack[-1].append(value_225)
                        value_226 = _storage._copy_37f69ecb266d05(value_225, False)
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_indexedOwnKey_21343____a472b91899(state, value_224, value_227)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_229 = local_t2p_l749_43b5bcfde9_1.get()
                _stmt_stack[-1].append(value_229)
                value_230 = _storage._read_tag_37f69ecb266d05(value_229, _roots.operands[-1])
                value_231 = value_230 == 4
                if value_231:
                    try:
                        value_232 = local_t2p_l749_43b5bcfde9_1.get()
                        if value_232.tag != 4:
                            raise PortableFault(1, None)
                        value_233 = value_232._read(0)
                        local_t2p_l762_958dc011ef_233 = value_233
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l763_8a8c0ae1d2_234 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_236 = local_t2p_l763_8a8c0ae1d2_234
                                    value_237 = local_t2p_l761_f1fa3d661f_219
                                    value_238 = value_236 < value_237
                                    value_239 = value_238
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_239:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_240 = local_t2p_l760_affd952862_213.get()
                                            if value_240 is None:
                                                raise PortableFault(1, None)
                                            value_241 = value_240.get()
                                            value_242 = local_t2p_l763_8a8c0ae1d2_234
                                            value_243 = value_242
                                            if math.isnan(value_243):
                                                value_243 = 0
                                            elif math.isinf(value_243):
                                                value_243 = ((1 << 64) - 1) if value_243 > 0 else 0
                                            else:
                                                value_243 = int(value_243)
                                            value_244 = int(value_243) & ((1 << 64) - 1)
                                            if value_244 < 0 or value_244 >= len(value_241.cells):
                                                raise PortableFault(1, None)
                                            value_245 = value_241.cells[value_244].get()
                                            if value_245 is None:
                                                raise PortableFault(1, None)
                                            value_246 = value_245.get()
                                            value_247 = (value_246._fields[0].get() if value_246._addressed & (1 << 0) else value_246._fields[0])
                                            value_248 = _storage._copy_37f69ecb266d05(value_247, False)
                                            local_t2p_l764_cc48d4c60a_248 = value_248
                                            _roots.scopes[-1].append(local_t2p_l764_cc48d4c60a_248)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_250 = local_t2p_l764_cc48d4c60a_248
                                            value_251 = _storage._read_tag_37f69ecb266d05(value_250, _roots.operands[-1])
                                            value_252 = value_251 == 4
                                            value_253 = value_252
                                            if value_252:
                                                value_254 = local_t2p_l764_cc48d4c60a_248
                                                if value_254.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_255 = value_254._read(0)
                                                value_256 = local_t2p_l762_958dc011ef_233
                                                value_257 = value_255 == value_256
                                                value_253 = value_257
                                            if value_253:
                                                def value_258():
                                                    nonlocal local_t2p_l761_f1fa3d661f_219, local_t2p_l762_958dc011ef_233, local_t2p_l763_8a8c0ae1d2_234
                                                    with _roots.heap.statement_context:
                                                        value_259 = local_t2p_l763_8a8c0ae1d2_234
                                                        return (value_259,)
                                                _forwarded = value_258()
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
                                        value_260 = local_t2p_l763_8a8c0ae1d2_234
                                        value_261 = value_260 + 1.0
                                        local_t2p_l763_8a8c0ae1d2_234 = value_261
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
                    with _roots.heap.statement_context:
                        value_262 = local_t2p_l749_43b5bcfde9_1.get()
                        _stmt_stack[-1].append(value_262)
                        value_263 = _storage._read_tag_37f69ecb266d05(value_262, _roots.operands[-1])
                        value_264 = value_263 == 5
                        if value_264:
                            with _roots.heap.scope_context:
                                try:
                                    value_265 = local_t2p_l749_43b5bcfde9_1.get()
                                    if value_265.tag != 5:
                                        raise PortableFault(1, None)
                                    value_266 = value_265._read(0)
                                    local_t2p_l765_375e29e749_266 = _roots.bind(_Cell(value_266))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l766_b9767ceb6a_267 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_269 = local_t2p_l766_b9767ceb6a_267
                                                value_270 = local_t2p_l761_f1fa3d661f_219
                                                value_271 = value_269 < value_270
                                                value_272 = value_271
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_272:
                                                break
                                            try:
                                                def value_273():
                                                    nonlocal local_t2p_l761_f1fa3d661f_219, local_t2p_l766_b9767ceb6a_267
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_274 = local_t2p_l760_affd952862_213.get()
                                                            if value_274 is None:
                                                                raise PortableFault(1, None)
                                                            value_275 = value_274.get()
                                                            value_276 = local_t2p_l766_b9767ceb6a_267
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
                                                            if value_279 is None:
                                                                raise PortableFault(1, None)
                                                            value_280 = value_279.get()
                                                            value_281 = (value_280._fields[0].get() if value_280._addressed & (1 << 0) else value_280._fields[0])
                                                            value_282 = _storage._copy_37f69ecb266d05(value_281, False)
                                                            local_t2p_l767_4e0b331f2b_282 = value_282
                                                            _roots.scopes[-1].append(local_t2p_l767_4e0b331f2b_282)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_284 = local_t2p_l767_4e0b331f2b_282
                                                            value_285 = _storage._read_tag_37f69ecb266d05(value_284, _roots.operands[-1])
                                                            value_286 = value_285 == 5
                                                            value_287 = value_286
                                                            if value_286:
                                                                value_288 = local_t2p_l767_4e0b331f2b_282
                                                                if value_288.tag != 5:
                                                                    raise PortableFault(1, None)
                                                                value_289 = value_288._read(0)
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = local_t2p_l765_375e29e749_266.get()
                                                                _stmt_stack[-1].append(value_290)
                                                                value_291 = _reference_identity(value_289) == _reference_identity(value_290)
                                                                value_287 = value_291
                                                            if value_287:
                                                                with _roots.heap.statement_context:
                                                                    value_292 = local_t2p_l766_b9767ceb6a_267
                                                                    return (value_292,)
                                                            else:
                                                                pass
                                                _forwarded = value_273()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_293():
                                                    nonlocal local_t2p_l761_f1fa3d661f_219, local_t2p_l766_b9767ceb6a_267
                                                    try:
                                                        value_294 = local_t2p_l766_b9767ceb6a_267
                                                        value_295 = value_294 + 1.0
                                                        local_t2p_l766_b9767ceb6a_267 = value_295
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_293()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        else:
                            pass
            try:
                value_296 = -(1.0)
                return value_296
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

_linked_fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058 = False
def fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, local_t2p_l817_3c945fe32a_0, local_t2p_l818_9c61db4393_1, local_t2p_l819_ac1b72ef0e_2, local_t2p_l820_155c17c366_3, local_t2p_l821_1fd1a58e33_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058"
    global _linked_fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058 = True
    with state._heap.frame(state, (local_t2p_l817_3c945fe32a_0, local_t2p_l818_9c61db4393_1, local_t2p_l819_ac1b72ef0e_2, local_t2p_l820_155c17c366_3, local_t2p_l821_1fd1a58e33_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l817_3c945fe32a_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _storage._copy_798546d244897c(value_8, False)
                local_t2p_l822_2e65f76d5d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l822_2e65f76d5d_9
                value_13 = _storage._read_tag_798546d244897c(value_11, _stmt_stack[-1])
                value_14 = value_13 == 34
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l818_9c61db4393_1.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                    value_18 = value_17 == 4
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: Window named-property accessor definition needs its document protocol")
                        _stmt_stack[-1].append(value_19)
                        value_20 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _stmt_stack[-1].append(value_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l822_2e65f76d5d_9
                value_23 = _storage._read_tag_798546d244897c(value_21, _stmt_stack[-1])
                value_24 = value_23 == 16
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l822_2e65f76d5d_9
                        if value_25.tag != 16:
                            raise PortableFault(1, None)
                        value_26 = value_25.cells[4].get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l818_9c61db4393_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_29)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_30 = value_26.invoke(value_28, value_29, False, True)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l822_2e65f76d5d_9
                value_33 = _storage._read_tag_798546d244897c(value_31, _stmt_stack[-1])
                value_34 = value_33 == 30
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l818_9c61db4393_1.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                    value_38 = value_37 == 4
                    value_35 = value_38
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l822_2e65f76d5d_9
                        if value_39.tag != 30:
                            raise PortableFault(1, None)
                        value_40 = value_39.cells[0].get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l818_9c61db4393_1.get()
                        _stmt_stack[-1].append(value_42)
                        if value_42.tag != 4:
                            raise PortableFault(1, None)
                        value_43 = value_42._read(0)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceIndex_16678____db11a43ba0(state, value_41, value_44)
                        local_t2p_l823_f61a35aebc_45 = value_45
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l823_f61a35aebc_45
                        value_48 = value_47 >= 0.0
                        if value_48:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l822_2e65f76d5d_9
                                if value_49.tag != 30:
                                    raise PortableFault(1, None)
                                value_50 = value_49.cells[0].get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l823_f61a35aebc_45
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
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(True)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_namespaceValue_16854____c7179fa7fd(state, value_56, value_57)
                                _stmt_stack[-1].append(value_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l818_9c61db4393_1.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_61)
                        value_63 = "Cannot redefine property: " + value_62
                        value_64 = value_63 + ""
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_65)
                        _stmt_stack[-1].append(value_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l817_3c945fe32a_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l818_9c61db4393_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_68, value_71)
                local_t2p_l824_24222d541b_72 = value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l824_24222d541b_72
                value_75 = value_74 < 0.0
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l817_3c945fe32a_0.get()
                    _stmt_stack[-1].append(value_77)
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = (value_78._fields[8].get() if value_78._addressed & (1 << 8) else value_78._fields[8])
                    value_80 = not (value_79)
                    value_76 = value_80
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l818_9c61db4393_1.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_83)
                        value_85 = "Cannot add property " + value_84
                        value_86 = value_85 + ", object is not extensible"
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_87)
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
                value_89 = local_t2p_l824_24222d541b_72
                value_90 = value_89 >= 0.0
                if value_90:
                    with _roots.heap.scope_context:
                        try:
                            value_91 = local_t2p_l817_3c945fe32a_0.get()
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            value_95 = local_t2p_l824_24222d541b_72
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
                            local_t2p_l825_ee2860b1a6_98 = value_98
                            _roots.scopes[-1].append(local_t2p_l825_ee2860b1a6_98)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_100 = local_t2p_l825_ee2860b1a6_98
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = (value_101._fields[4].get() if value_101._addressed & (1 << 4) else value_101._fields[4])
                            if value_102:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_103 = local_t2p_l819_ac1b72ef0e_2.get()
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _storage._read_tag_37f69ecb266d05(value_103, _roots.operands[-1])
                                        value_105 = value_104 == 0
                                        if value_105:
                                            value_107 = local_t2p_l825_ee2860b1a6_98
                                            if value_107 is None:
                                                raise PortableFault(1, None)
                                            value_108 = value_107.get()
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = (value_108._fields[2].get() if value_108._addressed & (1 << 2) else value_108._fields[2])
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                            _stmt_stack[-1].append(value_110)
                                            value_106 = value_110
                                        else:
                                            value_111 = local_t2p_l819_ac1b72ef0e_2.get()
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                            _stmt_stack[-1].append(value_112)
                                            value_106 = value_112
                                        local_t2p_l826_eb84f48600_112 = _roots.bind(_Cell(value_106))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_114 = local_t2p_l820_155c17c366_3.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _storage._read_tag_37f69ecb266d05(value_114, _roots.operands[-1])
                                        value_116 = value_115 == 0
                                        if value_116:
                                            value_118 = local_t2p_l825_ee2860b1a6_98
                                            if value_118 is None:
                                                raise PortableFault(1, None)
                                            value_119 = value_118.get()
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = (value_119._fields[3].get() if value_119._addressed & (1 << 3) else value_119._fields[3])
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                            _stmt_stack[-1].append(value_121)
                                            value_117 = value_121
                                        else:
                                            value_122 = local_t2p_l820_155c17c366_3.get()
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                            _stmt_stack[-1].append(value_123)
                                            value_117 = value_123
                                        local_t2p_l827_cb9fe9de61_123 = _roots.bind(_Cell(value_117))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_125 = None
                                        try:
                                            value_127 = local_t2p_l817_3c945fe32a_0.get()
                                            _stmt_stack[-1].append(value_127)
                                            if value_127 is None:
                                                raise PortableFault(1, None)
                                            value_128 = value_127.get()
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                                            _stmt_stack[-1].append(value_129)
                                            if value_129 is None:
                                                raise PortableFault(1, None)
                                            value_130 = value_129.get()
                                            _stmt_stack[-1].append(value_130)
                                            value_126 = value_130
                                        except PortableFault as value_131:
                                            value_125 = value_131
                                            value_126 = None
                                        value_132 = local_t2p_l824_24222d541b_72
                                        value_133 = value_132
                                        if math.isnan(value_133):
                                            value_133 = 0
                                        elif math.isinf(value_133):
                                            value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                        else:
                                            value_133 = int(value_133)
                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                        def value_135():
                                            nonlocal local_t2p_l824_24222d541b_72
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_136 = local_t2p_l818_9c61db4393_1.get()
                                                    value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                                                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                    value_139 = local_t2p_l826_eb84f48600_112.get()
                                                    value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                                    value_141 = local_t2p_l827_cb9fe9de61_123.get()
                                                    value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                                    value_143 = local_t2p_l821_1fd1a58e33_4.get()
                                                    value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_137, value_138, value_140, value_142, True, value_143, False, True, "")
                                                    local_t2p_l828_23cbb029ff_144 = _roots.bind(_Cell(value_144))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_146 = _roots.keep(local_t2p_l828_23cbb029ff_144)
                                                value_147 = value_146
                                            return value_147
                                        value_148 = _roots.keep(value_135())
                                        if value_125 is not None:
                                            raise value_125
                                        if value_134 < 0 or value_134 >= len(value_126.cells):
                                            raise PortableFault(1, None)
                                        value_126.cells[value_134].value = value_148
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        _stmt_stack.append([])
                        try:
                            value_149 = None
                            try:
                                value_151 = local_t2p_l817_3c945fe32a_0.get()
                                _stmt_stack[-1].append(value_151)
                                if value_151 is None:
                                    raise PortableFault(1, None)
                                value_152 = value_151.get()
                                _stmt_stack[-1].append(value_152)
                                value_153 = (value_152._fields[3].get() if value_152._addressed & (1 << 3) else value_152._fields[3])
                                _stmt_stack[-1].append(value_153)
                                if value_153 is None:
                                    raise PortableFault(1, None)
                                value_154 = value_153.get()
                                _stmt_stack[-1].append(value_154)
                                value_150 = value_154
                            except PortableFault as value_155:
                                value_149 = value_155
                                value_150 = None
                            value_156 = local_t2p_l824_24222d541b_72
                            value_157 = value_156
                            if math.isnan(value_157):
                                value_157 = 0
                            elif math.isinf(value_157):
                                value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                            else:
                                value_157 = int(value_157)
                            value_158 = int(value_157) & ((1 << 64) - 1)
                            with _roots.heap.scope_context:
                                try:
                                    value_159 = local_t2p_l818_9c61db4393_1.get()
                                    value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    value_162 = local_t2p_l819_ac1b72ef0e_2.get()
                                    value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                                    value_164 = local_t2p_l820_155c17c366_3.get()
                                    value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                                    value_166 = local_t2p_l821_1fd1a58e33_4.get()
                                    value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_160, value_161, value_163, value_165, True, value_166, False, True, "")
                                    local_t2p_l829_99e41982d7_167 = _roots.bind(_Cell(value_167))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_169 = _roots.keep(local_t2p_l829_99e41982d7_167)
                                value_170 = value_169
                            if value_149 is not None:
                                raise value_149
                            if value_158 < 0 or value_158 >= len(value_150.cells):
                                raise PortableFault(1, None)
                            value_150.cells[value_158].value = value_170
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
            _stmt_stack.append([])
            try:
                value_171 = local_t2p_l817_3c945fe32a_0.get()
                _stmt_stack[-1].append(value_171)
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171.get()
                _stmt_stack[-1].append(value_172)
                value_173 = (value_172._fields[3].get() if value_172._addressed & (1 << 3) else value_172._fields[3])
                _stmt_stack[-1].append(value_173)
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173.get()
                _stmt_stack[-1].append(value_174)
                with _roots.heap.scope_context:
                    try:
                        value_175 = local_t2p_l818_9c61db4393_1.get()
                        value_176 = _storage._copy_37f69ecb266d05(value_175, False)
                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_178 = local_t2p_l819_ac1b72ef0e_2.get()
                        value_179 = _storage._copy_37f69ecb266d05(value_178, False)
                        value_180 = local_t2p_l820_155c17c366_3.get()
                        value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                        value_182 = local_t2p_l821_1fd1a58e33_4.get()
                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_176, value_177, value_179, value_181, True, value_182, False, True, "")
                        local_t2p_l830_503ec3ddf1_183 = _roots.bind(_Cell(value_183))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_185 = _roots.keep(local_t2p_l830_503ec3ddf1_183)
                    value_186 = value_185
                value_187 = value_174.capacity
                try:
                    value_174.cells.append(_Cell(value_186))
                    value_188 = len(value_174.cells)
                    value_174.capacity = value_187 if value_188 <= value_187 else max(value_188, max(1, value_187 * 2))
                    if value_174.capacity != value_187:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30 = False
def fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30(state, local_t2p_l866_cb98f1d38d_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30"
    global _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30 = True
    with state._heap.frame(state, (local_t2p_l866_cb98f1d38d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l866_cb98f1d38d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 6
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l866_cb98f1d38d_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_7)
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
            try:
                value_9 = local_t2p_l866_cb98f1d38d_0.get()
                if value_9.tag != 6:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _storage._copy_798546d244897c(value_12, False)
                local_t2p_l867_d5f4830ac0_13 = value_13
                _roots.scopes[-1].append(local_t2p_l867_d5f4830ac0_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l867_d5f4830ac0_13
                value_17 = _storage._read_tag_798546d244897c(value_15, _stmt_stack[-1])
                value_18 = value_17 == 1
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l866_cb98f1d38d_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("diagnostic")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                        _stmt_stack[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = fn_t2p_rt_core_ts_propertyReceiverLabel_355_6c9a1b8d30(state, value_27)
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
                value_29 = local_t2p_l867_d5f4830ac0_13
                value_31 = _storage._read_tag_798546d244897c(value_29, _stmt_stack[-1])
                value_32 = value_31 == 33
                if value_32:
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
                value_33 = local_t2p_l867_d5f4830ac0_13
                value_35 = _storage._read_tag_798546d244897c(value_33, _stmt_stack[-1])
                value_36 = value_35 == 34
                if value_36:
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
                value_37 = local_t2p_l867_d5f4830ac0_13
                value_39 = _storage._read_tag_798546d244897c(value_37, _stmt_stack[-1])
                value_40 = value_39 == 3
                if value_40:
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
                value_41 = local_t2p_l867_d5f4830ac0_13
                value_43 = _storage._read_tag_798546d244897c(value_41, _stmt_stack[-1])
                value_44 = value_43 == 30
                if value_44:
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
                value_45 = local_t2p_l866_cb98f1d38d_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_47)
                if value_48:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l866_cb98f1d38d_0.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            with _roots.heap.scope_context:
                                try:
                                    value_52 = _Vector([], 0)
                                    local_t2p_l868_2819ecb2dc_52 = _roots.bind(_Cell(value_52))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l868_2819ecb2dc_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_functionToString_180174___57abd83d02(state, value_51, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l869_068c6b426f_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l869_068c6b426f_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l869_068c6b426f_57
                            value_60 = _storage._read_tag_37f69ecb266d05(value_59, _roots.operands[-1])
                            value_61 = value_60 == 4
                            value_62 = value_61
                            if value_61:
                                value_63 = local_t2p_l869_068c6b426f_57
                                if value_63.tag != 4:
                                    raise PortableFault(1, None)
                                value_64 = value_63._read(0)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringLength_109855____6f4086ee43(state, value_65)
                                value_67 = value_66 <= 100.0
                                value_62 = value_67
                            if value_62:
                                try:
                                    value_68 = local_t2p_l869_068c6b426f_57
                                    if value_68.tag != 4:
                                        raise PortableFault(1, None)
                                    value_69 = value_68._read(0)
                                    return value_69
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
                            value_70 = _Cell("t2p: callable property diagnostics need the native long-source rendering profile")
                            _stmt_stack[-1].append(value_70)
                            value_71 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_70)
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
                value_72 = local_t2p_l867_d5f4830ac0_13
                value_74 = _storage._read_tag_798546d244897c(value_72, _stmt_stack[-1])
                value_75 = value_74 == 0
                value_76 = value_75
                if not value_75:
                    value_77 = local_t2p_l867_d5f4830ac0_13
                    value_79 = _storage._read_tag_798546d244897c(value_77, _stmt_stack[-1])
                    value_80 = value_79 == 31
                    value_76 = value_80
                value_81 = value_76
                if not value_76:
                    value_82 = local_t2p_l867_d5f4830ac0_13
                    value_84 = _storage._read_tag_798546d244897c(value_82, _stmt_stack[-1])
                    value_85 = value_84 == 14
                    value_81 = value_85
                if value_81:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = local_t2p_l866_cb98f1d38d_0.get()
                            _stmt_stack[-1].append(value_86)
                            if value_86.tag != 6:
                                raise PortableFault(1, None)
                            value_87 = value_86._read(0)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89.tag
                            value_91 = value_90 == 1
                            if value_91:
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
                            value_92 = local_t2p_l866_cb98f1d38d_0.get()
                            if value_92.tag != 6:
                                raise PortableFault(1, None)
                            value_93 = value_92._read(0)
                            local_t2p_l870_1c97df3b8c_93 = _roots.bind(_Cell(value_93))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_95 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_95:
                                        break
                                    try:
                                        def value_96():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_97 = local_t2p_l870_1c97df3b8c_93.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell("toString")
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_98, value_99)
                                                    local_t2p_l871_93477ab4a2_100 = value_100
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_102 = local_t2p_l871_93477ab4a2_100
                                                    value_103 = value_102 >= 0.0
                                                    if value_103:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_104 = local_t2p_l870_1c97df3b8c_93.get()
                                                                if value_104 is None:
                                                                    raise PortableFault(1, None)
                                                                value_105 = value_104.get()
                                                                value_106 = (value_105._fields[3].get() if value_105._addressed & (1 << 3) else value_105._fields[3])
                                                                if value_106 is None:
                                                                    raise PortableFault(1, None)
                                                                value_107 = value_106.get()
                                                                value_108 = local_t2p_l871_93477ab4a2_100
                                                                value_109 = value_108
                                                                if math.isnan(value_109):
                                                                    value_109 = 0
                                                                elif math.isinf(value_109):
                                                                    value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                                else:
                                                                    value_109 = int(value_109)
                                                                value_110 = int(value_109) & ((1 << 64) - 1)
                                                                if value_110 < 0 or value_110 >= len(value_107.cells):
                                                                    raise PortableFault(1, None)
                                                                value_111 = value_107.cells[value_110].get()
                                                                local_t2p_l872_b37558516d_111 = value_111
                                                                _roots.scopes[-1].append(local_t2p_l872_b37558516d_111)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_113 = local_t2p_l872_b37558516d_111
                                                                if value_113 is None:
                                                                    raise PortableFault(1, None)
                                                                value_114 = value_113.get()
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = (value_114._fields[4].get() if value_114._addressed & (1 << 4) else value_114._fields[4])
                                                                value_116 = value_115
                                                                if not value_115:
                                                                    value_117 = local_t2p_l872_b37558516d_111
                                                                    if value_117 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_118 = value_117.get()
                                                                    _stmt_stack[-1].append(value_118)
                                                                    value_119 = (value_118._fields[8].get() if value_118._addressed & (1 << 8) else value_118._fields[8])
                                                                    value_120 = value_119 != ""
                                                                    value_116 = value_120
                                                                value_121 = value_116
                                                                if not value_116:
                                                                    value_122 = local_t2p_l872_b37558516d_111
                                                                    if value_122 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_123 = value_122.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = _Cell(value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    value_127 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_18_b32e623677.get()
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = _Cell(value_128)
                                                                    _stmt_stack[-1].append(value_129)
                                                                    value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_126, value_129)
                                                                    value_131 = not (value_130)
                                                                    value_121 = value_131
                                                                if value_121:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("[object Object]")
                                                                else:
                                                                    pass
                                                            try:
                                                                value_132 = local_t2p_l866_cb98f1d38d_0.get()
                                                                if value_132.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_133 = value_132._read(0)
                                                                local_t2p_l873_0f0d041dcc_133 = _roots.bind(_Cell(value_133))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_135 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_135:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_136 = local_t2p_l873_0f0d041dcc_133.get()
                                                                                    _stmt_stack[-1].append(value_136)
                                                                                    value_137 = _Cell(value_136)
                                                                                    _stmt_stack[-1].append(value_137)
                                                                                    value_138 = _Cell("constructor")
                                                                                    _stmt_stack[-1].append(value_138)
                                                                                    value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_137, value_138)
                                                                                    local_t2p_l874_6b05b47c9c_139 = value_139
                                                                                with _roots.heap.statement_context:
                                                                                    value_141 = local_t2p_l874_6b05b47c9c_139
                                                                                    value_142 = value_141 >= 0.0
                                                                                    if value_142:
                                                                                        def value_143():
                                                                                            nonlocal local_t2p_l871_93477ab4a2_100, local_t2p_l874_6b05b47c9c_139
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_144 = local_t2p_l873_0f0d041dcc_133.get()
                                                                                                    if value_144 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_145 = value_144.get()
                                                                                                    value_146 = (value_145._fields[3].get() if value_145._addressed & (1 << 3) else value_145._fields[3])
                                                                                                    if value_146 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_147 = value_146.get()
                                                                                                    value_148 = local_t2p_l874_6b05b47c9c_139
                                                                                                    value_149 = value_148
                                                                                                    if math.isnan(value_149):
                                                                                                        value_149 = 0
                                                                                                    elif math.isinf(value_149):
                                                                                                        value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                                                                                    else:
                                                                                                        value_149 = int(value_149)
                                                                                                    value_150 = int(value_149) & ((1 << 64) - 1)
                                                                                                    if value_150 < 0 or value_150 >= len(value_147.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_151 = value_147.cells[value_150].get()
                                                                                                    local_t2p_l875_a1e9e482e6_151 = value_151
                                                                                                    _roots.scopes[-1].append(local_t2p_l875_a1e9e482e6_151)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_153 = local_t2p_l875_a1e9e482e6_151
                                                                                                    if value_153 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_154 = value_153.get()
                                                                                                    _stmt_stack[-1].append(value_154)
                                                                                                    value_155 = (value_154._fields[4].get() if value_154._addressed & (1 << 4) else value_154._fields[4])
                                                                                                    value_156 = value_155
                                                                                                    if not value_155:
                                                                                                        value_157 = local_t2p_l875_a1e9e482e6_151
                                                                                                        if value_157 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_158 = value_157.get()
                                                                                                        _stmt_stack[-1].append(value_158)
                                                                                                        value_159 = (value_158._fields[8].get() if value_158._addressed & (1 << 8) else value_158._fields[8])
                                                                                                        value_160 = value_159 != ""
                                                                                                        value_156 = value_160
                                                                                                    value_161 = value_156
                                                                                                    if not value_156:
                                                                                                        value_162 = local_t2p_l875_a1e9e482e6_151
                                                                                                        if value_162 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_163 = value_162.get()
                                                                                                        _stmt_stack[-1].append(value_163)
                                                                                                        value_164 = (value_163._fields[1].get() if value_163._addressed & (1 << 1) else value_163._fields[1])
                                                                                                        _stmt_stack[-1].append(value_164)
                                                                                                        value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                                                                                                        _stmt_stack[-1].append(value_165)
                                                                                                        value_166 = _Cell(value_165)
                                                                                                        _stmt_stack[-1].append(value_166)
                                                                                                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_166)
                                                                                                        value_168 = not (value_167)
                                                                                                        value_161 = value_168
                                                                                                    value_169 = value_161
                                                                                                    if not value_161:
                                                                                                        value_170 = local_t2p_l875_a1e9e482e6_151
                                                                                                        if value_170 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_171 = value_170.get()
                                                                                                        _stmt_stack[-1].append(value_171)
                                                                                                        value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                                                                                                        _stmt_stack[-1].append(value_172)
                                                                                                        value_173 = _storage._read_tag_37f69ecb266d05(value_172, _roots.operands[-1])
                                                                                                        value_174 = value_173 != 6
                                                                                                        value_169 = value_174
                                                                                                    if value_169:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            raise _Return("[object Object]")
                                                                                                    else:
                                                                                                        pass
                                                                                                try:
                                                                                                    value_175 = local_t2p_l875_a1e9e482e6_151
                                                                                                    if value_175 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_176 = value_175.get()
                                                                                                    value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                                                                                                    if value_177.tag != 6:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_178 = value_177._read(0)
                                                                                                    if value_178 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_179 = value_178.get()
                                                                                                    value_180 = (value_179._fields[5].get() if value_179._addressed & (1 << 5) else value_179._fields[5])
                                                                                                    value_181 = _storage._copy_798546d244897c(value_180, False)
                                                                                                    local_t2p_l876_47a0f54ff9_181 = value_181
                                                                                                    _roots.scopes[-1].append(local_t2p_l876_47a0f54ff9_181)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_183 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_185 = _storage._read_tag_798546d244897c(value_183, _stmt_stack[-1])
                                                                                                    value_186 = value_185 == 5
                                                                                                    if value_186:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_187 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_187.tag != 5:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_188 = value_187.cells[0].get()
                                                                                                            value_189 = value_188 == ""
                                                                                                            if value_189:
                                                                                                                value_190 = "[object Object]"
                                                                                                            else:
                                                                                                                value_191 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_191.tag != 5:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_192 = value_191.cells[0].get()
                                                                                                                value_193 = "#<" + value_192
                                                                                                                value_194 = value_193 + ">"
                                                                                                                value_190 = value_194
                                                                                                            raise _Return(value_190)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_195 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_197 = _storage._read_tag_798546d244897c(value_195, _stmt_stack[-1])
                                                                                                    value_198 = value_197 == 4
                                                                                                    if value_198:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_199 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_199.tag != 4:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_200 = value_199.cells[0].get()
                                                                                                            value_201 = value_200 == ""
                                                                                                            if value_201:
                                                                                                                value_202 = "[object Object]"
                                                                                                            else:
                                                                                                                value_203 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_203.tag != 4:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_204 = value_203.cells[0].get()
                                                                                                                value_205 = "#<" + value_204
                                                                                                                value_206 = value_205 + ">"
                                                                                                                value_202 = value_206
                                                                                                            raise _Return(value_202)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_207 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_209 = _storage._read_tag_798546d244897c(value_207, _stmt_stack[-1])
                                                                                                    value_210 = value_209 == 7
                                                                                                    if value_210:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_211 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_211.tag != 7:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_212 = value_211.cells[0].get()
                                                                                                            value_213 = value_212 == ""
                                                                                                            if value_213:
                                                                                                                value_214 = "[object Object]"
                                                                                                            else:
                                                                                                                value_215 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_215.tag != 7:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_216 = value_215.cells[0].get()
                                                                                                                value_217 = "#<" + value_216
                                                                                                                value_218 = value_217 + ">"
                                                                                                                value_214 = value_218
                                                                                                            raise _Return(value_214)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_219 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_221 = _storage._read_tag_798546d244897c(value_219, _stmt_stack[-1])
                                                                                                    value_222 = value_221 == 9
                                                                                                    if value_222:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_223 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_223.tag != 9:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_224 = value_223.cells[0].get()
                                                                                                            value_225 = value_224 == ""
                                                                                                            if value_225:
                                                                                                                value_226 = "[object Object]"
                                                                                                            else:
                                                                                                                value_227 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_227.tag != 9:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_228 = value_227.cells[0].get()
                                                                                                                value_229 = "#<" + value_228
                                                                                                                value_230 = value_229 + ">"
                                                                                                                value_226 = value_230
                                                                                                            raise _Return(value_226)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_231 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_233 = _storage._read_tag_798546d244897c(value_231, _stmt_stack[-1])
                                                                                                    value_234 = value_233 == 10
                                                                                                    if value_234:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_235 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_235.tag != 10:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_236 = value_235.cells[0].get()
                                                                                                            value_237 = value_236 == ""
                                                                                                            if value_237:
                                                                                                                value_238 = "[object Object]"
                                                                                                            else:
                                                                                                                value_239 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_239.tag != 10:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_240 = value_239.cells[0].get()
                                                                                                                value_241 = "#<" + value_240
                                                                                                                value_242 = value_241 + ">"
                                                                                                                value_238 = value_242
                                                                                                            raise _Return(value_238)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_243 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_245 = _storage._read_tag_798546d244897c(value_243, _stmt_stack[-1])
                                                                                                    value_246 = value_245 == 11
                                                                                                    if value_246:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_247 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_247.tag != 11:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_248 = value_247.cells[0].get()
                                                                                                            value_249 = value_248 == ""
                                                                                                            if value_249:
                                                                                                                value_250 = "[object Object]"
                                                                                                            else:
                                                                                                                value_251 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_251.tag != 11:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_252 = value_251.cells[0].get()
                                                                                                                value_253 = "#<" + value_252
                                                                                                                value_254 = value_253 + ">"
                                                                                                                value_250 = value_254
                                                                                                            raise _Return(value_250)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_255 = local_t2p_l876_47a0f54ff9_181
                                                                                                    value_257 = _storage._read_tag_798546d244897c(value_255, _stmt_stack[-1])
                                                                                                    value_258 = value_257 == 8
                                                                                                    if value_258:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_259 = local_t2p_l876_47a0f54ff9_181
                                                                                                            if value_259.tag != 8:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_260 = value_259.cells[0].get()
                                                                                                            value_261 = value_260 == ""
                                                                                                            if value_261:
                                                                                                                value_262 = "[object Object]"
                                                                                                            else:
                                                                                                                value_263 = local_t2p_l876_47a0f54ff9_181
                                                                                                                if value_263.tag != 8:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_264 = value_263.cells[0].get()
                                                                                                                value_265 = "#<" + value_264
                                                                                                                value_266 = value_265 + ">"
                                                                                                                value_262 = value_266
                                                                                                            raise _Return(value_262)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return("[object Object]")
                                                                                        value_143()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    value_267 = local_t2p_l873_0f0d041dcc_133.get()
                                                                                    _stmt_stack[-1].append(value_267)
                                                                                    value_268 = _Cell(value_267)
                                                                                    _stmt_stack[-1].append(value_268)
                                                                                    value_269 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_268)
                                                                                    _stmt_stack[-1].append(value_269)
                                                                                    local_t2p_l877_419d30831f_269 = value_269
                                                                                    _roots.scopes[-1].append(local_t2p_l877_419d30831f_269)
                                                                                with _roots.heap.statement_context:
                                                                                    value_271 = local_t2p_l877_419d30831f_269
                                                                                    value_272 = _storage._read_tag_37f69ecb266d05(value_271, _roots.operands[-1])
                                                                                    value_273 = value_272 != 6
                                                                                    if value_273:
                                                                                        def value_274():
                                                                                            nonlocal local_t2p_l871_93477ab4a2_100, local_t2p_l874_6b05b47c9c_139
                                                                                            with _roots.heap.statement_context:
                                                                                                raise _Return("[object Object]")
                                                                                        value_274()
                                                                                    else:
                                                                                        pass
                                                                                try:
                                                                                    value_275 = local_t2p_l877_419d30831f_269
                                                                                    if value_275.tag != 6:
                                                                                        raise PortableFault(1, None)
                                                                                    value_276 = value_275._read(0)
                                                                                    local_t2p_l873_0f0d041dcc_133.value = value_276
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
                                                    value_277 = local_t2p_l870_1c97df3b8c_93.get()
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = _Cell(value_277)
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    local_t2p_l878_8a378dbd45_279 = value_279
                                                    _roots.scopes[-1].append(local_t2p_l878_8a378dbd45_279)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_281 = local_t2p_l878_8a378dbd45_279
                                                    value_282 = _storage._read_tag_37f69ecb266d05(value_281, _roots.operands[-1])
                                                    value_283 = value_282 != 6
                                                    if value_283:
                                                        with _roots.heap.statement_context:
                                                            raise _Return("[object Object]")
                                                    else:
                                                        pass
                                                try:
                                                    value_284 = local_t2p_l878_8a378dbd45_279
                                                    if value_284.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_285 = value_284._read(0)
                                                    local_t2p_l870_1c97df3b8c_93.value = value_285
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_96()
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
                value_286 = local_t2p_l866_cb98f1d38d_0.get()
                _stmt_stack[-1].append(value_286)
                if value_286.tag != 6:
                    raise PortableFault(1, None)
                value_287 = value_286._read(0)
                _stmt_stack[-1].append(value_287)
                if value_287 is None:
                    raise PortableFault(1, None)
                value_288 = value_287.get()
                _stmt_stack[-1].append(value_288)
                value_289 = (value_288._fields[7].get() if value_288._addressed & (1 << 7) else value_288._fields[7])
                value_290 = value_289 == "process"
                if value_290:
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
                value_291 = _Cell("t2p: property diagnostics need the original native receiver profile")
                _stmt_stack[-1].append(value_291)
                value_292 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_291)
                _stmt_stack[-1].append(value_292)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981 = False
def fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981(state, local_t2p_l1157_6c11c070c5_0, local_t2p_l1158_8d21511e14_1, local_t2p_l1159_12f04476ea_2):
    "Generated function: fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981"
    global _linked_fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981 = True
    with state._heap.frame(state, (local_t2p_l1157_6c11c070c5_0, local_t2p_l1158_8d21511e14_1, local_t2p_l1159_12f04476ea_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1157_6c11c070c5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_requireConstructBody_7464_771427c002(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1157_6c11c070c5_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1157_6c11c070c5_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_15)
                        value_17 = "" + value_16
                        value_18 = value_17 + " is not a constructor"
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_19)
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
                value_21 = local_t2p_l1159_12f04476ea_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1159_12f04476ea_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_28)
                        value_30 = "" + value_29
                        value_31 = value_30 + " is not a constructor"
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_32)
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
                value_34 = local_t2p_l1157_6c11c070c5_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                value_36 = value_35 == 6
                if value_36:
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l1157_6c11c070c5_0.get()
                            if value_37.tag != 6:
                                raise PortableFault(1, None)
                            value_38 = value_37._read(0)
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                            value_41 = _storage._copy_798546d244897c(value_40, False)
                            local_t2p_l1160_6c8c034605_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l1160_6c8c034605_41)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l1160_6c8c034605_41
                            value_45 = _storage._read_tag_798546d244897c(value_43, _stmt_stack[-1])
                            value_46 = value_45 == 1
                            if value_46:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l1157_6c11c070c5_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l1158_8d21511e14_1.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l1159_12f04476ea_2.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyConstruct_174550____333dbf4071(state, value_49, value_51, value_54)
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
                            value_56 = local_t2p_l1160_6c8c034605_41
                            value_58 = _storage._read_tag_798546d244897c(value_56, _stmt_stack[-1])
                            value_59 = value_58 == 6
                            if value_59:
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l1160_6c8c034605_41
                                    if value_60.tag != 6:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.cells[0].get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l1160_6c8c034605_41
                                    if value_64.tag != 6:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.cells[2].get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l1158_8d21511e14_1.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_boundArguments_156059____fc434b73dd(state, value_66, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l1157_6c11c070c5_0.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l1159_12f04476ea_2.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_73, value_76)
                                    if value_77:
                                        value_79 = local_t2p_l1160_6c8c034605_41
                                        if value_79.tag != 6:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.cells[0].get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                                        _stmt_stack[-1].append(value_81)
                                        value_78 = value_81
                                    else:
                                        value_82 = local_t2p_l1159_12f04476ea_2.get()
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                        _stmt_stack[-1].append(value_83)
                                        value_78 = value_83
                                    value_84 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981(state, value_63, value_70, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    _roots.operands[0].append(value_85)
                                    return value_85
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_86 = local_t2p_l1160_6c8c034605_41
                            value_88 = _storage._read_tag_798546d244897c(value_86, _stmt_stack[-1])
                            value_89 = value_88 == 8
                            if value_89:
                                _stmt_stack.append([])
                                try:
                                    value_90 = _Cell("t2p: dynamic function construction needs runtime source compilation")
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    _roots.operands[0].append(value_91)
                                    return value_91
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l1160_6c8c034605_41
                            value_94 = _storage._read_tag_798546d244897c(value_92, _stmt_stack[-1])
                            value_95 = value_94 == 5
                            if value_95:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l1159_12f04476ea_2.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = value_99
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_100,))
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_constructReceiver_77850___73ee189b36(state, value_98, value_102)
                                        _stmt_stack[-1].append(value_103)
                                        local_t2p_l1161_eed74e8b28_103 = value_103
                                        _roots.scopes[-1].append(local_t2p_l1161_eed74e8b28_103)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_105 = local_t2p_l1160_6c8c034605_41
                                        if value_105.tag != 5:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.cells[1].get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l1157_6c11c070c5_0.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l1159_12f04476ea_2.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l1161_eed74e8b28_103
                                        value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = local_t2p_l1158_8d21511e14_1.get()
                                        _stmt_stack[-1].append(value_113)
                                        if value_106 is None:
                                            raise PortableFault(1, None)
                                        value_114 = value_106.invoke(value_108, value_110, value_112, value_113)
                                        _stmt_stack[-1].append(value_114)
                                        local_t2p_l1162_e6a8369cc0_114 = value_114
                                        _roots.scopes[-1].append(local_t2p_l1162_e6a8369cc0_114)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_116 = local_t2p_l1162_e6a8369cc0_114
                                        value_117 = _storage._read_tag_37f69ecb266d05(value_116, _roots.operands[-1])
                                        value_118 = value_117 == 6
                                        if value_118:
                                            value_120 = local_t2p_l1162_e6a8369cc0_114
                                            value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                                            _stmt_stack[-1].append(value_121)
                                            value_119 = value_121
                                        else:
                                            value_122 = local_t2p_l1161_eed74e8b28_103
                                            value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                            _stmt_stack[-1].append(value_123)
                                            value_119 = value_123
                                        _roots.operands[0].append(value_119)
                                        return value_119
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_124 = local_t2p_l1160_6c8c034605_41
                            value_126 = _storage._read_tag_798546d244897c(value_124, _stmt_stack[-1])
                            value_127 = value_126 == 10
                            if value_127:
                                with _roots.heap.statement_context:
                                    value_128 = state.global_t2p_rt_core_ts_nativeAllocators_66913____7e6c855bcd.get()
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = local_t2p_l1157_6c11c070c5_0.get()
                                    _stmt_stack[-1].append(value_129)
                                    if value_129.tag != 6:
                                        raise PortableFault(1, None)
                                    value_130 = value_129._read(0)
                                    _stmt_stack[-1].append(value_130)
                                    if not isinstance(value_128, _WeakMap):
                                        raise PortableFault(1, "t2p: invalid weak-table handle")
                                    value_128.check(state._heap, value_130, 1, "t2p: invalid weak-table handle")
                                    value_131 = id(value_130) in value_128.entries
                                    if value_131:
                                        def value_132():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_133 = state.global_t2p_rt_core_ts_nativeAllocators_66913____7e6c855bcd.get()
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = local_t2p_l1157_6c11c070c5_0.get()
                                                    _stmt_stack[-1].append(value_134)
                                                    if value_134.tag != 6:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134._read(0)
                                                    _stmt_stack[-1].append(value_135)
                                                    def value_136():
                                                        def invoke(argument0, argument1):
                                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21(state, _Cell(argument0), _Cell(argument1))
                                                        def clone():
                                                            return value_136()
                                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21), (state, ))
                                                    value_137 = _roots.keep(value_136())
                                                    if not isinstance(value_133, _WeakMap):
                                                        raise PortableFault(1, "t2p: invalid weak-table handle")
                                                    value_133.check(state._heap, value_135, 1, "t2p: invalid weak-table handle")
                                                    value_138 = _roots.keep(value_133.entries.get(id(value_135)))
                                                    if value_138 is None:
                                                        value_139 = value_137
                                                    else:
                                                        value_139 = value_138[1]
                                                    value_140 = _roots.keep(value_139)
                                                    local_t2p_l1163_0385e4fdb4_140 = value_140
                                                    _roots.scopes[-1].append(local_t2p_l1163_0385e4fdb4_140)
                                                with _roots.heap.statement_context:
                                                    value_142 = local_t2p_l1163_0385e4fdb4_140
                                                    value_143 = local_t2p_l1159_12f04476ea_2.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = local_t2p_l1158_8d21511e14_1.get()
                                                    _stmt_stack[-1].append(value_145)
                                                    if value_142 is None:
                                                        raise PortableFault(1, None)
                                                    value_146 = value_142.invoke(value_144, value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    raise _Return(value_146)
                                        value_132()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l1157_6c11c070c5_0.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = state.global_t2p_rt_core_ts_objectGlobalCache_12280___8c30799677.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_149, value_152)
                                    value_154 = value_153
                                    if value_153:
                                        value_155 = local_t2p_l1159_12f04476ea_2.get()
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = local_t2p_l1157_6c11c070c5_0.get()
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_157, value_160)
                                        value_154 = value_161
                                    if value_154:
                                        def value_162():
                                            _stmt_stack.append([])
                                            try:
                                                value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = _Cell(value_163)
                                                _stmt_stack[-1].append(value_164)
                                                value_165 = local_t2p_l1158_8d21511e14_1.get()
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = _Cell(value_165)
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_164, value_166)
                                                _stmt_stack[-1].append(value_167)
                                                _roots.operands[0].append(value_167)
                                                return (value_167,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_162()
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
                                    value_168 = local_t2p_l1159_12f04476ea_2.get()
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _storage._copy_37f69ecb266d05(value_168, False)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = local_t2p_l1158_8d21511e14_1.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l1160_6c8c034605_41
                                    if value_173.tag != 10:
                                        raise PortableFault(1, None)
                                    value_174 = value_173.cells[2].get()
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = local_t2p_l1157_6c11c070c5_0.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_nativeConstructPrototype__7687cef232(state, value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_constructWith_78088____c8d487949e(state, value_170, value_172, value_175, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    _roots.operands[0].append(value_181)
                                    return value_181
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                            value_182 = local_t2p_l1160_6c8c034605_41
                            value_184 = _storage._read_tag_798546d244897c(value_182, _stmt_stack[-1])
                            value_185 = value_184 == 11
                            if value_185:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_186 = local_t2p_l1157_6c11c070c5_0.get()
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _storage._copy_37f69ecb266d05(value_186, False)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_requireDerivedParent_7006_0200396c24(state, value_188)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_190 = state.global_t2p_rt_core_ts_sourceDerivedClasses_6928_81cdbe8857.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = local_t2p_l1157_6c11c070c5_0.get()
                                        _stmt_stack[-1].append(value_191)
                                        if value_191.tag != 6:
                                            raise PortableFault(1, None)
                                        value_192 = value_191._read(0)
                                        _stmt_stack[-1].append(value_192)
                                        if not isinstance(value_190, _WeakMap):
                                            raise PortableFault(1, "t2p: invalid weak-table handle")
                                        value_190.check(state._heap, value_192, 1, "t2p: invalid weak-table handle")
                                        value_193 = id(value_192) in value_190.entries
                                        if value_193:
                                            def value_194():
                                                _stmt_stack.append([])
                                                try:
                                                    value_195 = local_t2p_l1159_12f04476ea_2.get()
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_requireDerivedPrototype_7_c2992cb6ab(state, value_197)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_194()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_199 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                                        value_200 = value_199
                                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_200,))
                                        local_t2p_l1164_4b9bf41520_201 = _roots.bind(_Cell(value_201))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_203 = local_t2p_l1157_6c11c070c5_0.get()
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = state.global_t2p_rt_core_ts_errorClassCache_11889____36454ac8a8.get()
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = _storage._copy_37f69ecb266d05(value_205, False)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _storage._equal_37f69ecb266d05(value_204, value_206)
                                        value_208 = value_207
                                        if not value_207:
                                            value_209 = local_t2p_l1157_6c11c070c5_0.get()
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = state.global_t2p_rt_core_ts_typeErrorClassCache_11942_c03ecd0629.get()
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = _storage._copy_37f69ecb266d05(value_211, False)
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _storage._equal_37f69ecb266d05(value_210, value_212)
                                            value_208 = value_213
                                        value_214 = value_208
                                        if not value_208:
                                            value_215 = local_t2p_l1157_6c11c070c5_0.get()
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1199_584c750ded.get()
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = _storage._copy_37f69ecb266d05(value_217, False)
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _storage._equal_37f69ecb266d05(value_216, value_218)
                                            value_214 = value_219
                                        value_220 = value_214
                                        if not value_214:
                                            value_221 = local_t2p_l1157_6c11c070c5_0.get()
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = _storage._copy_37f69ecb266d05(value_221, False)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_120_a0a4bde6be.get()
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _storage._equal_37f69ecb266d05(value_222, value_224)
                                            value_220 = value_225
                                        value_226 = value_220
                                        if not value_220:
                                            value_227 = local_t2p_l1157_6c11c070c5_0.get()
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = _storage._copy_37f69ecb266d05(value_227, False)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = state.global_t2p_rt_core_ts_referenceErrorClassCache__7376fc40c5.get()
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = _storage._copy_37f69ecb266d05(value_229, False)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _storage._equal_37f69ecb266d05(value_228, value_230)
                                            value_226 = value_231
                                        value_232 = value_226
                                        if not value_226:
                                            value_233 = local_t2p_l1157_6c11c070c5_0.get()
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _storage._copy_37f69ecb266d05(value_233, False)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = state.global_t2p_rt_core_ts_mapClassCache_12178____ae7e94ba4d.get()
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _storage._equal_37f69ecb266d05(value_234, value_236)
                                            value_232 = value_237
                                        value_238 = value_232
                                        if not value_232:
                                            value_239 = local_t2p_l1157_6c11c070c5_0.get()
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _storage._copy_37f69ecb266d05(value_239, False)
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = state.global_t2p_rt_core_ts_setClassCache_12229____d3bd02ba14.get()
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _storage._copy_37f69ecb266d05(value_241, False)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _storage._equal_37f69ecb266d05(value_240, value_242)
                                            value_238 = value_243
                                        if value_238:
                                            def value_244():
                                                _stmt_stack.append([])
                                                try:
                                                    value_245 = local_t2p_l1157_6c11c070c5_0.get()
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = _storage._copy_37f69ecb266d05(value_245, False)
                                                    _stmt_stack[-1].append(value_246)
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = _Cell("prototype")
                                                    _stmt_stack[-1].append(value_248)
                                                    value_249 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_247, value_248)
                                                    _stmt_stack[-1].append(value_249)
                                                    local_t2p_l1164_4b9bf41520_201.value = _storage._store_37f69ecb266d05(local_t2p_l1164_4b9bf41520_201.value, value_249)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_244()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_250 = local_t2p_l1159_12f04476ea_2.get()
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = _storage._copy_37f69ecb266d05(value_250, False)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = local_t2p_l1158_8d21511e14_1.get()
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = _Cell(value_253)
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = local_t2p_l1160_6c8c034605_41
                                        if value_255.tag != 11:
                                            raise PortableFault(1, None)
                                        value_256 = value_255.cells[1].get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = local_t2p_l1164_4b9bf41520_201.get()
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _storage._copy_37f69ecb266d05(value_258, False)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_constructWith_78088____c8d487949e(state, value_252, value_254, value_257, value_260)
                                        _stmt_stack[-1].append(value_261)
                                        _roots.operands[0].append(value_261)
                                        return value_261
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                value_262 = _Cell("t2p: missing constructor implementation")
                _stmt_stack[-1].append(value_262)
                value_263 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_262)
                _stmt_stack[-1].append(value_263)
                _roots.operands[0].append(value_263)
                return value_263
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1 = False
def fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1(state, local_t2p_l1220_2a7be5cfb2_0, local_t2p_l1221_e72ebc42ad_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1"
    global _linked_fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsErrorToString_86876____f4e96b53d1 = True
    with state._heap.frame(state, (local_t2p_l1220_2a7be5cfb2_0, local_t2p_l1221_e72ebc42ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1220_2a7be5cfb2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1221_e72ebc42ad_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e(state, value_5, value_7)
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

def fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, local_t2p_l1234_31d2410eb2_0):
    "Generated function: fn_t2p_rt_core_ts_jsFault_88071____d388254f5f"
    with state._heap.frame(state, (local_t2p_l1234_31d2410eb2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1234_31d2410eb2_0.get()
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

def fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257(state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsKeyIs_88715____70b4387257"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l1237_51684aa8a9_0.get()
            value_4 = _storage._read_tag_37f69ecb266d05(value_3, None)
            value_5 = value_4 == 4
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l1237_51684aa8a9_0.get()
                if value_7.tag != 4:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                value_9 = local_t2p_l1238_cfe46f1cdd_1.get()
                value_10 = value_8 == value_9
                value_6 = value_10
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1237_51684aa8a9_0, local_t2p_l1238_cfe46f1cdd_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61 = False
def fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61(state, local_t2p_l1247_0bd84eebd7_0, local_t2p_l1248_b638bb0326_1, local_t2p_l1249_20ebb28f4c_2):
    "Generated function: fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61"
    global _linked_fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61 = True
    with state._heap.frame(state, (local_t2p_l1247_0bd84eebd7_0, local_t2p_l1248_b638bb0326_1, local_t2p_l1249_20ebb28f4c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = state.global_t2p_rt_core_ts_nextSymbolHash_13654____c0769c0b88.get()
                value_5 = value_4 + 1.0
                if 4294967296.0 == 0.0:
                    value_6 = float('nan')
                else:
                    try:
                        value_6 = math.fmod(value_5, 4294967296.0)
                    except ValueError:
                        value_6 = float('nan')
                state.global_t2p_rt_core_ts_nextSymbolHash_13654____c0769c0b88.value = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1247_0bd84eebd7_0.get()
                        value_8 = local_t2p_l1248_b638bb0326_1.get()
                        value_9 = local_t2p_l1249_20ebb28f4c_2.get()
                        value_10 = state.global_t2p_rt_core_ts_nextSymbolHash_13654____c0769c0b88.get()
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1059____30c445fb40(value_7, value_8, value_10, value_9)
                        local_t2p_l1250_b33f2a40c3_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1250_b33f2a40c3_11)
                    value_14 = value_13
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(5, (value_15,))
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

_linked_fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56 = False
def fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, local_t2p_l1293_d1227a5353_0, local_t2p_l1294_54ab7f0ac5_1):
    "Generated function: fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56"
    global _linked_fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56 = True
    with state._heap.frame(state, (local_t2p_l1293_d1227a5353_0, local_t2p_l1294_54ab7f0ac5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1293_d1227a5353_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1294_54ab7f0ac5_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToPrimitiveContext_9722_2113aa1ef3(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde = False
def fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, local_t2p_l1335_3202cb875a_0):
    "Generated function: fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde"
    global _linked_fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde = True
    with state._heap.frame(state, (local_t2p_l1335_3202cb875a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1335_3202cb875a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1335_3202cb875a_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_11 = _storage._read_tag_798546d244897c(value_9, _stmt_stack[-1])
                    value_12 = value_11 == 1
                    value_5 = value_12
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1335_3202cb875a_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_proxyKeys_175433____a6e032ecf9(state, value_15)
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
                value_17 = local_t2p_l1335_3202cb875a_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l1336_2c2947d66e_21 = value_21
                _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = _Vector([], 0)
                        local_t2p_l1337_2c99b6794c_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1337_2c99b6794c_23)
                    value_26 = value_25
                local_t2p_l1338_7ba322e636_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1339_d829d05837_27 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l1339_d829d05837_27
                            value_30 = local_t2p_l1336_2c2947d66e_21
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
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l1338_7ba322e636_26.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l1336_2c2947d66e_21
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l1339_d829d05837_27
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
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = value_38.capacity
                                try:
                                    value_38.cells.append(_Cell(value_46))
                                    value_48 = len(value_38.cells)
                                    value_38.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                                    if value_38.capacity != value_47:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_49 = local_t2p_l1339_d829d05837_27
                                value_50 = value_49 + 1.0
                                local_t2p_l1339_d829d05837_27 = value_50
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
                value_51 = local_t2p_l1335_3202cb875a_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                value_53 = value_52 == 6
                if value_53:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l1340_856eb1152f_53 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_55 = local_t2p_l1340_856eb1152f_53
                                    value_56 = local_t2p_l1335_3202cb875a_0.get()
                                    if value_56.tag != 6:
                                        raise PortableFault(1, None)
                                    value_57 = value_56._read(0)
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    value_61 = len(value_60.cells)
                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                    value_63 = float(value_62)
                                    value_64 = value_55 < value_63
                                    value_65 = value_64
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_65:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_66 = local_t2p_l1335_3202cb875a_0.get()
                                            if value_66.tag != 6:
                                                raise PortableFault(1, None)
                                            value_67 = value_66._read(0)
                                            if value_67 is None:
                                                raise PortableFault(1, None)
                                            value_68 = value_67.get()
                                            value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                                            if value_69 is None:
                                                raise PortableFault(1, None)
                                            value_70 = value_69.get()
                                            value_71 = local_t2p_l1340_856eb1152f_53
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
                                            if value_74 is None:
                                                raise PortableFault(1, None)
                                            value_75 = value_74.get()
                                            value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                            value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                            local_t2p_l1341_bd7abc058d_77 = _roots.bind(_Cell(value_77))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_79 = local_t2p_l1341_bd7abc058d_77.get()
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _storage._read_tag_37f69ecb266d05(value_79, _roots.operands[-1])
                                            value_81 = value_80 == 5
                                            if value_81:
                                                def value_82():
                                                    nonlocal local_t2p_l1340_856eb1152f_53
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l1338_7ba322e636_26.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = local_t2p_l1341_bd7abc058d_77.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = value_84.capacity
                                                        try:
                                                            value_84.cells.append(_Cell(value_86))
                                                            value_88 = len(value_84.cells)
                                                            value_84.capacity = value_87 if value_88 <= value_87 else max(value_88, max(1, value_87 * 2))
                                                            if value_84.capacity != value_87:
                                                                value_84.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_82()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_89 = local_t2p_l1340_856eb1152f_53
                                        value_90 = value_89 + 1.0
                                        local_t2p_l1340_856eb1152f_53 = value_90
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
                value_91 = local_t2p_l1338_7ba322e636_26.get()
                _roots.operands[0].append(value_91)
                return value_91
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

_linked_fn_t2p_rt_core_ts_stringSplit_121194____b874a42917 = False
def fn_t2p_rt_core_ts_stringSplit_121194____b874a42917(state, local_t2p_l1556_7a531d00b9_0, local_t2p_l1557_d39b357e03_1):
    "Generated function: fn_t2p_rt_core_ts_stringSplit_121194____b874a42917"
    global _linked_fn_t2p_rt_core_ts_stringSplit_121194____b874a42917, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringSplit_121194____b874a42917:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringSplit_121194____b874a42917 = True
    with state._heap.frame(state, (local_t2p_l1556_7a531d00b9_0, local_t2p_l1557_d39b357e03_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1556_7a531d00b9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1556_7a531d00b9_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("String.prototype.split called on null or undefined")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_10)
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
                value_12 = local_t2p_l1557_d39b357e03_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1558_54aa10e485_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1558_54aa10e485_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1557_d39b357e03_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1559_4bd30f882e_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1559_4bd30f882e_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1558_54aa10e485_15
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("split")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1560_43509ccb20_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1560_43509ccb20_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1560_43509ccb20_26
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 != 0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l1560_43509ccb20_26
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l1558_54aa10e485_15
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            try:
                                value_37 = local_t2p_l1556_7a531d00b9_0.get()
                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                value_39 = _Cell(value_38)
                                value_40 = local_t2p_l1559_4bd30f882e_20
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                value_42 = _Cell(value_41)
                                value_43 = _Vector([value_39, value_42], 2)
                                local_t2p_l1561_edcb7472f4_43 = _roots.bind(_Cell(value_43))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = _roots.keep(local_t2p_l1561_edcb7472f4_43)
                            value_46 = value_45
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_33, value_36, value_47)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1556_7a531d00b9_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("split")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_51, value_52)
                local_t2p_l1562_371ed14b4b_53 = value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1559_4bd30f882e_20
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 == 0
                if value_57:
                    value_58 = 4294967295.0
                else:
                    value_59 = local_t2p_l1559_4bd30f882e_20
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_61)
                    value_58 = value_62
                local_t2p_l1563_0b31a137e5_62 = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_64 = local_t2p_l1558_54aa10e485_15
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_66)
                        value_68 = value_67.encode('utf-16-le')
                        def value_69(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_70 = _roots.keep(value_69(value_68))
                        local_t2p_l1564_e5776ec7dd_70 = _roots.bind(_Cell(value_70))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l1564_e5776ec7dd_70)
                    value_73 = value_72
                local_t2p_l1565_1c867710b4_73 = value_73
                _roots.scopes[-1].append(local_t2p_l1565_1c867710b4_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_75 = _Vector([], 0)
                        local_t2p_l1566_95039040d1_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l1566_95039040d1_75)
                    value_78 = value_77
                local_t2p_l1567_78e24b75a8_78 = value_78
                _roots.scopes[-1].append(local_t2p_l1567_78e24b75a8_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l1563_0b31a137e5_62
                value_81 = value_80 == 0.0
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l1567_78e24b75a8_78
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_83)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l1558_54aa10e485_15
                value_86 = _storage._read_tag_37f69ecb266d05(value_85, _roots.operands[-1])
                value_87 = value_86 == 0
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l1567_78e24b75a8_78
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l1562_371ed14b4b_53
                        value_91 = value_90
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = value_89.capacity
                        try:
                            value_89.cells.append(_Cell(value_92))
                            value_94 = len(value_89.cells)
                            value_89.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                            if value_89.capacity != value_93:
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
                        value_95 = local_t2p_l1567_78e24b75a8_78
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_96)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_98 = local_t2p_l1562_371ed14b4b_53
                        value_99 = value_98.encode('utf-16-le')
                        def value_100(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_101 = value_100(value_99)
                        local_t2p_l1568_1f96886123_101 = _roots.bind(_Cell(value_101))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = _roots.keep(local_t2p_l1568_1f96886123_101)
                    value_104 = value_103
                local_t2p_l1569_796877d639_104 = value_104
                _roots.scopes[-1].append(local_t2p_l1569_796877d639_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l1565_1c867710b4_73
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106.get()
                _stmt_stack[-1].append(value_107)
                value_108 = len(value_107.cells)
                value_109 = int(value_108) & ((1 << 64) - 1)
                value_110 = float(value_109)
                value_111 = value_110 == 0.0
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l1563_0b31a137e5_62
                        value_113 = local_t2p_l1569_796877d639_104
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = len(value_114.cells)
                        value_116 = int(value_115) & ((1 << 64) - 1)
                        value_117 = float(value_116)
                        value_118 = value_112 < value_117
                        if value_118:
                            value_120 = local_t2p_l1563_0b31a137e5_62
                            value_119 = value_120
                        else:
                            value_121 = local_t2p_l1569_796877d639_104
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            _stmt_stack[-1].append(value_122)
                            value_123 = len(value_122.cells)
                            value_124 = int(value_123) & ((1 << 64) - 1)
                            value_125 = float(value_124)
                            value_119 = value_125
                        local_t2p_l1570_7c3e50e5c3_125 = value_119
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            local_t2p_l1571_b53a56d587_126 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_128 = local_t2p_l1571_b53a56d587_126
                                    value_129 = local_t2p_l1570_7c3e50e5c3_125
                                    value_130 = value_128 < value_129
                                    value_131 = value_130
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_131:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_132 = local_t2p_l1567_78e24b75a8_78
                                        if value_132 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_132.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = local_t2p_l1569_796877d639_104
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = local_t2p_l1571_b53a56d587_126
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = local_t2p_l1571_b53a56d587_126
                                        value_139 = value_138 + 1.0
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_135, value_137, value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = value_133.capacity
                                        try:
                                            value_133.cells.append(_Cell(value_141))
                                            value_143 = len(value_133.cells)
                                            value_133.capacity = value_142 if value_143 <= value_142 else max(value_143, max(1, value_142 * 2))
                                            if value_133.capacity != value_142:
                                                value_133.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_144 = local_t2p_l1571_b53a56d587_126
                                        value_145 = value_144 + 1.0
                                        local_t2p_l1571_b53a56d587_126 = value_145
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
                        value_146 = local_t2p_l1567_78e24b75a8_78
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_147)
                        _stmt_stack[-1].append(value_148)
                        _roots.operands[0].append(value_148)
                        return value_148
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = local_t2p_l1569_796877d639_104
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                _stmt_stack[-1].append(value_150)
                value_151 = len(value_150.cells)
                value_152 = int(value_151) & ((1 << 64) - 1)
                value_153 = float(value_152)
                value_154 = value_153 == 0.0
                if value_154:
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l1567_78e24b75a8_78
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = local_t2p_l1562_371ed14b4b_53
                        value_158 = value_157
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = value_156.capacity
                        try:
                            value_156.cells.append(_Cell(value_159))
                            value_161 = len(value_156.cells)
                            value_156.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                            if value_156.capacity != value_160:
                                value_156.owner = object()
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
                        value_162 = local_t2p_l1567_78e24b75a8_78
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_163)
                        _stmt_stack[-1].append(value_164)
                        _roots.operands[0].append(value_164)
                        return value_164
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1572_4daf635c62_164 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = local_t2p_l1569_796877d639_104
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l1565_1c867710b4_73
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(0.0)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_167, value_169, value_170)
                local_t2p_l1573_d074ebd4a5_171 = value_171
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_173 = local_t2p_l1573_d074ebd4a5_171
                        value_174 = value_173 >= 0.0
                        value_175 = value_174
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_175:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_176 = local_t2p_l1567_78e24b75a8_78
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l1569_796877d639_104
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l1572_4daf635c62_164
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l1573_d074ebd4a5_171
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_179, value_181, value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = value_177.capacity
                            try:
                                value_177.cells.append(_Cell(value_184))
                                value_186 = len(value_177.cells)
                                value_177.capacity = value_185 if value_186 <= value_185 else max(value_186, max(1, value_185 * 2))
                                if value_177.capacity != value_185:
                                    value_177.owner = object()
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
                            value_187 = local_t2p_l1567_78e24b75a8_78
                            if value_187 is None:
                                raise PortableFault(1, None)
                            value_188 = value_187.get()
                            _stmt_stack[-1].append(value_188)
                            value_189 = len(value_188.cells)
                            value_190 = int(value_189) & ((1 << 64) - 1)
                            value_191 = float(value_190)
                            value_192 = local_t2p_l1563_0b31a137e5_62
                            value_193 = value_191 == value_192
                            if value_193:
                                _stmt_stack.append([])
                                try:
                                    value_194 = local_t2p_l1567_78e24b75a8_78
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    _roots.operands[0].append(value_196)
                                    return value_196
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_197 = local_t2p_l1573_d074ebd4a5_171
                            value_198 = local_t2p_l1565_1c867710b4_73
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            value_200 = len(value_199.cells)
                            value_201 = int(value_200) & ((1 << 64) - 1)
                            value_202 = float(value_201)
                            value_203 = value_197 + value_202
                            local_t2p_l1572_4daf635c62_164 = value_203
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_204 = local_t2p_l1569_796877d639_104
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = local_t2p_l1565_1c867710b4_73
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l1572_4daf635c62_164
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_205, value_207, value_209)
                            local_t2p_l1573_d074ebd4a5_171 = value_210
                        except (_Return, _Thrown) as _stmt_error:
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
                value_211 = local_t2p_l1567_78e24b75a8_78
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211.get()
                _stmt_stack[-1].append(value_212)
                value_213 = local_t2p_l1569_796877d639_104
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = local_t2p_l1572_4daf635c62_164
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l1569_796877d639_104
                if value_217 is None:
                    raise PortableFault(1, None)
                value_218 = value_217.get()
                _stmt_stack[-1].append(value_218)
                value_219 = len(value_218.cells)
                value_220 = int(value_219) & ((1 << 64) - 1)
                value_221 = float(value_220)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_214, value_216, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = value_212.capacity
                try:
                    value_212.cells.append(_Cell(value_223))
                    value_225 = len(value_212.cells)
                    value_212.capacity = value_224 if value_225 <= value_224 else max(value_225, max(1, value_224 * 2))
                    if value_212.capacity != value_224:
                        value_212.owner = object()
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
                value_226 = local_t2p_l1567_78e24b75a8_78
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_227)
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

_linked_fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235 = False
def fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235(state, local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1):
    "Generated function: fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235"
    global _linked_fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayPop_138408____a9ca607235 = True
    with state._heap.frame(state, (local_t2p_l1744_8831f91762_0, local_t2p_l1745_aac493346b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1746_0f8e5d6a4a_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1746_0f8e5d6a4a_6
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1744_8831f91762_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("length")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_12, value_13, value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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
            try:
                local_t2p_l1747_13cc937230_18 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 6
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l1744_8831f91762_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24.tag != 6:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                    _stmt_stack[-1].append(value_27)
                    value_29 = _storage._read_tag_798546d244897c(value_27, _stmt_stack[-1])
                    value_30 = value_29 == 3
                    value_23 = value_30
                if value_23:
                    try:
                        value_31 = local_t2p_l1744_8831f91762_0.get()
                        if value_31.tag != 6:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                        if value_34.tag != 3:
                            raise PortableFault(1, None)
                        value_35 = value_34.cells[2].get()
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        local_t2p_l1747_13cc937230_18 = value_37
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
                value_38 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l1746_0f8e5d6a4a_6
                value_42 = value_41 - 1.0
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l1748_bf64237973_44 = value_44
                _roots.scopes[-1].append(local_t2p_l1748_bf64237973_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    try:
                        value_49 = local_t2p_l1746_0f8e5d6a4a_6
                        value_50 = value_49 - 1.0
                        local_t2p_l1749_56fde570e9_50 = value_50
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = local_t2p_l1749_56fde570e9_50
                    value_53 = value_52 == 0.0
                    if value_53:
                        value_54 = "0"
                    else:
                        value_55 = local_t2p_l1749_56fde570e9_50
                        value_56 = _roots.keep(_t2p_float_text(value_55, 64, "Decimal"))
                        value_54 = value_56
                    value_57 = _roots.keep(value_54)
                value_58 = "" + value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDelete_281708____d04f1420b6(state, value_48, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("length")
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l1746_0f8e5d6a4a_6
                value_66 = value_65 - 1.0
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_63, value_64, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l1744_8831f91762_0.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _storage._read_tag_37f69ecb266d05(value_71, _roots.operands[-1])
                value_73 = value_72 == 6
                value_74 = value_73
                if value_73:
                    value_75 = local_t2p_l1744_8831f91762_0.get()
                    _stmt_stack[-1].append(value_75)
                    if value_75.tag != 6:
                        raise PortableFault(1, None)
                    value_76 = value_75._read(0)
                    _stmt_stack[-1].append(value_76)
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = (value_77._fields[5].get() if value_77._addressed & (1 << 5) else value_77._fields[5])
                    _stmt_stack[-1].append(value_78)
                    value_80 = _storage._read_tag_798546d244897c(value_78, _stmt_stack[-1])
                    value_81 = value_80 == 3
                    value_74 = value_81
                value_82 = value_74
                if value_74:
                    value_83 = local_t2p_l1747_13cc937230_18
                    value_82 = value_83
                if value_82:
                    try:
                        value_84 = None
                        try:
                            value_86 = local_t2p_l1744_8831f91762_0.get()
                            if value_86.tag != 6:
                                raise PortableFault(1, None)
                            value_87 = value_86._read(0)
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                            if value_89.tag != 3:
                                raise PortableFault(1, None)
                            value_90 = value_89.cells[2].get()
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_85 = value_91
                        except PortableFault as value_92:
                            value_84 = value_92
                            value_85 = None
                        if value_84 is not None:
                            raise value_84
                        value_85._cell(1).value = True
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
                value_93 = local_t2p_l1748_bf64237973_44
                value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31 = False
def fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31(state, local_t2p_l1764_761977bbe0_0, local_t2p_l1765_66a86edfd2_1):
    "Generated function: fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31"
    global _linked_fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayJoin_140434____ba12204b31 = True
    with state._heap.frame(state, (local_t2p_l1764_761977bbe0_0, local_t2p_l1765_66a86edfd2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1764_761977bbe0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1766_b803a03842_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1765_66a86edfd2_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1767_da81caf929_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1767_da81caf929_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1767_da81caf929_11
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    value_16 = ","
                else:
                    value_17 = local_t2p_l1767_da81caf929_11
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_19)
                    value_16 = value_20
                local_t2p_l1768_42c9df9c34_20 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1764_761977bbe0_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                value_24 = value_23 != 6
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: missing array join receiver")
                        _stmt_stack[-1].append(value_25)
                        value_26 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        raise _Return(value_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1769_49d1eccc2f_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l1769_49d1eccc2f_26
                            value_29 = state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.get()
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
                                value_36 = state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l1769_49d1eccc2f_26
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
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l1764_761977bbe0_0.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42.tag != 6:
                                    raise PortableFault(1, None)
                                value_43 = value_42._read(0)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _reference_identity(value_41) == _reference_identity(value_43)
                                if value_44:
                                    with _roots.heap.statement_context:
                                        value_45 = _Cell("")
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        raise _Return(value_46)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_47 = local_t2p_l1769_49d1eccc2f_26
                                value_48 = value_47 + 1.0
                                local_t2p_l1769_49d1eccc2f_26 = value_48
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
                value_49 = state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l1764_761977bbe0_0.get()
                _stmt_stack[-1].append(value_51)
                if value_51.tag != 6:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = value_50.capacity
                try:
                    value_50.cells.append(_Cell(value_52))
                    value_54 = len(value_50.cells)
                    value_50.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                    if value_50.capacity != value_53:
                        value_50.owner = object()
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
                value_55 = None
                try:
                    try:
                        try:
                            local_t2p_l1770_1bbe12fe52_56 = ""
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l1771_dbf24c329b_57 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_59 = local_t2p_l1771_dbf24c329b_57
                                        value_60 = local_t2p_l1766_b803a03842_6
                                        value_61 = value_59 < value_60
                                        value_62 = value_61
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_62:
                                        break
                                    try:
                                        def value_63():
                                            nonlocal local_t2p_l1766_b803a03842_6, local_t2p_l1768_42c9df9c34_20, local_t2p_l1770_1bbe12fe52_56, local_t2p_l1771_dbf24c329b_57
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l1771_dbf24c329b_57
                                                    value_65 = value_64 > 0.0
                                                    if value_65:
                                                        try:
                                                            value_66 = local_t2p_l1770_1bbe12fe52_56
                                                            value_67 = local_t2p_l1768_42c9df9c34_20
                                                            value_68 = value_66 + value_67
                                                            local_t2p_l1770_1bbe12fe52_56 = value_68
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_69 = local_t2p_l1764_761977bbe0_0.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = local_t2p_l1771_dbf24c329b_57
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_71, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    local_t2p_l1772_72bdba7adb_74 = value_74
                                                    _roots.scopes[-1].append(local_t2p_l1772_72bdba7adb_74)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_76 = local_t2p_l1772_72bdba7adb_74
                                                    value_77 = _storage._read_tag_37f69ecb266d05(value_76, _roots.operands[-1])
                                                    value_78 = value_77 != 0
                                                    value_79 = value_78
                                                    if value_78:
                                                        value_80 = local_t2p_l1772_72bdba7adb_74
                                                        value_81 = _storage._read_tag_37f69ecb266d05(value_80, _roots.operands[-1])
                                                        value_82 = value_81 != 1
                                                        value_79 = value_82
                                                    if value_79:
                                                        with _roots.heap.statement_context:
                                                            value_83 = local_t2p_l1770_1bbe12fe52_56
                                                            value_84 = local_t2p_l1772_72bdba7adb_74
                                                            value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_86)
                                                            value_88 = value_83 + value_87
                                                            local_t2p_l1770_1bbe12fe52_56 = value_88
                                                    else:
                                                        pass
                                        value_63()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_89():
                                            nonlocal local_t2p_l1766_b803a03842_6, local_t2p_l1768_42c9df9c34_20, local_t2p_l1770_1bbe12fe52_56, local_t2p_l1771_dbf24c329b_57
                                            try:
                                                value_90 = local_t2p_l1771_dbf24c329b_57
                                                value_91 = value_90 + 1.0
                                                local_t2p_l1771_dbf24c329b_57 = value_91
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l1770_1bbe12fe52_56
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_93)
                            _stmt_stack[-1].append(value_94)
                            raise _Return(value_94)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_56:
                        raise
                except BaseException as value_56:
                    value_55 = value_56
                if not isinstance(value_55, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_55):
                            _stmt_stack.append([])
                            try:
                                value_95 = state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.get()
                                _stmt_stack[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = len(value_96.cells)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                value_99 = value_98 > 0
                                if value_99:
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = state.global_t2p_rt_core_ts_joiningArrays_140394____800a015503.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = len(value_102.cells)
                                        value_104 = int(value_103) & ((1 << 64) - 1)
                                        value_105 = value_104 - 1
                                        value_106 = int(value_105) & ((1 << 64) - 1)
                                        if value_100 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_100.get()
                                        _stmt_stack[-1].append(value_107)
                                        if value_106 < 0 or value_106 > len(value_107.cells):
                                            raise PortableFault(1, None)
                                        for value_108 in value_107.cells[value_106:]:
                                            value_108.clear()
                                        del value_107.cells[value_106:]
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_56:
                        value_55 = value_56
                if value_55 is not None:
                    raise value_55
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

_linked_fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe = False
def fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe(state, local_t2p_l2075_a1551d4a7a_0, local_t2p_l2076_9111a9729a_1):
    "Generated function: fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe"
    global _linked_fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectExtensible_168806__fa121a0cfe = True
    with state._heap.frame(state, (local_t2p_l2075_a1551d4a7a_0, local_t2p_l2076_9111a9729a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2076_9111a9729a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2077_098d73c45b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2077_098d73c45b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2077_098d73c45b_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.isExtensible called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l2077_098d73c45b_6
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_internalExtensible_162395_6a286d53dc(state, value_15)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_17)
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

_linked_fn_t2p_rt_core_ts_proxySet_171758____ca69a9c1c5 = False
def fn_t2p_rt_core_ts_proxySet_171758____ca69a9c1c5(state, local_t2p_l2101_1e0f983156_0, local_t2p_l2102_2598e014ed_1, local_t2p_l2103_5cfb7cc800_2, local_t2p_l2104_b1b175acc2_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySet_171758____ca69a9c1c5"
    global _linked_fn_t2p_rt_core_ts_proxySet_171758____ca69a9c1c5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_proxySet_171758____ca69a9c1c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_proxySet_171758____ca69a9c1c5 = True
    with state._heap.frame(state, (local_t2p_l2101_1e0f983156_0, local_t2p_l2102_2598e014ed_1, local_t2p_l2103_5cfb7cc800_2, local_t2p_l2104_b1b175acc2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2101_1e0f983156_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2102_2598e014ed_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2103_5cfb7cc800_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2104_b1b175acc2_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e(state, value_7, value_10, value_13, value_16, value_17)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489 = False
def fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_185852____c9f1adc489 = True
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
                value_3 = _Cell("find")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFind_146357____8e2333119f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFind_146357____8e2333119f, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayFind_146357____8e2333119f), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213 = False
def fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187122____c1656aa213 = True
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
                value_3 = _Cell("padStart")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringPadStart_119805____6b25eb2312), (state, ))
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

_linked_fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913 = False
def fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913(state, local_t2p_l2301_c96c311476_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913"
    global _linked_fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_weakDiagnostic_203224____d2d8c75913 = True
    with state._heap.frame(state, (local_t2p_l2301_c96c311476_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2301_c96c311476_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 5
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2301_c96c311476_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5.tag != 5:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_7)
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
                value_9 = local_t2p_l2301_c96c311476_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                value_11 = value_10 != 6
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2301_c96c311476_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_14)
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
            try:
                value_16 = local_t2p_l2301_c96c311476_0.get()
                if value_16.tag != 6:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                value_20 = _storage._copy_798546d244897c(value_19, False)
                local_t2p_l2302_1c26a75962_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2302_1c26a75962_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2302_1c26a75962_20
                value_24 = _storage._read_tag_798546d244897c(value_22, _stmt_stack[-1])
                value_25 = value_24 == 3
                if value_25:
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
                value_26 = local_t2p_l2302_1c26a75962_20
                value_28 = _storage._read_tag_798546d244897c(value_26, _stmt_stack[-1])
                value_29 = value_28 == 19
                if value_29:
                    try:
                        return "#<WeakMap>"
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
                value_30 = local_t2p_l2302_1c26a75962_20
                value_32 = _storage._read_tag_798546d244897c(value_30, _stmt_stack[-1])
                value_33 = value_32 == 20
                if value_33:
                    try:
                        return "#<WeakSet>"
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
                value_34 = local_t2p_l2302_1c26a75962_20
                value_36 = _storage._read_tag_798546d244897c(value_34, _stmt_stack[-1])
                value_37 = value_36 == 17
                if value_37:
                    try:
                        return "#<Map>"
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
                value_38 = local_t2p_l2302_1c26a75962_20
                value_40 = _storage._read_tag_798546d244897c(value_38, _stmt_stack[-1])
                value_41 = value_40 == 18
                if value_41:
                    try:
                        return "#<Set>"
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
                value_42 = local_t2p_l2302_1c26a75962_20
                value_44 = _storage._read_tag_798546d244897c(value_42, _stmt_stack[-1])
                value_45 = value_44 == 5
                value_46 = value_45
                if value_45:
                    value_47 = local_t2p_l2302_1c26a75962_20
                    if value_47.tag != 5:
                        raise PortableFault(1, None)
                    value_48 = value_47.cells[3].get()
                    value_49 = _roots.keep(len(value_48.encode('utf-16-le')) // 2)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = float(value_50)
                    value_52 = value_51 <= 100.0
                    value_46 = value_52
                if value_46:
                    try:
                        value_53 = local_t2p_l2302_1c26a75962_20
                        if value_53.tag != 5:
                            raise PortableFault(1, None)
                        value_54 = value_53.cells[3].get()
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
                value_55 = local_t2p_l2302_1c26a75962_20
                value_57 = _storage._read_tag_798546d244897c(value_55, _stmt_stack[-1])
                value_58 = value_57 == 9
                if value_58:
                    try:
                        value_59 = local_t2p_l2302_1c26a75962_20
                        if value_59.tag != 9:
                            raise PortableFault(1, None)
                        value_60 = value_59.cells[0].get()
                        value_61 = "function " + value_60
                        value_62 = value_61 + "() { [native code] }"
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
                value_63 = local_t2p_l2302_1c26a75962_20
                value_65 = _storage._read_tag_798546d244897c(value_63, _stmt_stack[-1])
                value_66 = value_65 == 10
                if value_66:
                    try:
                        value_67 = local_t2p_l2302_1c26a75962_20
                        if value_67.tag != 10:
                            raise PortableFault(1, None)
                        value_68 = value_67.cells[0].get()
                        value_69 = "function " + value_68
                        value_70 = value_69 + "() { [native code] }"
                        return value_70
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
                value_71 = local_t2p_l2302_1c26a75962_20
                value_73 = _storage._read_tag_798546d244897c(value_71, _stmt_stack[-1])
                value_74 = value_73 == 0
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l2301_c96c311476_0.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75.tag != 6:
                            raise PortableFault(1, None)
                        value_76 = value_75._read(0)
                        _stmt_stack[-1].append(value_76)
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = (value_77._fields[7].get() if value_77._addressed & (1 << 7) else value_77._fields[7])
                        value_79 = value_78 == "WeakMap"
                        value_80 = value_79
                        if not value_79:
                            value_81 = local_t2p_l2301_c96c311476_0.get()
                            _stmt_stack[-1].append(value_81)
                            if value_81.tag != 6:
                                raise PortableFault(1, None)
                            value_82 = value_81._read(0)
                            _stmt_stack[-1].append(value_82)
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = (value_83._fields[7].get() if value_83._addressed & (1 << 7) else value_83._fields[7])
                            value_85 = value_84 == "WeakSet"
                            value_80 = value_85
                        if value_80:
                            try:
                                value_86 = local_t2p_l2301_c96c311476_0.get()
                                if value_86.tag != 6:
                                    raise PortableFault(1, None)
                                value_87 = value_86._read(0)
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                value_89 = (value_88._fields[7].get() if value_88._addressed & (1 << 7) else value_88._fields[7])
                                value_90 = "#<" + value_89
                                value_91 = value_90 + ">"
                                return value_91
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
                        value_92 = local_t2p_l2301_c96c311476_0.get()
                        _stmt_stack[-1].append(value_92)
                        if value_92.tag != 6:
                            raise PortableFault(1, None)
                        value_93 = value_92._read(0)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("toString")
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, value_94, value_95)
                        value_97 = value_96 >= 0.0
                        value_98 = value_97
                        if not value_97:
                            value_99 = local_t2p_l2301_c96c311476_0.get()
                            _stmt_stack[-1].append(value_99)
                            if value_99.tag != 6:
                                raise PortableFault(1, None)
                            value_100 = value_99._read(0)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = value_102.tag
                            value_104 = value_103 == 1
                            value_98 = value_104
                        if value_98:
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
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l2301_c96c311476_0.get()
                        _stmt_stack[-1].append(value_105)
                        if value_105.tag != 6:
                            raise PortableFault(1, None)
                        value_106 = value_105._read(0)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_109, value_113)
                        if value_114:
                            try:
                                return "#<Object>"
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
                value_115 = _Cell("t2p: weak collection diagnostics need side-effect-free inspection for this object kind")
                _stmt_stack[-1].append(value_115)
                value_116 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_115)
                _stmt_stack[-1].append(value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3 = False
def fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3(state, local_t2p_l2323_73a0d0e405_0, local_t2p_l2324_3ca9a449fc_1):
    "Generated function: fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3"
    global _linked_fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_weakAdd_206431____dbfdffa4c3 = True
    with state._heap.frame(state, (local_t2p_l2323_73a0d0e405_0, local_t2p_l2324_3ca9a449fc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2323_73a0d0e405_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2324_3ca9a449fc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_weakPut_205770____59a13192a1(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21 = False
def fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21(state, local_t2p_l2377_fdca215500_0, local_t2p_l2378_e598130898_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21"
    global _linked_fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_weakMapConstruct_211456___d617c25e21 = True
    with state._heap.frame(state, (local_t2p_l2377_fdca215500_0, local_t2p_l2378_e598130898_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2377_fdca215500_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2378_e598130898_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5 = False
def fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5(state, local_t2p_l2445_cfae4eb089_0, local_t2p_l2446_64ab0a8afa_1):
    "Generated function: fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5"
    global _linked_fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5, unit_4d89f1d7a209, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_setAdd_217939____5a8fc33de5 = True
    with state._heap.frame(state, (local_t2p_l2445_cfae4eb089_0, local_t2p_l2446_64ab0a8afa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2446_64ab0a8afa_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2447_a7ea26a893_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2447_a7ea26a893_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2445_cfae4eb089_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("add")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2447_a7ea26a893_6
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2447_a7ea26a893_6
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_entriesSet_214733____0d106411c3(state, value_13, value_16, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = local_t2p_l2445_cfae4eb089_0.get()
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce = False
def fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce(state, local_t2p_l2516_1a41a36510_0):
    "Generated function: fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce"
    global _linked_fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_ownKeys_226548____6477e3b2ce = True
    with state._heap.frame(state, (local_t2p_l2516_1a41a36510_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2516_1a41a36510_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_ownStringKeys_226778____f6d885a5e6(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3 = False
def fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3(state, local_t2p_l2825_7f01bf7a72_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3"
    global _linked_fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsLogString_262732____324e1bf5d3 = True
    with state._heap.frame(state, (local_t2p_l2825_7f01bf7a72_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l2825_7f01bf7a72_0.get()
                    value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
                    local_t2p_l2826_4d5ee6d41e_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l2826_4d5ee6d41e_3
                    value_6 = value_5 == 0
                    if value_6:
                        try:
                            return "undefined"
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l2826_4d5ee6d41e_3
                            value_8 = value_7 == 1
                            if value_8:
                                try:
                                    return "null"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_9 = local_t2p_l2826_4d5ee6d41e_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l2826_4d5ee6d41e_3
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l2825_7f01bf7a72_0.get()
                                                _stmt_stack[-1].append(value_12)
                                                if value_12.tag != 2:
                                                    raise PortableFault(1, None)
                                                value_13 = value_12._read(0)
                                                if value_13:
                                                    value_14 = "true"
                                                else:
                                                    value_14 = "false"
                                                raise _Return(value_14)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_11()
                                    else:
                                        def value_15():
                                            nonlocal local_t2p_l2826_4d5ee6d41e_3
                                            with _roots.heap.statement_context:
                                                value_16 = local_t2p_l2826_4d5ee6d41e_3
                                                value_17 = value_16 == 3
                                                if value_17:
                                                    with _roots.heap.statement_context:
                                                        value_18 = local_t2p_l2825_7f01bf7a72_0.get()
                                                        _stmt_stack[-1].append(value_18)
                                                        if value_18.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_19 = value_18._read(0)
                                                        value_20 = value_19 == 0.0
                                                        value_21 = value_20
                                                        if value_20:
                                                            value_22 = local_t2p_l2825_7f01bf7a72_0.get()
                                                            _stmt_stack[-1].append(value_22)
                                                            if value_22.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_23 = value_22._read(0)
                                                            if value_23 == 0.0:
                                                                value_24 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_23))
                                                            else:
                                                                value_24 = 1.0 / value_23
                                                            value_25 = value_24 < 0.0
                                                            value_21 = value_25
                                                        if value_21:
                                                            with _roots.heap.statement_context:
                                                                raise _Return("-0")
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_26 = local_t2p_l2825_7f01bf7a72_0.get()
                                                                if value_26.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_27 = value_26._read(0)
                                                                local_t2p_l2827_437ffdb266_27 = value_27
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_29 = local_t2p_l2827_437ffdb266_27
                                                            value_30 = value_29 == 0.0
                                                            if value_30:
                                                                value_31 = "0"
                                                            else:
                                                                value_32 = local_t2p_l2827_437ffdb266_27
                                                                value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                                                                value_31 = value_33
                                                            value_34 = _roots.keep(value_31)
                                                        value_35 = "" + value_34
                                                        value_36 = value_35 + ""
                                                        raise _Return(value_36)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_37 = local_t2p_l2826_4d5ee6d41e_3
                                                        value_38 = value_37 == 4
                                                        if value_38:
                                                            with _roots.heap.statement_context:
                                                                value_39 = local_t2p_l2825_7f01bf7a72_0.get()
                                                                _stmt_stack[-1].append(value_39)
                                                                if value_39.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_40 = value_39._read(0)
                                                                raise _Return(value_40)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_41 = local_t2p_l2826_4d5ee6d41e_3
                                                                value_42 = value_41 == 5
                                                                if value_42:
                                                                    with _roots.heap.statement_context:
                                                                        value_43 = local_t2p_l2825_7f01bf7a72_0.get()
                                                                        _stmt_stack[-1].append(value_43)
                                                                        if value_43.tag != 5:
                                                                            raise PortableFault(1, None)
                                                                        value_44 = value_43._read(0)
                                                                        _stmt_stack[-1].append(value_44)
                                                                        value_45 = _Cell(value_44)
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_88834____d6a15a052d(state, value_45)
                                                                        raise _Return(value_46)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_47 = local_t2p_l2826_4d5ee6d41e_3
                                                                        value_48 = value_47 == 6
                                                                        if value_48:
                                                                            with _roots.heap.statement_context:
                                                                                value_49 = _Cell("t2p: console.log of an object (util.inspect) is not translated yet")
                                                                                _stmt_stack[-1].append(value_49)
                                                                                value_50 = fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                                                                                _stmt_stack[-1].append(value_50)
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return("")
                                                                        else:
                                                                            pass
                                        value_15()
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

_linked_fn_t2p_rt_core_ts_mathRound_272652____666e349534 = False
def fn_t2p_rt_core_ts_mathRound_272652____666e349534(state, local_t2p_l2926_6ab9830b34_0, local_t2p_l2927_e8a0277a4c_1):
    "Generated function: fn_t2p_rt_core_ts_mathRound_272652____666e349534"
    global _linked_fn_t2p_rt_core_ts_mathRound_272652____666e349534, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mathRound_272652____666e349534:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mathRound_272652____666e349534 = True
    with state._heap.frame(state, (local_t2p_l2926_6ab9830b34_0, local_t2p_l2927_e8a0277a4c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2927_e8a0277a4c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberArg_272292____73249199c5(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_roundNumber_272104____7f1c174c67(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8 = False
def fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8(state, local_t2p_l2928_99ec78c52f_0, local_t2p_l2929_f30514be7d_1):
    "Generated function: fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8"
    global _linked_fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_mathTrunc_272785____18a934cff8 = True
    with state._heap.frame(state, (local_t2p_l2928_99ec78c52f_0, local_t2p_l2929_f30514be7d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2929_f30514be7d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_numberArg_272292____73249199c5(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_truncNumber_271668____71fc490592(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2 = False
def fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2(state, local_t2p_l2980_0caf4e797e_0, local_t2p_l2981_b24843ea65_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2"
    global _linked_fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsNaN_277912____84e3d264a2 = True
    with state._heap.frame(state, (local_t2p_l2980_0caf4e797e_0, local_t2p_l2981_b24843ea65_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2981_b24843ea65_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2982_bd5ce9c8b0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2982_bd5ce9c8b0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = local_t2p_l2982_bd5ce9c8b0_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, None)
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2982_bd5ce9c8b0_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = local_t2p_l2982_bd5ce9c8b0_6
                    if value_14.tag != 3:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    value_16 = value_13 != value_15
                    value_11 = value_16
                value_17 = value_11
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad = False
def fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad(state, local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad"
    global _linked_fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDestructureGet_285895___18207a4fad = True
    with state._heap.frame(state, (local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3032_3e7ef5a2b5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_285415___05b39b4e94(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3034_9f4bb6f805_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3034_9f4bb6f805_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l3034_9f4bb6f805_6
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                        value_11 = not (value_10)
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l3034_9f4bb6f805_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            value_16 = local_t2p_l3033_914104506e_1.get()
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
                            value_19 = local_t2p_l3034_9f4bb6f805_6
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
                            value_24 = local_t2p_l3034_9f4bb6f805_6
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_23, value_27)
                            local_t2p_l3035_32874fe6b3_28 = value_28
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l3035_32874fe6b3_28
                            value_31 = value_30 < 0.0
                            if value_31:
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l3034_9f4bb6f805_6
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
                                value_39 = local_t2p_l3034_9f4bb6f805_6
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_38 = value_40
                            except PortableFault as value_41:
                                value_37 = value_41
                                value_38 = None
                            value_42 = local_t2p_l3035_32874fe6b3_28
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
                            value_44 = local_t2p_l3034_9f4bb6f805_6
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                            local_t2p_l3036_ba51f21126_46 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_48 = None
                            try:
                                value_50 = local_t2p_l3034_9f4bb6f805_6
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_49 = value_51
                            except PortableFault as value_52:
                                value_48 = value_52
                                value_49 = None
                            value_53 = local_t2p_l3034_9f4bb6f805_6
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
                            value_57 = local_t2p_l3036_ba51f21126_46
                            value_58 = local_t2p_l3033_914104506e_1.get()
                            value_59 = value_57 == value_58
                            if value_59:
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l3034_9f4bb6f805_6
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l3035_32874fe6b3_28
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_64, value_66)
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
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3 = False
def fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3(state, local_t2p_l3056_654241a421_0, local_t2p_l3057_1f04b71e77_1):
    "Generated function: fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3"
    global _linked_fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsObjectRest_287724____81291be2f3 = True
    with state._heap.frame(state, (local_t2p_l3056_654241a421_0, local_t2p_l3057_1f04b71e77_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3058_393c50e273_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3058_393c50e273_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3058_393c50e273_3
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3056_654241a421_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3057_1f04b71e77_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_copyOwnEnumerable_287878__7590428c0c(state, value_7, value_10, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3058_393c50e273_3
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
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

_linked_fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d = False
def fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d(state, local_t2p_l3075_6087d86eba_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d"
    global _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallRealmExit_289993_2b82bfc63d = True
    with state._heap.frame(state, (local_t2p_l3075_6087d86eba_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l3075_6087d86eba_0.get()
                state.global_t2p_rt_core_ts_realmExit_289004____92f8255da7.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                state.global_t2p_rt_core_ts_realmExitInstalled_289041_bfec1c7be9.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35 = False
def fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35(state, local_t2p_l3078_560962236a_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35"
    global _linked_fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35 = True
    with state._heap.frame(state, (local_t2p_l3078_560962236a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = state.global_t2p_rt_core_ts_realmHostRun_289072____6d246c0545.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l3078_560962236a_0.get()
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
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global_t2p_rt_core_ts_realmHostRun_289072____6d246c0545.get()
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
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = state.global_t2p_rt_core_ts_realmHostInstalled_289192_682c144f49.get()
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = state.global_t2p_rt_core_ts_realmHostRun_289072____6d246c0545.get()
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

_linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c = False
def fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c(state, local_t2p_l3079_26785843ae_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c"
    global _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c = True
    with state._heap.frame(state, (local_t2p_l3079_26785843ae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmEntryChecks_288944___9aa341e7b8.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l3079_26785843ae_0.get()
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

_linked_fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1 = False
def fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1"
    global _linked_fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFinishJobs_292252____0fe1aa03f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_288874___982f05d540.get()
                if value_1:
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
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = fn_t2p_rt_core_ts_jsRunHostSession_290528___ce8604ea35(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = state.global_t2p_rt_core_ts_realmExitInstalled_289041_bfec1c7be9.get()
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global_t2p_rt_core_ts_realmExit_289004____92f8255da7.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.invoke()
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCheckEntryCompletion_29_b0a28e6512(state, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsReleaseHostSession_2911_5743750f16(state)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_293123____17606ce656 = False
def fn_t2p_rt_core_ts_t2p_top_293123____17606ce656(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293123____17606ce656"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293123____17606ce656, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293123____17606ce656:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_293123____17606ce656 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_024d126353.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Boolean.prototype")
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

_linked_fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa = False
def fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa(state):
    "Generated function: fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa"
    global _linked_fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f = False
def fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_184659_done___ini_d14c2b488f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_184659____5192ce6bf8(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf = False
def fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_186713_done___ini_0b27ff6dcf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_186713____019748823b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3 = False
def fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_187577_done___ini_a406f9a7d3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_187577____39c9752788(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec = False
def fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_187925_done___ini_53949354ec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_187925____b4a459289e(state)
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

_linked_fn_t2p_rt_core_ts_stringIteratorPrototype_1_e9f2cb445e = False
def fn_t2p_rt_core_ts_stringIteratorPrototype_1_e9f2cb445e(state):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorPrototype_1_e9f2cb445e"
    global _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_1_e9f2cb445e, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_1_e9f2cb445e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_1_e9f2cb445e = True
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

def fn_t2p_rt_core_ts_realmHostInstalled_289192_3de90258c0(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmHostInstalled_289192_3de90258c0"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a = False
def fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_292550____023650769e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f = False
def fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_292923____98fb00a50d(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a941929bdb(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a941929bdb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_mathGlobalCache_12389___i_452f1052fa(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97c3eb228f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationBooleanPrototy_0fce9ae0d3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_12f55edb5f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_asyncFunctionPrototype_55_c4693c4613(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c6a6fb49f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_moduleFunctionValues_6009_d3662b70bd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_651431bd2b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_wellKnownSymbols_88500____9f17e1c060(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_688a39bf94 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_184203_done___ini_f3a22e8ab7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_9cc73f5b02 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_25f4c0b8f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_185999_done___ini_ac6e2d363b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a4439a72dc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_187322_done___ini_401d4a9054(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_54078a2953 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_188491_done___ini_a82938b95b(state)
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
