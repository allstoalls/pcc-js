# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961 = False
def fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961(state):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961"
    global _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsContinuationData_2986___5ae872c961 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf = False
def fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state):
    "Generated function: fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf"
    global _linked_fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8 = False
def fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, local_t2p_l68_7c1e8a52bd_0):
    "Generated function: fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8"
    global _linked_fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l68_7c1e8a52bd_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l68_7c1e8a52bd_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb = False
def fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb(state, local_t2p_l81_ac80d6242e_0):
    "Generated function: fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb"
    global _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb = True
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l82_620cd159b2_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l82_620cd159b2_2)
                    value_5 = value_4
                local_t2p_l83_8862fa430a_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l84_b80febd6a6_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l84_b80febd6a6_6
                            value_9 = local_t2p_l81_ac80d6242e_0.get()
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
                                    value_16 = local_t2p_l81_ac80d6242e_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l84_b80febd6a6_6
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
                                    local_t2p_l85_d19e62c43f_21 = value_21
                                    _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_21)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_23 = local_t2p_l83_8862fa430a_5.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = len(value_24.cells)
                                    value_26 = int(value_25) & ((1 << 64) - 1)
                                    value_27 = float(value_26)
                                    local_t2p_l86_e42fdd540d_27 = value_27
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
                                            value_29 = local_t2p_l86_e42fdd540d_27
                                            value_30 = value_29 > 0.0
                                            value_31 = value_30
                                            if value_30:
                                                value_32 = local_t2p_l83_8862fa430a_5.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = local_t2p_l86_e42fdd540d_27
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
                                                value_42 = local_t2p_l85_d19e62c43f_21
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790(state, value_41, value_45)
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
                                                nonlocal local_t2p_l84_b80febd6a6_6, local_t2p_l86_e42fdd540d_27
                                                try:
                                                    value_50 = local_t2p_l86_e42fdd540d_27
                                                    value_51 = value_50 - 1.0
                                                    local_t2p_l86_e42fdd540d_27 = value_51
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
                                    value_52 = local_t2p_l86_e42fdd540d_27
                                    value_53 = value_52 > 0.0
                                    value_54 = value_53
                                    if value_53:
                                        value_55 = local_t2p_l83_8862fa430a_5.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l86_e42fdd540d_27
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
                                        value_64 = local_t2p_l85_d19e62c43f_21
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                        value_67 = value_63 == value_66
                                        value_54 = value_67
                                    value_68 = value_54
                                    if not value_54:
                                        value_69 = local_t2p_l86_e42fdd540d_27
                                        value_70 = local_t2p_l83_8862fa430a_5.get()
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
                                            value_77 = local_t2p_l83_8862fa430a_5.get()
                                            _stmt_stack[-1].append(value_77)
                                            if value_77 is None:
                                                raise PortableFault(1, None)
                                            value_78 = value_77.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = local_t2p_l86_e42fdd540d_27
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
                                            value_85 = local_t2p_l85_d19e62c43f_21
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
                                            nonlocal local_t2p_l84_b80febd6a6_6, local_t2p_l86_e42fdd540d_27
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = _Cell("t2p: duplicate module namespace export")
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_90)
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
                                    value_92 = local_t2p_l83_8862fa430a_5.get()
                                    _stmt_stack[-1].append(value_92)
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _stmt_stack[-1].append(value_93)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_94 = local_t2p_l85_d19e62c43f_21
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                                            value_97 = local_t2p_l85_d19e62c43f_21
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97.get()
                                            value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                            value_100 = local_t2p_l85_d19e62c43f_21
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5(value_96, value_99, value_102)
                                            local_t2p_l87_b8501ed3b0_103 = _roots.bind(_Cell(value_103))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = _roots.keep(local_t2p_l87_b8501ed3b0_103)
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
                                        value_109 = local_t2p_l83_8862fa430a_5.get()
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_111 = len(value_110.cells)
                                        value_112 = int(value_111) & ((1 << 64) - 1)
                                        value_113 = float(value_112)
                                        value_114 = value_113 - 1.0
                                        local_t2p_l88_53a4f681e3_114 = value_114
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_116 = local_t2p_l88_53a4f681e3_114
                                                value_117 = local_t2p_l86_e42fdd540d_27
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
                                                    nonlocal local_t2p_l84_b80febd6a6_6, local_t2p_l86_e42fdd540d_27, local_t2p_l88_53a4f681e3_114
                                                    try:
                                                        value_121 = None
                                                        try:
                                                            value_123 = local_t2p_l83_8862fa430a_5.get()
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            value_122 = value_124
                                                        except PortableFault as value_125:
                                                            value_121 = value_125
                                                            value_122 = None
                                                        value_126 = local_t2p_l88_53a4f681e3_114
                                                        value_127 = value_126
                                                        if math.isnan(value_127):
                                                            value_127 = 0
                                                        elif math.isinf(value_127):
                                                            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                                        else:
                                                            value_127 = int(value_127)
                                                        value_128 = int(value_127) & ((1 << 64) - 1)
                                                        value_129 = local_t2p_l83_8862fa430a_5.get()
                                                        if value_129 is None:
                                                            raise PortableFault(1, None)
                                                        value_130 = value_129.get()
                                                        value_131 = local_t2p_l88_53a4f681e3_114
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
                                                    nonlocal local_t2p_l84_b80febd6a6_6, local_t2p_l86_e42fdd540d_27, local_t2p_l88_53a4f681e3_114
                                                    try:
                                                        value_137 = local_t2p_l88_53a4f681e3_114
                                                        value_138 = value_137 - 1.0
                                                        local_t2p_l88_53a4f681e3_114 = value_138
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
                                        value_141 = local_t2p_l83_8862fa430a_5.get()
                                        _stmt_stack[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_140 = value_142
                                    except PortableFault as value_143:
                                        value_139 = value_143
                                        value_140 = None
                                    value_144 = local_t2p_l86_e42fdd540d_27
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
                                            value_147 = local_t2p_l85_d19e62c43f_21
                                            if value_147 is None:
                                                raise PortableFault(1, None)
                                            value_148 = value_147.get()
                                            value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                                            value_150 = local_t2p_l85_d19e62c43f_21
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150.get()
                                            value_152 = (value_151._fields[1].get() if value_151._addressed & (1 << 1) else value_151._fields[1])
                                            value_153 = local_t2p_l85_d19e62c43f_21
                                            if value_153 is None:
                                                raise PortableFault(1, None)
                                            value_154 = value_153.get()
                                            value_155 = (value_154._fields[2].get() if value_154._addressed & (1 << 2) else value_154._fields[2])
                                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5(value_149, value_152, value_155)
                                            local_t2p_l89_8ab40717a2_156 = _roots.bind(_Cell(value_156))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_158 = _roots.keep(local_t2p_l89_8ab40717a2_156)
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
                                value_160 = local_t2p_l84_b80febd6a6_6
                                value_161 = value_160 + 1.0
                                local_t2p_l84_b80febd6a6_6 = value_161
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
                value_162 = local_t2p_l83_8862fa430a_5.get()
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
                value_170 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848(state, value_169)
                _stmt_stack[-1].append(value_170)
                local_t2p_l90_7eadb0def4_170 = value_170
                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l91_73f9084c56_171 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_173 = local_t2p_l91_73f9084c56_171
                            value_174 = local_t2p_l83_8862fa430a_5.get()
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
                                value_181 = local_t2p_l90_7eadb0def4_170
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = local_t2p_l83_8862fa430a_5.get()
                                _stmt_stack[-1].append(value_183)
                                if value_183 is None:
                                    raise PortableFault(1, None)
                                value_184 = value_183.get()
                                _stmt_stack[-1].append(value_184)
                                value_185 = local_t2p_l91_73f9084c56_171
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
                                value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4(state, value_182, value_191)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_193 = local_t2p_l91_73f9084c56_171
                                value_194 = value_193 + 1.0
                                local_t2p_l91_73f9084c56_171 = value_194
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
                value_197 = local_t2p_l83_8862fa430a_5.get()
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = local_t2p_l90_7eadb0def4_170
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(30, [value_198, value_200])
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_196, value_202)
                _stmt_stack[-1].append(value_203)
                local_t2p_l92_887e886a3b_203 = value_203
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_203)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_207 = local_t2p_l92_887e886a3b_203
                    if value_207 is None:
                        raise PortableFault(1, None)
                    value_208 = value_207.get()
                    value_206 = value_208
                except PortableFault as value_209:
                    value_205 = value_209
                    value_206 = None
                if value_205 is not None:
                    raise value_205
                value_206._cell(7).value = "Module"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_210 = local_t2p_l92_887e886a3b_203
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_212)
                value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_212)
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
                value_221 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_211, value_214, value_217, value_218, value_219, value_220)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_224 = local_t2p_l92_887e886a3b_203
                    if value_224 is None:
                        raise PortableFault(1, None)
                    value_225 = value_224.get()
                    value_223 = value_225
                except PortableFault as value_226:
                    value_222 = value_226
                    value_223 = None
                if value_222 is not None:
                    raise value_222
                value_223._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_227 = local_t2p_l92_887e886a3b_203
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

_linked_fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac = False
def fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1):
    "Generated function: fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac"
    global _linked_fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l114_c1b047f1d0_1.get()
                        if value_8:
                            value_10 = local_t2p_l113_2af19f2002_0.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            value_13 = value_12 + " is not defined"
                            value_14 = "" + value_13
                            value_9 = value_14
                        else:
                            value_15 = local_t2p_l113_2af19f2002_0.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            value_18 = value_17 + "' before initialization"
                            value_19 = "Cannot access '" + value_18
                            value_9 = value_19
                        value_20 = _Cell(value_9)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126(state, value_20)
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
                value_22 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.invoke()
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_jsLiteralPrototype_21231__c481a8ae13(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsLiteralPrototype_21231__c481a8ae13"
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l116_1b5eaeac14_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 7
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l116_1b5eaeac14_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = value_11.tag
                        value_13 = value_12 == 1
                        value_10 = value_13
                    value_6 = value_10
                if value_6:
                    try:
                        value_14 = None
                        try:
                            value_16 = local_t2p_l115_7d3eede67d_0.get()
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
                        value_20 = local_t2p_l116_1b5eaeac14_1.get()
                        if value_14 is not None:
                            raise value_14
                        value_15._cell(0).value = value_20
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

_linked_fn_t2p_rt_core_ts_jsDeferredProperty_22970__d6511f7aa2 = False
def fn_t2p_rt_core_ts_jsDeferredProperty_22970__d6511f7aa2(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDeferredProperty_22970__d6511f7aa2"
    global _linked_fn_t2p_rt_core_ts_jsDeferredProperty_22970__d6511f7aa2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDeferredProperty_22970__d6511f7aa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDeferredProperty_22970__d6511f7aa2 = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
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
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                local_t2p_l136_ae846fa7aa_9 = value_9
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l132_5f21fb8a24_1.get()
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        state._heap.poll()
                        value_19 = local_t2p_l136_ae846fa7aa_9
                        value_20 = local_t2p_l136_ae846fa7aa_9
                        value_21 = local_t2p_l136_ae846fa7aa_9
                        value_22 = local_t2p_l134_a802cd0be7_3.get()
                        value_23 = local_t2p_l135_096085a258_4.get()
                        value_24 = local_t2p_l134_a802cd0be7_3.get()
                        value_25 = not (value_24)
                        value_26 = local_t2p_l133_93c8fd8dd5_2.get()
                        value_27 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_18, value_19, value_20, value_21, value_22, value_23, value_25, True, value_26))
                        local_t2p_l137_81d478ef98_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l137_81d478ef98_27)
                    value_30 = value_29
                value_31 = value_15.capacity
                try:
                    value_15.cells.append(_Cell(value_30))
                    value_32 = len(value_15.cells)
                    value_15.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_15.capacity != value_31:
                        value_15.owner = object()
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

_linked_fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff = False
def fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff(state, local_t2p_l173_06567c6827_0, local_t2p_l174_40543aba3e_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff"
    global _linked_fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_scanOwnKey_27013____745a4234ff = True
    with state._heap.frame(state, (local_t2p_l173_06567c6827_0, local_t2p_l174_40543aba3e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l173_06567c6827_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                local_t2p_l175_9a4619eb6b_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l175_9a4619eb6b_5.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                local_t2p_l176_e12fe5541c_11 = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l176_e12fe5541c_11
                value_14 = value_13 == 0.0
                if value_14:
                    try:
                        value_15 = -(1.0)
                        return value_15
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
                value_16 = local_t2p_l176_e12fe5541c_11
                value_17 = value_16 >= 8.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l173_06567c6827_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l174_40543aba3e_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_indexedOwnKey_25593____c2fb4555ba(state, value_19, value_21)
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
            with _roots.heap.statement_context:
                value_23 = local_t2p_l174_40543aba3e_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = value_23.tag
                value_25 = value_24 == 4
                if value_25:
                    try:
                        value_26 = local_t2p_l174_40543aba3e_1.get()
                        if value_26.tag != 4:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        local_t2p_l177_6943ff4e80_27 = value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l178_3fae759af4_28 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_30 = local_t2p_l178_3fae759af4_28
                                    value_31 = local_t2p_l176_e12fe5541c_11
                                    value_32 = value_30 < value_31
                                    value_33 = value_32
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_33:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l175_9a4619eb6b_5.get()
                                            if value_34 is None:
                                                raise PortableFault(1, None)
                                            value_35 = value_34.get()
                                            value_36 = local_t2p_l178_3fae759af4_28
                                            value_37 = value_36
                                            if math.isnan(value_37):
                                                value_37 = 0
                                            elif math.isinf(value_37):
                                                value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                            else:
                                                value_37 = int(value_37)
                                            value_38 = int(value_37) & ((1 << 64) - 1)
                                            if value_38 < 0 or value_38 >= len(value_35.cells):
                                                raise PortableFault(1, None)
                                            value_39 = value_35.cells[value_38].get()
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                            local_t2p_l179_3f91bb9e57_41 = value_41
                                            _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_41)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_43 = local_t2p_l179_3f91bb9e57_41
                                            value_44 = value_43.tag
                                            value_45 = value_44 == 4
                                            value_46 = value_45
                                            if value_45:
                                                value_47 = local_t2p_l179_3f91bb9e57_41
                                                if value_47.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47._read(0)
                                                value_49 = local_t2p_l177_6943ff4e80_27
                                                value_50 = value_48 == value_49
                                                value_46 = value_50
                                            if value_46:
                                                def value_51():
                                                    nonlocal local_t2p_l176_e12fe5541c_11, local_t2p_l177_6943ff4e80_27, local_t2p_l178_3fae759af4_28
                                                    with _roots.heap.statement_context:
                                                        value_52 = local_t2p_l178_3fae759af4_28
                                                        return (value_52,)
                                                _forwarded = value_51()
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
                                        value_53 = local_t2p_l178_3fae759af4_28
                                        value_54 = value_53 + 1.0
                                        local_t2p_l178_3fae759af4_28 = value_54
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
                        value_55 = local_t2p_l174_40543aba3e_1.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = value_55.tag
                        value_57 = value_56 == 6
                        if value_57:
                            with _roots.heap.scope_context:
                                try:
                                    value_58 = local_t2p_l174_40543aba3e_1.get()
                                    if value_58.tag != 6:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    local_t2p_l180_1b5db7117d_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l181_d33c509333_60 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_62 = local_t2p_l181_d33c509333_60
                                                value_63 = local_t2p_l176_e12fe5541c_11
                                                value_64 = value_62 < value_63
                                                value_65 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_65:
                                                break
                                            try:
                                                def value_66():
                                                    nonlocal local_t2p_l176_e12fe5541c_11, local_t2p_l181_d33c509333_60
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_67 = local_t2p_l175_9a4619eb6b_5.get()
                                                            if value_67 is None:
                                                                raise PortableFault(1, None)
                                                            value_68 = value_67.get()
                                                            value_69 = local_t2p_l181_d33c509333_60
                                                            value_70 = value_69
                                                            if math.isnan(value_70):
                                                                value_70 = 0
                                                            elif math.isinf(value_70):
                                                                value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                                            else:
                                                                value_70 = int(value_70)
                                                            value_71 = int(value_70) & ((1 << 64) - 1)
                                                            if value_71 < 0 or value_71 >= len(value_68.cells):
                                                                raise PortableFault(1, None)
                                                            value_72 = value_68.cells[value_71].get()
                                                            if value_72 is None:
                                                                raise PortableFault(1, None)
                                                            value_73 = value_72.get()
                                                            value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                                            local_t2p_l182_cadb927072_74 = value_74
                                                            _roots.scopes[-1].append(local_t2p_l182_cadb927072_74)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_76 = local_t2p_l182_cadb927072_74
                                                            value_77 = value_76.tag
                                                            value_78 = value_77 == 6
                                                            value_79 = value_78
                                                            if value_78:
                                                                value_80 = local_t2p_l182_cadb927072_74
                                                                if value_80.tag != 6:
                                                                    raise PortableFault(1, None)
                                                                value_81 = value_80._read(0)
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = local_t2p_l180_1b5db7117d_59.get()
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = _reference_identity(value_81) == _reference_identity(value_82)
                                                                value_79 = value_83
                                                            if value_79:
                                                                with _roots.heap.statement_context:
                                                                    value_84 = local_t2p_l181_d33c509333_60
                                                                    return (value_84,)
                                                            else:
                                                                pass
                                                _forwarded = value_66()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_85():
                                                    nonlocal local_t2p_l176_e12fe5541c_11, local_t2p_l181_d33c509333_60
                                                    try:
                                                        value_86 = local_t2p_l181_d33c509333_60
                                                        value_87 = value_86 + 1.0
                                                        local_t2p_l181_d33c509333_60 = value_87
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_85()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        else:
                            pass
            try:
                value_88 = -(1.0)
                return value_88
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

_linked_fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b = False
def fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b"
    global _linked_fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b = True
    with state._heap.frame(state, (local_t2p_l269_2fffba3d24_0, local_t2p_l270_e75ef8568a_1, local_t2p_l271_bf8de92c10_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l269_2fffba3d24_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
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
                value_7 = local_t2p_l269_2fffba3d24_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l270_e75ef8568a_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l271_bf8de92c10_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_9, value_11, value_13, value_14, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_jsTypedElementSize_53078__7a53f9ecd9(state, local_t2p_l361_5f6d7b4964_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsTypedElementSize_53078__7a53f9ecd9"
    with state._heap.frame(state, (local_t2p_l361_5f6d7b4964_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l361_5f6d7b4964_0.get()
                value_3 = value_2 == 0.0
                if value_3:
                    value_4 = 1.0
                else:
                    value_5 = local_t2p_l361_5f6d7b4964_0.get()
                    value_6 = value_5 == 3.0
                    if value_6:
                        value_7 = 8.0
                    else:
                        value_7 = 4.0
                    value_4 = value_7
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

_linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__b165204600 = False
def fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__b165204600(state, local_t2p_l511_fda375da5f_0, local_t2p_l512_06d1e42187_1, local_t2p_l513_e75f8ec5d5_2):
    "Generated function: fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__b165204600"
    global _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__b165204600, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__b165204600:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSourceFunctionWithSelf__b165204600 = True
    with state._heap.frame(state, (local_t2p_l511_fda375da5f_0, local_t2p_l512_06d1e42187_1, local_t2p_l513_e75f8ec5d5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l511_fda375da5f_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l512_06d1e42187_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_8()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_5, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l514_a1b60fd3d9_11 = value_11
                _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l514_a1b60fd3d9_11
                value_14 = value_13.tag
                value_15 = value_14 == 7
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = None
                        try:
                            value_18 = local_t2p_l514_a1b60fd3d9_11
                            if value_18.tag != 7:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_17 = value_20
                        except PortableFault as value_21:
                            value_16 = value_21
                            value_17 = None
                        value_22 = local_t2p_l511_fda375da5f_0.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l513_e75f8ec5d5_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l514_a1b60fd3d9_11
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        def value_28(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_69476____b6d1355a2f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_29 = capture0.get()
                                value_30 = value_29.clone() if value_29 is not None else None
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                                value_34 = _Cell(value_33)
                                return value_28(value_31, value_34)
                            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_69476____b6d1355a2f, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_static_fn_69476____b6d1355a2f), (state, capture0, capture1,))
                        value_35 = _roots.keep(value_28(value_25, value_27))
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(4, [value_23, value_36])
                        _stmt_stack[-1].append(value_37)
                        if value_16 is not None:
                            raise value_16
                        value_17._cell(5).value = _storage._store_1ace6f09ebc9cd(value_17._cell(5).value, value_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = local_t2p_l514_a1b60fd3d9_11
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

_linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86077___24aed0e709 = False
def fn_t2p_rt_core_ts_jsDerivedClassNew_86077___24aed0e709(state, local_t2p_l662_a458eb8ed8_0, local_t2p_l663_97fcd78a94_1, local_t2p_l664_0e5f0726fa_2):
    "Generated function: fn_t2p_rt_core_ts_jsDerivedClassNew_86077___24aed0e709"
    global _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86077___24aed0e709, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86077___24aed0e709:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_86077___24aed0e709 = True
    with state._heap.frame(state, (local_t2p_l662_a458eb8ed8_0, local_t2p_l663_97fcd78a94_1, local_t2p_l664_0e5f0726fa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l662_a458eb8ed8_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l663_97fcd78a94_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l664_0e5f0726fa_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_8d0564f393(state, value_5, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22 = False
def fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, local_t2p_l686_92366ffb5a_0, local_t2p_l687_bc56bf406b_1, local_t2p_l688_493fa9e565_2):
    "Generated function: fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22"
    global _linked_fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22 = True
    with state._heap.frame(state, (local_t2p_l686_92366ffb5a_0, local_t2p_l687_bc56bf406b_1, local_t2p_l688_493fa9e565_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l686_92366ffb5a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l686_92366ffb5a_0.get()
                            if value_7.tag != 7:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                            value_11 = _storage._copy_1ace6f09ebc9cd(value_10, False)
                            local_t2p_l689_b1b645e8d3_11 = _roots.bind(_Cell(value_11))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                            value_15 = value_14 == 1
                            value_16 = value_15
                            if value_15:
                                value_17 = local_t2p_l689_b1b645e8d3_11.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17.tag != 1:
                                    raise PortableFault(1, None)
                                value_18 = value_17.cells[0].get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                                value_16 = value_20
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l686_92366ffb5a_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = local_t2p_l687_bc56bf406b_1.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyCall_250707____26029b7ea1(state, value_22, value_24, value_26)
                                    _stmt_stack[-1].append(value_27)
                                    raise _Return(value_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _storage._read_tag_1ace6f09ebc9cd(value_28, _roots.operands[-1])
                            value_30 = value_29 == 4
                            if value_30:
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31.tag != 4:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.cells[1].get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l687_bc56bf406b_1.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_34)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_32.invoke(value_33, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    raise _Return(value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_36 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _storage._read_tag_1ace6f09ebc9cd(value_36, _roots.operands[-1])
                            value_38 = value_37 == 5
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    value_39 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_41 = local_t2p_l686_92366ffb5a_0.get()
                                            value_42 = local_t2p_l689_b1b645e8d3_11.get()
                                            if value_42.tag != 5:
                                                raise PortableFault(1, None)
                                            value_43 = value_42.cells[0].get()
                                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105000____bffe435ad8(value_41, value_43, False)
                                            local_t2p_l690_e5fb00f723_44 = _roots.bind(_Cell(value_44))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_46 = _roots.keep(local_t2p_l690_e5fb00f723_44)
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
                                with _roots.heap.statement_context:
                                    value_50 = None
                                    try:
                                        try:
                                            def value_52():
                                                with _roots.heap.statement_context:
                                                    value_53 = local_t2p_l689_b1b645e8d3_11.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    if value_53.tag != 5:
                                                        raise PortableFault(1, None)
                                                    value_54 = value_53.cells[1].get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l686_92366ffb5a_0.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_56)
                                                    state._heap.poll()
                                                    value_57 = local_t2p_l687_bc56bf406b_1.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l688_493fa9e565_2.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_54.invoke(value_55, value_56, value_57, value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    raise _Return(value_59)
                                            value_52()
                                        except _Thrown as value_51:
                                            raise
                                    except BaseException as value_51:
                                        value_50 = value_51
                                    if not isinstance(value_50, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_50):
                                                def value_60():
                                                    with _roots.heap.statement_context:
                                                        value_61 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = len(value_62.cells)
                                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                                        value_65 = value_64 > 0
                                                        if value_65:
                                                            with _roots.heap.statement_context:
                                                                value_66 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                                                _stmt_stack[-1].append(value_67)
                                                                if value_67 is None:
                                                                    raise PortableFault(1, None)
                                                                value_68 = value_67.get()
                                                                _stmt_stack[-1].append(value_68)
                                                                value_69 = len(value_68.cells)
                                                                value_70 = int(value_69) & ((1 << 64) - 1)
                                                                value_71 = value_70 - 1
                                                                value_72 = int(value_71) & ((1 << 64) - 1)
                                                                if value_66 is None:
                                                                    raise PortableFault(1, None)
                                                                value_73 = value_66.get()
                                                                _stmt_stack[-1].append(value_73)
                                                                if value_72 < 0 or value_72 > len(value_73.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_74 in value_73.cells[value_72:]:
                                                                    value_74.clear()
                                                                del value_73.cells[value_72:]
                                                        else:
                                                            pass
                                                value_60()
                                        except BaseException as value_51:
                                            value_50 = value_51
                                    if value_50 is not None:
                                        raise value_50
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_75 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _storage._read_tag_1ace6f09ebc9cd(value_75, _roots.operands[-1])
                            value_77 = value_76 == 6
                            if value_77:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_78)
                                    if value_78.tag != 6:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.cells[0].get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_81)
                                    if value_81.tag != 6:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.cells[1].get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_84)
                                    if value_84.tag != 6:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.cells[2].get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_boundArguments_232043____438d69743d(state, value_86, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_80, value_83, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    raise _Return(value_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _storage._read_tag_1ace6f09ebc9cd(value_92, _roots.operands[-1])
                            value_94 = value_93 == 7
                            if value_94:
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_95)
                                    if value_95.tag != 7:
                                        raise PortableFault(1, None)
                                    value_96 = value_95.cells[1].get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l687_bc56bf406b_1.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_98)
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_96.invoke(value_97, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    raise _Return(value_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_100 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _storage._read_tag_1ace6f09ebc9cd(value_100, _roots.operands[-1])
                            value_102 = value_101 == 8
                            if value_102:
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_103)
                                    if value_103.tag != 8:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.cells[0].get()
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l686_92366ffb5a_0.get()
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9(state, value_105, value_107, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    raise _Return(value_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_111 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = _storage._read_tag_1ace6f09ebc9cd(value_111, _roots.operands[-1])
                            value_113 = value_112 == 9
                            if value_113:
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_114)
                                    if value_114.tag != 9:
                                        raise PortableFault(1, None)
                                    value_115 = value_114.cells[1].get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l687_bc56bf406b_1.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_117)
                                    if value_115 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_115.invoke(value_116, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    raise _Return(value_118)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_119 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = _storage._read_tag_1ace6f09ebc9cd(value_119, _roots.operands[-1])
                            value_121 = value_120 == 10
                            if value_121:
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_122)
                                    if value_122.tag != 10:
                                        raise PortableFault(1, None)
                                    value_123 = value_122.cells[1].get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l687_bc56bf406b_1.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l688_493fa9e565_2.get()
                                    _stmt_stack[-1].append(value_125)
                                    if value_123 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_123.invoke(value_124, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    raise _Return(value_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_127 = local_t2p_l689_b1b645e8d3_11.get()
                            _stmt_stack[-1].append(value_127)
                            value_128 = _storage._read_tag_1ace6f09ebc9cd(value_127, _roots.operands[-1])
                            value_129 = value_128 == 11
                            if value_129:
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l686_92366ffb5a_0.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _storage._equal_e18b50ad06c684(value_130, value_131)
                                    value_133 = value_132
                                    if not value_132:
                                        value_134 = local_t2p_l686_92366ffb5a_0.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _storage._equal_e18b50ad06c684(value_134, value_135)
                                        value_133 = value_136
                                    value_137 = value_133
                                    if not value_133:
                                        value_138 = local_t2p_l686_92366ffb5a_0.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5.get()
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _storage._equal_e18b50ad06c684(value_138, value_139)
                                        value_137 = value_140
                                    value_141 = value_137
                                    if not value_137:
                                        value_142 = local_t2p_l686_92366ffb5a_0.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747.get()
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _storage._equal_e18b50ad06c684(value_142, value_143)
                                        value_141 = value_144
                                    value_145 = value_141
                                    if not value_141:
                                        value_146 = local_t2p_l686_92366ffb5a_0.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _storage._equal_e18b50ad06c684(value_146, value_147)
                                        value_145 = value_148
                                    if value_145:
                                        def value_149():
                                            _stmt_stack.append([])
                                            try:
                                                value_150 = local_t2p_l686_92366ffb5a_0.get()
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = _Cell(value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = local_t2p_l688_493fa9e565_2.get()
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = _Cell(value_152)
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_151, value_153)
                                                _stmt_stack[-1].append(value_154)
                                                raise _Return(value_154)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_149()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l689_b1b645e8d3_11.get()
                                    _stmt_stack[-1].append(value_155)
                                    if value_155.tag != 11:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.cells[0].get()
                                    value_157 = value_156 + " cannot be invoked without 'new'"
                                    value_158 = "Class constructor " + value_157
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_159)
                                    _stmt_stack[-1].append(value_160)
                                    raise _Return(value_160)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                value_161 = local_t2p_l686_92366ffb5a_0.get()
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_162)
                value_164 = value_163 + " is not a function"
                value_165 = "" + value_164
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_166)
                _stmt_stack[-1].append(value_167)
                raise _Return(value_167)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42 = False
def fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42(state, local_t2p_l813_c80be2be52_0, local_t2p_l814_96e50a172b_1):
    "Generated function: fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42"
    global _linked_fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorStackGet_106814____e553ad7e42 = True
    with state._heap.frame(state, (local_t2p_l813_c80be2be52_0, local_t2p_l814_96e50a172b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l813_c80be2be52_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_6)
                        state._heap.poll()
                        raise _Return(value_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_errorStacks_105293____0c4141415e.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l813_c80be2be52_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_t2p_rt_core_ts_absentStack_105361____64a90f4f68.get()
                _stmt_stack[-1].append(value_10)
                if not isinstance(value_7, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                value_11 = _roots.keep(value_7.entries.get(id(value_9)))
                if value_11 is None:
                    value_12 = value_10
                else:
                    value_12 = value_11[1]
                value_13 = _roots.keep(value_12)
                local_t2p_l815_2b5c5f8886_13 = value_13
                _roots.scopes[-1].append(local_t2p_l815_2b5c5f8886_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l815_2b5c5f8886_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17:
                    try:
                        value_18 = None
                        try:
                            value_20 = local_t2p_l815_2b5c5f8886_13
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_19 = value_21
                        except PortableFault as value_22:
                            value_18 = value_22
                            value_19 = None
                        if value_18 is not None:
                            raise value_18
                        value_19._cell(0).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_25 = None
                                    try:
                                        value_27 = local_t2p_l815_2b5c5f8886_13
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_26 = value_28
                                    except PortableFault as value_29:
                                        value_25 = value_29
                                        value_26 = None
                                    value_30 = local_t2p_l813_c80be2be52_0.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l815_2b5c5f8886_13
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_formatSourceStack_106294__4200165052(state, value_31, value_33)
                                    _stmt_stack[-1].append(value_34)
                                    if value_25 is not None:
                                        raise value_25
                                    value_26._cell(1).value = value_34
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = None
                                    try:
                                        value_37 = local_t2p_l815_2b5c5f8886_13
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_36 = value_38
                                    except PortableFault as value_39:
                                        value_35 = value_39
                                        value_36 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_40 = _Vector([], 0)
                                            local_t2p_l816_7a38bb7514_40 = _roots.bind(_Cell(value_40))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_42 = _roots.keep(local_t2p_l816_7a38bb7514_40)
                                        value_43 = value_42
                                    if value_35 is not None:
                                        raise value_35
                                    value_36._cell(3).value = value_43
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = None
                                    try:
                                        value_46 = local_t2p_l815_2b5c5f8886_13
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_49)
                                    state._heap.poll()
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(2).value = value_49
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_24:
                                if value_24.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l817_3c945fe32a_49 = _roots.bind(_Cell(value_24.value))
                                        try:
                                            value_51 = None
                                            try:
                                                value_53 = local_t2p_l815_2b5c5f8886_13
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                value_52 = value_54
                                            except PortableFault as value_55:
                                                value_51 = value_55
                                                value_52 = None
                                            if value_51 is not None:
                                                raise value_51
                                            value_52._cell(0).value = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_56 = local_t2p_l817_3c945fe32a_49.get()
                                            _stmt_stack[-1].append(value_56)
                                            raise _Thrown("_exception_e18b50ad06c684", value_56, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        except BaseException as value_24:
                            value_23 = value_24
                        if not isinstance(value_23, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_23):
                                    pass
                            except BaseException as value_24:
                                value_23 = value_24
                        if value_23 is not None:
                            raise value_23
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l815_2b5c5f8886_13
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                _stmt_stack[-1].append(value_59)
                raise _Return(value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29 = False
def fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29(state):
    "Generated function: fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29"
    global _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29 = True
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
                        value_6 = value_5.invoke("TypeError")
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
                value_7 = state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("TypeError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411.get()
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

_linked_fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd = False
def fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd(state, local_t2p_l886_1e2d09f06c_0):
    "Generated function: fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd"
    global _linked_fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd = True
    with state._heap.frame(state, (local_t2p_l886_1e2d09f06c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l887_cde8f3ad78_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l887_cde8f3ad78_1
                            value_4 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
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
                                value_11 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l887_cde8f3ad78_1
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
                                value_19 = local_t2p_l886_1e2d09f06c_0.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l887_cde8f3ad78_1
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
                                        _roots.operands[0].append(value_28)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_29 = local_t2p_l887_cde8f3ad78_1
                                value_30 = value_29 + 1.0
                                local_t2p_l887_cde8f3ad78_1 = value_30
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
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l886_1e2d09f06c_0.get()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolCreate_118699____761284696e(state, value_31, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l888_2e85d73c00_35 = value_35
                _roots.scopes[-1].append(local_t2p_l888_2e85d73c00_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = state.global_t2p_rt_core_ts_symbolRegistry_115515____8e4a11e63d.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l886_1e2d09f06c_0.get()
                        value_40 = local_t2p_l888_2e85d73c00_35
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11545_4963dfbad3(value_39, value_40)
                        local_t2p_l889_49782b2e23_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l889_49782b2e23_41)
                    value_44 = value_43
                value_45 = value_38.capacity
                try:
                    value_38.cells.append(_Cell(value_44))
                    value_46 = len(value_38.cells)
                    value_38.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                    if value_38.capacity != value_45:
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
            try:
                value_47 = local_t2p_l888_2e85d73c00_35
                _roots.operands[0].append(value_47)
                return value_47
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

_linked_fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35 = False
def fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35(state, local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1):
    "Generated function: fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35"
    global _linked_fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_symbolFor_120293____3efef87d35 = True
    with state._heap.frame(state, (local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l900_89fe1ccc52_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd(state, value_9)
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

_linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293 = False
def fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1):
    "Generated function: fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293"
    global _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293 = True
    with state._heap.frame(state, (local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l942_ac09700e8a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l943_4bfd2f2df0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_requirePropertyBase_35159_d33fb4759a(state, value_4, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l943_4bfd2f2df0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_10)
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

_linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9 = False
def fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9(state, local_t2p_l959_2bb5b029e5_0, local_t2p_l960_822107ecc4_1, local_t2p_l961_2d46d8b4ae_2, local_t2p_l962_0bd80b9ec5_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9"
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9, unit_232313f05355, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_14109cd3e9 = True
    with state._heap.frame(state, (local_t2p_l959_2bb5b029e5_0, local_t2p_l960_822107ecc4_1, local_t2p_l961_2d46d8b4ae_2, local_t2p_l962_0bd80b9ec5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l959_2bb5b029e5_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l959_2bb5b029e5_0.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8.tag != 7:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                        value_13 = value_12 == 11
                        value_14 = value_13
                        if value_13:
                            value_15 = local_t2p_l960_822107ecc4_1.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = value_15.tag
                            value_17 = value_16 == 4
                            value_14 = value_17
                        value_18 = value_14
                        if value_14:
                            value_19 = local_t2p_l960_822107ecc4_1.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19.tag != 4:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            value_21 = value_20 == "prototype"
                            value_18 = value_21
                        if value_18:
                            _stmt_stack.append([])
                            try:
                                value_22 = _Cell("Classes may not have a static property named 'prototype'")
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_22)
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
                        value_24 = local_t2p_l959_2bb5b029e5_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l960_822107ecc4_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_26, value_28)
                        local_t2p_l963_56f6105e34_29 = value_29
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l963_56f6105e34_29
                        value_32 = value_31 >= 0.0
                        value_33 = value_32
                        if value_32:
                            value_34 = local_t2p_l959_2bb5b029e5_0.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34.tag != 7:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l963_56f6105e34_29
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
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = (value_43._fields[7].get() if value_43._addressed & (1 << 7) else value_43._fields[7])
                            value_45 = not (value_44)
                            value_33 = value_45
                        if value_33:
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l960_822107ecc4_1.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_47)
                                value_49 = value_48 + ""
                                value_50 = "Cannot redefine property: " + value_49
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_51)
                                _stmt_stack[-1].append(value_52)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l959_2bb5b029e5_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l960_822107ecc4_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l961_2d46d8b4ae_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l962_0bd80b9ec5_3.get()
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_defineComputedMethod_1295_2a18223c3a(state, value_54, value_56, value_58, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365 = False
def fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365(state):
    "Generated function: fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365"
    global _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsBooleanGlobal_135565____93967f5365 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_booleanGlobalCache_15106__a82e2fe21f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = value_4
                            _stmt_stack[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_5,))
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_8)
                            def value_9():
                                def invoke(argument0, argument1):
                                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_9()
                                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_booleanCall_134246____8709f3e6bc), (state, ))
                            value_10 = _roots.keep(value_9())
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            def value_12():
                                def invoke(argument0, argument1):
                                    return unit_51fda80c043a.fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_12()
                                return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_booleanConstruct_134358___e769639e00), (state, ))
                            value_13 = _roots.keep(value_12())
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("")
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_8, value_11, value_14, value_15])
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = value_18
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l1027_13f322c0dc_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l1027_13f322c0dc_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l1027_13f322c0dc_20
                            if value_22.tag != 7:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_28 = local_t2p_l1027_13f322c0dc_20
                            state.global_t2p_rt_core_ts_booleanGlobalCache_15106__a82e2fe21f.value = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l1027_13f322c0dc_20
                            value_30 = value_29.tag
                            value_31 = value_30 == 7
                            if value_31:
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l1027_13f322c0dc_20
                                    if value_32.tag != 7:
                                        raise PortableFault(1, None)
                                    value_33 = value_32._read(0)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(False)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_34, value_35, value_39, value_40, value_41, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_44 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("constructor")
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l1027_13f322c0dc_20
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(True)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_45, value_46, value_48, value_49, value_50, value_51)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_53 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("toString")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("toString")
                            _stmt_stack[-1].append(value_56)
                            def value_57():
                                def invoke(argument0, argument1):
                                    return unit_ac2a4879f67a.fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_57()
                                return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_booleanToString_135266____520b9fa8a1), (state, ))
                            value_58 = _roots.keep(value_57())
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_56, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_54, value_55, value_61, value_62, value_63, value_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_66 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("valueOf")
                            _stmt_stack[-1].append(value_69)
                            def value_70():
                                def invoke(argument0, argument1):
                                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_70()
                                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe), (state, ))
                            value_71 = _roots.keep(value_70())
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_69, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(False)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(True)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(True)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_67, value_68, value_74, value_75, value_76, value_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_79 = state.global_t2p_rt_core_ts_booleanGlobalCache_15106__a82e2fe21f.get()
                _roots.operands[0].append(value_79)
                return value_79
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

_linked_fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab = False
def fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab(state, local_t2p_l1081_3a73078b19_0, local_t2p_l1082_f5e6d694dc_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab"
    global _linked_fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab, unit_232313f05355, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_bigintCompareText_141696__2f08b471ab = True
    with state._heap.frame(state, (local_t2p_l1081_3a73078b19_0, local_t2p_l1082_f5e6d694dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1081_3a73078b19_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintNegative_139435____d8926017fb(state, value_4)
                local_t2p_l1083_5432959034_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1082_f5e6d694dc_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintNegative_139435____d8926017fb(state, value_8)
                local_t2p_l1084_e30b5e190e_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1083_5432959034_5
                value_12 = local_t2p_l1084_e30b5e190e_9
                value_13 = value_11 != value_12
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1083_5432959034_5
                        if value_14:
                            value_16 = -(1.0)
                            value_15 = value_16
                        else:
                            value_15 = 1.0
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
                value_17 = local_t2p_l1081_3a73078b19_0.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_bigintMagnitude_139179____f71f6101c2(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1082_f5e6d694dc_1.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_bigintMagnitude_139179____f71f6101c2(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_digitTextCompare_141471___314fb64eef(state, value_20, value_24)
                local_t2p_l1085_1218bcd9c5_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1083_5432959034_5
                if value_27:
                    value_29 = local_t2p_l1085_1218bcd9c5_25
                    value_30 = -(value_29)
                    value_28 = value_30
                else:
                    value_31 = local_t2p_l1085_1218bcd9c5_25
                    value_28 = value_31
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

_linked_fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0 = False
def fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1):
    "Generated function: fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0"
    global _linked_fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0, unit_73e301235121, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0 = True
    with state._heap.frame(state, (local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1265_ed8f8ec145_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1265_ed8f8ec145_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6.tag != 5:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, value_8)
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
                        value_10 = local_t2p_l1265_ed8f8ec145_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1266_4b898b4f34_1.get()
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_11, value_13)
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = _roots.keep(value_16(value_15))
                        local_t2p_l1267_d33e6ac9cb_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l1267_d33e6ac9cb_17)
                    value_20 = value_19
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

_linked_fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa = False
def fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa(state, local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1):
    "Generated function: fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa"
    global _linked_fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa = True
    with state._heap.frame(state, (local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1300_e1827f414e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("charAt")
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1302_fa0bc6be84_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1302_fa0bc6be84_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1301_92099740ff_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_12)
                local_t2p_l1303_885e366366_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1303_885e366366_13
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l1303_885e366366_13
                    value_19 = local_t2p_l1302_fa0bc6be84_6
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = len(value_20.cells)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = value_18 >= value_23
                    value_17 = value_24
                if value_17:
                    try:
                        value_25 = ""
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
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
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1302_fa0bc6be84_6
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1303_885e366366_13
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1303_885e366366_13
                value_32 = value_31 + 1.0
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_28, value_30, value_33)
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

_linked_fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636 = False
def fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636(state, local_t2p_l1447_d40dc0db3a_0, local_t2p_l1448_57f6fbc394_1, local_t2p_l1449_bccc8241d6_2, local_t2p_l1450_b5967a632e_3):
    "Generated function: fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636"
    global _linked_fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_replaceUnits_175024____3b3fab4636 = True
    with state._heap.frame(state, (local_t2p_l1447_d40dc0db3a_0, local_t2p_l1448_57f6fbc394_1, local_t2p_l1449_bccc8241d6_2, local_t2p_l1450_b5967a632e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1447_d40dc0db3a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1449_bccc8241d6_2.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_6, value_8)
                local_t2p_l1451_1d76c18c75_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1448_57f6fbc394_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1452_e5cf3b933a_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1452_e5cf3b933a_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_16 = local_t2p_l1451_1d76c18c75_9
                        value_17 = value_16.encode('utf-16-le')
                        def value_18(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_19 = value_18(value_17)
                        local_t2p_l1453_f235627b99_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l1453_f235627b99_19)
                    value_22 = value_21
                local_t2p_l1454_ea662182fb_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l1452_e5cf3b933a_14
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_25)
                        value_27 = value_26.encode('utf-16-le')
                        def value_28(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_29 = _roots.keep(value_28(value_27))
                        local_t2p_l1455_12aa55b642_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l1455_12aa55b642_29)
                    value_32 = value_31
                local_t2p_l1456_c9ca9afa10_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1448_57f6fbc394_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l1457_fed9838c88_37 = value_37
                _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1457_fed9838c88_37
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_40)
                local_t2p_l1458_85e10000f8_41 = value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_43 = _Vector([], 0)
                        local_t2p_l1459_5bea5bb229_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1459_5bea5bb229_43)
                    value_46 = value_45
                local_t2p_l1460_7bb92ece33_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l1458_85e10000f8_41
                value_49 = not (value_48)
                if value_49:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l1457_fed9838c88_37
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_51)
                                value_53 = value_52.encode('utf-16-le')
                                def value_54(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_55 = _roots.keep(value_54(value_53))
                                local_t2p_l1461_aebc4dd60f_55 = _roots.bind(_Cell(value_55))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = _roots.keep(local_t2p_l1461_aebc4dd60f_55)
                            value_58 = value_57
                        local_t2p_l1460_7bb92ece33_46.value = value_58
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = _Vector([], 0)
                        local_t2p_l1462_2b7c72c32e_59 = _roots.bind(_Cell(value_59))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l1462_2b7c72c32e_59)
                    value_62 = value_61
                local_t2p_l1463_1d138152f1_62 = value_62
                _roots.scopes[-1].append(local_t2p_l1463_1d138152f1_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l1456_c9ca9afa10_32.get()
                _stmt_stack[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = len(value_65.cells)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = float(value_67)
                value_69 = value_68 > 0.0
                if value_69:
                    value_71 = local_t2p_l1456_c9ca9afa10_32.get()
                    _stmt_stack[-1].append(value_71)
                    if value_71 is None:
                        raise PortableFault(1, None)
                    value_72 = value_71.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = len(value_72.cells)
                    value_74 = int(value_73) & ((1 << 64) - 1)
                    value_75 = float(value_74)
                    value_70 = value_75
                else:
                    value_70 = 1.0
                local_t2p_l1464_3128207296_75 = value_70
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l1454_ea662182fb_22.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l1456_c9ca9afa10_32.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(0.0)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_78, value_80, value_81)
                local_t2p_l1465_f4a0fcda21_82 = value_82
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_84 = local_t2p_l1465_f4a0fcda21_82
                        value_85 = value_84 >= 0.0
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
                            value_87 = local_t2p_l1463_1d138152f1_62
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l1465_f4a0fcda21_82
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
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l1450_b5967a632e_3.get()
                            value_93 = not (value_92)
                            if value_93:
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
                        _stmt_stack.append([])
                        try:
                            value_94 = local_t2p_l1454_ea662182fb_22.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l1456_c9ca9afa10_32.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = local_t2p_l1465_f4a0fcda21_82
                            value_99 = local_t2p_l1464_3128207296_75
                            value_100 = value_98 + value_99
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_95, value_97, value_101)
                            local_t2p_l1465_f4a0fcda21_82 = value_102
                        except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l1463_1d138152f1_62
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103.get()
                _stmt_stack[-1].append(value_104)
                value_105 = len(value_104.cells)
                value_106 = int(value_105) & ((1 << 64) - 1)
                value_107 = float(value_106)
                value_108 = value_107 == 0.0
                if value_108:
                    try:
                        value_109 = local_t2p_l1451_1d76c18c75_9
                        value_110 = value_109
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        _roots.operands[0].append(value_111)
                        return value_111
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
                        value_112 = _Vector([], 0)
                        local_t2p_l1466_d158c475a8_112 = _roots.bind(_Cell(value_112))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = _roots.keep(local_t2p_l1466_d158c475a8_112)
                    value_115 = value_114
                local_t2p_l1467_43e691ddd3_115 = _roots.bind(_Cell(value_115))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1468_99361554e0_116 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1469_c888454b4f_117 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_119 = local_t2p_l1469_c888454b4f_117
                            value_120 = local_t2p_l1463_1d138152f1_62
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            value_122 = len(value_121.cells)
                            value_123 = int(value_122) & ((1 << 64) - 1)
                            value_124 = float(value_123)
                            value_125 = value_119 < value_124
                            value_126 = value_125
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_126:
                            break
                        try:
                            try:
                                value_127 = local_t2p_l1463_1d138152f1_62
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                value_129 = local_t2p_l1469_c888454b4f_117
                                value_130 = value_129
                                if math.isnan(value_130):
                                    value_130 = 0
                                elif math.isinf(value_130):
                                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                                else:
                                    value_130 = int(value_130)
                                value_131 = int(value_130) & ((1 << 64) - 1)
                                if value_131 < 0 or value_131 >= len(value_128.cells):
                                    raise PortableFault(1, None)
                                value_132 = value_128.cells[value_131].get()
                                local_t2p_l1470_f9526dd42e_132 = value_132
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    value_134 = local_t2p_l1468_99361554e0_116
                                    local_t2p_l1471_c1b24d0379_134 = value_134
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_136 = local_t2p_l1471_c1b24d0379_134
                                            value_137 = local_t2p_l1470_f9526dd42e_132
                                            value_138 = value_136 < value_137
                                            value_139 = value_138
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_139:
                                            break
                                        try:
                                            def value_140():
                                                nonlocal local_t2p_l1451_1d76c18c75_9, local_t2p_l1458_85e10000f8_41, local_t2p_l1464_3128207296_75, local_t2p_l1465_f4a0fcda21_82, local_t2p_l1468_99361554e0_116, local_t2p_l1469_c888454b4f_117, local_t2p_l1470_f9526dd42e_132, local_t2p_l1471_c1b24d0379_134
                                                with _roots.heap.statement_context:
                                                    value_141 = local_t2p_l1467_43e691ddd3_115.get()
                                                    _stmt_stack[-1].append(value_141)
                                                    if value_141 is None:
                                                        raise PortableFault(1, None)
                                                    value_142 = value_141.get()
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = local_t2p_l1454_ea662182fb_22.get()
                                                    _stmt_stack[-1].append(value_143)
                                                    if value_143 is None:
                                                        raise PortableFault(1, None)
                                                    value_144 = value_143.get()
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = local_t2p_l1471_c1b24d0379_134
                                                    value_146 = value_145
                                                    if math.isnan(value_146):
                                                        value_146 = 0
                                                    elif math.isinf(value_146):
                                                        value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                                    else:
                                                        value_146 = int(value_146)
                                                    value_147 = int(value_146) & ((1 << 64) - 1)
                                                    if value_147 < 0 or value_147 >= len(value_144.cells):
                                                        raise PortableFault(1, None)
                                                    value_148 = value_144.cells[value_147].get()
                                                    value_149 = value_142.capacity
                                                    try:
                                                        value_142.cells.append(_Cell(value_148))
                                                        value_150 = len(value_142.cells)
                                                        value_142.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                                        if value_142.capacity != value_149:
                                                            value_142.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_140()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_151():
                                                nonlocal local_t2p_l1451_1d76c18c75_9, local_t2p_l1458_85e10000f8_41, local_t2p_l1464_3128207296_75, local_t2p_l1465_f4a0fcda21_82, local_t2p_l1468_99361554e0_116, local_t2p_l1469_c888454b4f_117, local_t2p_l1470_f9526dd42e_132, local_t2p_l1471_c1b24d0379_134
                                                try:
                                                    value_152 = local_t2p_l1471_c1b24d0379_134
                                                    value_153 = value_152 + 1.0
                                                    local_t2p_l1471_c1b24d0379_134 = value_153
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_151()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_154 = local_t2p_l1458_85e10000f8_41
                                if value_154:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_155 = local_t2p_l1457_fed9838c88_37
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_157)
                                            value_158 = _Cell(value_157)
                                            _stmt_stack[-1].append(value_158)
                                            def value_159():
                                                nonlocal local_t2p_l1451_1d76c18c75_9, local_t2p_l1458_85e10000f8_41, local_t2p_l1464_3128207296_75, local_t2p_l1465_f4a0fcda21_82, local_t2p_l1468_99361554e0_116, local_t2p_l1469_c888454b4f_117, local_t2p_l1470_f9526dd42e_132
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_160 = local_t2p_l1456_c9ca9afa10_32.get()
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = _Cell(value_160)
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = local_t2p_l1456_c9ca9afa10_32.get()
                                                        _stmt_stack[-1].append(value_163)
                                                        if value_163 is None:
                                                            raise PortableFault(1, None)
                                                        value_164 = value_163.get()
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = len(value_164.cells)
                                                        value_166 = int(value_165) & ((1 << 64) - 1)
                                                        value_167 = float(value_166)
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_161, value_162, value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = _Cell(value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = local_t2p_l1470_f9526dd42e_132
                                                        value_172 = value_171
                                                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_172,))
                                                        _stmt_stack[-1].append(value_173)
                                                        state._heap.poll()
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = local_t2p_l1451_1d76c18c75_9
                                                        value_176 = value_175
                                                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _roots.keep(_Vector([value_170, value_174, value_178], 3))
                                                        local_t2p_l1472_3e9a4efca9_179 = _roots.bind(_Cell(value_179))
                                                    value_181 = _roots.keep(local_t2p_l1472_3e9a4efca9_179)
                                                    value_182 = value_181
                                                return value_182
                                            value_183 = _roots.keep(value_159())
                                            value_184 = _Cell(value_183)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_156, value_158, value_184)
                                            _stmt_stack[-1].append(value_185)
                                            local_t2p_l1473_33b15d7068_185 = _roots.bind(_Cell(value_185))
                                        with _roots.heap.statement_context:
                                            def value_187():
                                                nonlocal local_t2p_l1451_1d76c18c75_9, local_t2p_l1458_85e10000f8_41, local_t2p_l1464_3128207296_75, local_t2p_l1465_f4a0fcda21_82, local_t2p_l1468_99361554e0_116, local_t2p_l1469_c888454b4f_117, local_t2p_l1470_f9526dd42e_132
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_188 = local_t2p_l1473_33b15d7068_185.get()
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_189)
                                                        value_191 = value_190.encode('utf-16-le')
                                                        def value_192(raw):
                                                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                        value_193 = _roots.keep(value_192(value_191))
                                                        local_t2p_l1474_7692a397d6_193 = _roots.bind(_Cell(value_193))
                                                    value_195 = _roots.keep(local_t2p_l1474_7692a397d6_193)
                                                    value_196 = value_195
                                                return value_196
                                            value_197 = _roots.keep(value_187())
                                            local_t2p_l1475_3ec11760ae_197 = _roots.bind(_Cell(value_197))
                                        with _roots.heap.statement_context:
                                            def value_199():
                                                nonlocal local_t2p_l1451_1d76c18c75_9, local_t2p_l1458_85e10000f8_41, local_t2p_l1464_3128207296_75, local_t2p_l1465_f4a0fcda21_82, local_t2p_l1468_99361554e0_116, local_t2p_l1469_c888454b4f_117, local_t2p_l1470_f9526dd42e_132
                                                try:
                                                    local_t2p_l1476_18da7eec56_199 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_201 = local_t2p_l1476_18da7eec56_199
                                                            value_202 = local_t2p_l1475_3ec11760ae_197.get()
                                                            if value_202 is None:
                                                                raise PortableFault(1, None)
                                                            value_203 = value_202.get()
                                                            value_204 = len(value_203.cells)
                                                            value_205 = int(value_204) & ((1 << 64) - 1)
                                                            value_206 = float(value_205)
                                                            value_207 = value_201 < value_206
                                                            value_208 = value_207
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_208:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_209 = local_t2p_l1467_43e691ddd3_115.get()
                                                                _stmt_stack[-1].append(value_209)
                                                                if value_209 is None:
                                                                    raise PortableFault(1, None)
                                                                value_210 = value_209.get()
                                                                _stmt_stack[-1].append(value_210)
                                                                value_211 = local_t2p_l1475_3ec11760ae_197.get()
                                                                _stmt_stack[-1].append(value_211)
                                                                if value_211 is None:
                                                                    raise PortableFault(1, None)
                                                                value_212 = value_211.get()
                                                                _stmt_stack[-1].append(value_212)
                                                                value_213 = local_t2p_l1476_18da7eec56_199
                                                                value_214 = value_213
                                                                if math.isnan(value_214):
                                                                    value_214 = 0
                                                                elif math.isinf(value_214):
                                                                    value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                                                                else:
                                                                    value_214 = int(value_214)
                                                                value_215 = int(value_214) & ((1 << 64) - 1)
                                                                if value_215 < 0 or value_215 >= len(value_212.cells):
                                                                    raise PortableFault(1, None)
                                                                value_216 = value_212.cells[value_215].get()
                                                                value_217 = value_210.capacity
                                                                try:
                                                                    value_210.cells.append(_Cell(value_216))
                                                                    value_218 = len(value_210.cells)
                                                                    value_210.capacity = value_217 if value_218 <= value_217 else max(value_218, max(1, value_217 * 2))
                                                                    if value_210.capacity != value_217:
                                                                        value_210.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_219 = local_t2p_l1476_18da7eec56_199
                                                                value_220 = value_219 + 1.0
                                                                local_t2p_l1476_18da7eec56_199 = value_220
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_199()
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_221 = local_t2p_l1456_c9ca9afa10_32.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = local_t2p_l1454_ea662182fb_22.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = local_t2p_l1470_f9526dd42e_132
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = local_t2p_l1460_7bb92ece33_46.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = local_t2p_l1467_43e691ddd3_115.get()
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = unit_51fda80c043a.fn_t2p_rt_core_ts_substitution_174199____1810645909(state, value_222, value_224, value_226, value_228, value_230)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            try:
                                value_232 = local_t2p_l1470_f9526dd42e_132
                                value_233 = local_t2p_l1456_c9ca9afa10_32.get()
                                if value_233 is None:
                                    raise PortableFault(1, None)
                                value_234 = value_233.get()
                                value_235 = len(value_234.cells)
                                value_236 = int(value_235) & ((1 << 64) - 1)
                                value_237 = float(value_236)
                                value_238 = value_232 + value_237
                                local_t2p_l1468_99361554e0_116 = value_238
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
                                value_239 = local_t2p_l1469_c888454b4f_117
                                value_240 = value_239 + 1.0
                                local_t2p_l1469_c888454b4f_117 = value_240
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
                    value_241 = local_t2p_l1468_99361554e0_116
                    local_t2p_l1477_e6f7eae089_241 = value_241
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_243 = local_t2p_l1477_e6f7eae089_241
                            value_244 = local_t2p_l1454_ea662182fb_22.get()
                            if value_244 is None:
                                raise PortableFault(1, None)
                            value_245 = value_244.get()
                            value_246 = len(value_245.cells)
                            value_247 = int(value_246) & ((1 << 64) - 1)
                            value_248 = float(value_247)
                            value_249 = value_243 < value_248
                            value_250 = value_249
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_250:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_251 = local_t2p_l1467_43e691ddd3_115.get()
                                _stmt_stack[-1].append(value_251)
                                if value_251 is None:
                                    raise PortableFault(1, None)
                                value_252 = value_251.get()
                                _stmt_stack[-1].append(value_252)
                                value_253 = local_t2p_l1454_ea662182fb_22.get()
                                _stmt_stack[-1].append(value_253)
                                if value_253 is None:
                                    raise PortableFault(1, None)
                                value_254 = value_253.get()
                                _stmt_stack[-1].append(value_254)
                                value_255 = local_t2p_l1477_e6f7eae089_241
                                value_256 = value_255
                                if math.isnan(value_256):
                                    value_256 = 0
                                elif math.isinf(value_256):
                                    value_256 = ((1 << 64) - 1) if value_256 > 0 else 0
                                else:
                                    value_256 = int(value_256)
                                value_257 = int(value_256) & ((1 << 64) - 1)
                                if value_257 < 0 or value_257 >= len(value_254.cells):
                                    raise PortableFault(1, None)
                                value_258 = value_254.cells[value_257].get()
                                value_259 = value_252.capacity
                                try:
                                    value_252.cells.append(_Cell(value_258))
                                    value_260 = len(value_252.cells)
                                    value_252.capacity = value_259 if value_260 <= value_259 else max(value_260, max(1, value_259 * 2))
                                    if value_252.capacity != value_259:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_261 = local_t2p_l1477_e6f7eae089_241
                                value_262 = value_261 + 1.0
                                local_t2p_l1477_e6f7eae089_241 = value_262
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
                value_263 = local_t2p_l1467_43e691ddd3_115.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(0.0)
                _stmt_stack[-1].append(value_265)
                value_266 = local_t2p_l1467_43e691ddd3_115.get()
                _stmt_stack[-1].append(value_266)
                if value_266 is None:
                    raise PortableFault(1, None)
                value_267 = value_266.get()
                _stmt_stack[-1].append(value_267)
                value_268 = len(value_267.cells)
                value_269 = int(value_268) & ((1 << 64) - 1)
                value_270 = float(value_269)
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_264, value_265, value_271)
                _stmt_stack[-1].append(value_272)
                _roots.operands[0].append(value_272)
                return value_272
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61 = False
def fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61(state, local_t2p_l1509_b53483743d_0, local_t2p_l1510_6138a3bfe8_1):
    "Generated function: fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61"
    global _linked_fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringMatchAll_178258____68941fce61 = True
    with state._heap.frame(state, (local_t2p_l1509_b53483743d_0, local_t2p_l1510_6138a3bfe8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1509_b53483743d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1510_6138a3bfe8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1511_ccf4a2c3c8_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1511_ccf4a2c3c8_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1511_ccf4a2c3c8_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIsRegExp_163490____a504d5862b(state, value_12)
                if value_13:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1511_ccf4a2c3c8_9
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("flags")
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_18)
                            _stmt_stack[-1].append(value_19)
                            local_t2p_l1512_9bdb08a4b7_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l1512_9bdb08a4b7_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_21 = local_t2p_l1512_9bdb08a4b7_19
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_22)
                                    value_24 = value_23.encode('utf-16-le')
                                    def value_25(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_26 = _roots.keep(value_25(value_24))
                                    local_t2p_l1513_dfad8940a9_26 = _roots.bind(_Cell(value_26))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_28 = _roots.keep(local_t2p_l1513_dfad8940a9_26)
                                value_29 = value_28
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = _Cell(103.0)
                                    value_32 = _Vector([value_31], 1)
                                    local_t2p_l1514_fb6db232c5_32 = _roots.bind(_Cell(value_32))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l1514_fb6db232c5_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(0.0)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, value_30, value_36, value_37)
                            value_39 = value_38 < 0.0
                            if value_39:
                                _stmt_stack.append([])
                                try:
                                    value_40 = _Cell("String.prototype.matchAll called with a non-global RegExp argument")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_40)
                                    _stmt_stack[-1].append(value_41)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l1511_ccf4a2c3c8_9
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("matchAll")
                _stmt_stack[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l1515_03dadc0f6a_45 = value_45
                _roots.scopes[-1].append(local_t2p_l1515_03dadc0f6a_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l1515_03dadc0f6a_45
                value_48 = value_47.tag
                value_49 = value_48 != 0
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l1515_03dadc0f6a_45
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l1511_ccf4a2c3c8_9
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        with _roots.heap.scope_context:
                            try:
                                value_54 = local_t2p_l1509_b53483743d_0.get()
                                value_55 = _Cell(value_54)
                                value_56 = _Vector([value_55], 1)
                                local_t2p_l1516_06f61a9aa2_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l1516_06f61a9aa2_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_51, value_53, value_60)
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
                value_62 = local_t2p_l1509_b53483743d_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                _stmt_stack[-1].append(value_66)
                state._heap.poll()
                local_t2p_l1517_e1e7112b94_66 = value_66
                _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                _stmt_stack[-1].append(value_70)
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_71)
                state._heap.poll()
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l1511_ccf4a2c3c8_9
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = "g"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                        _stmt_stack[-1].append(value_75)
                        state._heap.poll()
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _roots.keep(_Vector([value_73, value_76], 2))
                        local_t2p_l1518_a18278d261_77 = _roots.bind(_Cell(value_77))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l1518_a18278d261_77)
                    value_80 = value_79
                if value_70 is None:
                    raise PortableFault(1, None)
                value_81 = value_70.invoke(value_71, value_80)
                _stmt_stack[-1].append(value_81)
                local_t2p_l1519_3a6d5b8c39_81 = value_81
                _roots.scopes[-1].append(local_t2p_l1519_3a6d5b8c39_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l1519_3a6d5b8c39_81
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("matchAll")
                _stmt_stack[-1].append(value_85)
                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_84, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l1519_3a6d5b8c39_81
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                with _roots.heap.scope_context:
                    try:
                        value_92 = local_t2p_l1517_e1e7112b94_66
                        value_93 = _Cell(value_92)
                        value_94 = _Vector([value_93], 1)
                        local_t2p_l1520_c39725d8eb_94 = _roots.bind(_Cell(value_94))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l1520_c39725d8eb_94)
                    value_97 = value_96
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_89, value_91, value_98)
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

_linked_fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc = False
def fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc(state, local_t2p_l1619_815cffc3c1_0, local_t2p_l1620_77574b5ffb_1):
    "Generated function: fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc"
    global _linked_fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringFromCharCode_191446_7c5f8c4ffc = True
    with state._heap.frame(state, (local_t2p_l1619_815cffc3c1_0, local_t2p_l1620_77574b5ffb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l1621_5eca5aa561_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l1621_5eca5aa561_3)
                    value_6 = value_5
                local_t2p_l1622_fa4d1e5576_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1622_fa4d1e5576_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1623_8aa01d5e3c_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l1623_8aa01d5e3c_7
                            value_10 = local_t2p_l1620_77574b5ffb_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l1622_fa4d1e5576_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l1620_77574b5ffb_1.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l1623_8aa01d5e3c_7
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
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_25)
                                if 65536.0 == 0.0:
                                    value_27 = float('nan')
                                else:
                                    try:
                                        value_27 = math.fmod(value_26, 65536.0)
                                    except ValueError:
                                        value_27 = float('nan')
                                value_28 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_27))
                                    value_29 = len(value_18.cells)
                                    value_18.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                                    if value_18.capacity != value_28:
                                        value_18.owner = object()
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
                                value_30 = local_t2p_l1623_8aa01d5e3c_7
                                value_31 = value_30 + 1.0
                                local_t2p_l1623_8aa01d5e3c_7 = value_31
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
                value_32 = local_t2p_l1622_fa4d1e5576_6
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1622_fa4d1e5576_6
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = len(value_36.cells)
                value_38 = int(value_37) & ((1 << 64) - 1)
                value_39 = float(value_38)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_33, value_34, value_40)
                _stmt_stack[-1].append(value_41)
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

_linked_fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837 = False
def fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837(state, local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1):
    "Generated function: fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837"
    global _linked_fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837 = True
    with state._heap.frame(state, (local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1664_c9faccc141_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l1666_30135c028e_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l1666_30135c028e_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1667_c06ade3d60_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1667_c06ade3d60_14.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_20)
                local_t2p_l1668_37c393edcf_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1668_37c393edcf_21
                value_24 = value_23 < 0.0
                if value_24:
                    try:
                        local_t2p_l1668_37c393edcf_21 = 0.0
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
                value_25 = local_t2p_l1668_37c393edcf_21
                value_26 = value_25 > 9007199254740991.0
                if value_26:
                    try:
                        local_t2p_l1668_37c393edcf_21 = 9007199254740991.0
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
                    local_t2p_l1669_9d7e7266e5_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l1669_9d7e7266e5_26
                            value_29 = local_t2p_l1668_37c393edcf_21
                            value_30 = local_t2p_l1669_9d7e7266e5_26
                            value_31 = value_29 - value_30
                            value_32 = value_31 - 1.0
                            value_33 = value_28 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_35 = local_t2p_l1668_37c393edcf_21
                                            value_36 = local_t2p_l1669_9d7e7266e5_26
                                            value_37 = value_35 - value_36
                                            value_38 = value_37 - 1.0
                                            local_t2p_l1670_d1f716a6cc_38 = value_38
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_40 = local_t2p_l1670_d1f716a6cc_38
                                        value_41 = value_40 == 0.0
                                        if value_41:
                                            value_42 = "0"
                                        else:
                                            value_43 = local_t2p_l1670_d1f716a6cc_38
                                            value_44 = _roots.keep(_t2p_float_text(value_43, 64, "Decimal"))
                                            value_42 = value_44
                                        value_45 = _roots.keep(value_42)
                                    value_46 = "" + value_45
                                    value_47 = value_46
                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                    _stmt_stack[-1].append(value_48)
                                    state._heap.poll()
                                    local_t2p_l1671_6371ac42f6_48 = _roots.bind(_Cell(value_48))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_50 = local_t2p_l1669_9d7e7266e5_26
                                            local_t2p_l1672_81284dc594_50 = value_50
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_52 = local_t2p_l1672_81284dc594_50
                                        value_53 = value_52 == 0.0
                                        if value_53:
                                            value_54 = "0"
                                        else:
                                            value_55 = local_t2p_l1672_81284dc594_50
                                            value_56 = _roots.keep(_t2p_float_text(value_55, 64, "Decimal"))
                                            value_54 = value_56
                                        value_57 = _roots.keep(value_54)
                                    value_58 = "" + value_57
                                    value_59 = value_58
                                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                    _stmt_stack[-1].append(value_60)
                                    state._heap.poll()
                                    local_t2p_l1673_422f307572_60 = _roots.bind(_Cell(value_60))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l1667_c06ade3d60_14.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l1673_422f307572_60.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_63, value_65)
                                    local_t2p_l1674_9f13339adc_66 = value_66
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_68)
                                    state._heap.poll()
                                    local_t2p_l1675_fb8b5f4f14_68 = _roots.bind(_Cell(value_68))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l1674_9f13339adc_66
                                    if value_70:
                                        def value_71():
                                            nonlocal local_t2p_l1668_37c393edcf_21, local_t2p_l1669_9d7e7266e5_26, local_t2p_l1674_9f13339adc_66
                                            _stmt_stack.append([])
                                            try:
                                                value_72 = local_t2p_l1667_c06ade3d60_14.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = local_t2p_l1673_422f307572_60.get()
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                                _stmt_stack[-1].append(value_76)
                                                local_t2p_l1675_fb8b5f4f14_68.value = value_76
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_71()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l1667_c06ade3d60_14.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l1671_6371ac42f6_48.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_78, value_80)
                                    local_t2p_l1676_cd24b91367_81 = value_81
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_83)
                                    state._heap.poll()
                                    local_t2p_l1677_ab66f141b7_83 = _roots.bind(_Cell(value_83))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l1676_cd24b91367_81
                                    if value_85:
                                        def value_86():
                                            nonlocal local_t2p_l1668_37c393edcf_21, local_t2p_l1669_9d7e7266e5_26, local_t2p_l1674_9f13339adc_66, local_t2p_l1676_cd24b91367_81
                                            _stmt_stack.append([])
                                            try:
                                                value_87 = local_t2p_l1667_c06ade3d60_14.get()
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = local_t2p_l1671_6371ac42f6_48.get()
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                                                _stmt_stack[-1].append(value_91)
                                                local_t2p_l1677_ab66f141b7_83.value = value_91
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_86()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_92 = local_t2p_l1674_9f13339adc_66
                                    value_93 = value_92
                                    if value_92:
                                        value_94 = local_t2p_l1676_cd24b91367_81
                                        value_93 = value_94
                                    if value_93:
                                        def value_95():
                                            nonlocal local_t2p_l1668_37c393edcf_21, local_t2p_l1669_9d7e7266e5_26, local_t2p_l1674_9f13339adc_66, local_t2p_l1676_cd24b91367_81
                                            _stmt_stack.append([])
                                            try:
                                                value_96 = local_t2p_l1667_c06ade3d60_14.get()
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = local_t2p_l1673_422f307572_60.get()
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = local_t2p_l1677_ab66f141b7_83.get()
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(True)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_97, value_99, value_101, value_102)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_104 = local_t2p_l1667_c06ade3d60_14.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = local_t2p_l1671_6371ac42f6_48.get()
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = local_t2p_l1675_fb8b5f4f14_68.get()
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _Cell(value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(True)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_105, value_107, value_109, value_110)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_95()
                                    else:
                                        def value_112():
                                            nonlocal local_t2p_l1668_37c393edcf_21, local_t2p_l1669_9d7e7266e5_26, local_t2p_l1674_9f13339adc_66, local_t2p_l1676_cd24b91367_81
                                            with _roots.heap.statement_context:
                                                value_113 = local_t2p_l1676_cd24b91367_81
                                                if value_113:
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l1667_c06ade3d60_14.get()
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l1673_422f307572_60.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = local_t2p_l1677_ab66f141b7_83.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell(True)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_115, value_117, value_119, value_120)
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l1667_c06ade3d60_14.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = local_t2p_l1671_6371ac42f6_48.get()
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = _Cell(value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(True)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, value_123, value_125, value_126)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_128 = local_t2p_l1674_9f13339adc_66
                                                        if value_128:
                                                            with _roots.heap.statement_context:
                                                                value_129 = local_t2p_l1667_c06ade3d60_14.get()
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = local_t2p_l1673_422f307572_60.get()
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(True)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3933_68bf326e3f(state, value_130, value_132, value_133)
                                                            with _roots.heap.statement_context:
                                                                value_135 = local_t2p_l1667_c06ade3d60_14.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = local_t2p_l1671_6371ac42f6_48.get()
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = _Cell(value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = local_t2p_l1675_fb8b5f4f14_68.get()
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = _Cell(value_139)
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = _Cell(True)
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_136, value_138, value_140, value_141)
                                                        else:
                                                            pass
                                        value_112()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_143 = local_t2p_l1669_9d7e7266e5_26
                                value_144 = value_143 + 1.0
                                local_t2p_l1669_9d7e7266e5_26 = value_144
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
                value_145 = local_t2p_l1667_c06ade3d60_14.get()
                _roots.operands[0].append(value_145)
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

_linked_fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae = False
def fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae(state, local_t2p_l1687_333aa36c35_0, local_t2p_l1688_0a5879c86c_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae"
    global _linked_fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayToString_197409____2fcac66bae = True
    with state._heap.frame(state, (local_t2p_l1687_333aa36c35_0, local_t2p_l1688_0a5879c86c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1687_333aa36c35_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("join")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1689_c3f853fbdd_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1689_c3f853fbdd_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1689_c3f853fbdd_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_9)
                if value_10:
                    value_12 = local_t2p_l1689_c3f853fbdd_6
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l1687_333aa36c35_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    with _roots.heap.scope_context:
                        try:
                            value_16 = _Vector([], 0)
                            local_t2p_l1690_235914cbbd_16 = _roots.bind(_Cell(value_16))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_18 = _roots.keep(local_t2p_l1690_235914cbbd_16)
                        value_19 = value_18
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_13, value_15, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_11 = value_21
                else:
                    value_22 = local_t2p_l1687_333aa36c35_0.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    with _roots.heap.scope_context:
                        try:
                            value_24 = _Vector([], 0)
                            local_t2p_l1691_5103abea50_24 = _roots.bind(_Cell(value_24))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = _roots.keep(local_t2p_l1691_5103abea50_24)
                        value_27 = value_26
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9(state, value_23, value_28)
                    _stmt_stack[-1].append(value_29)
                    value_11 = value_29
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

def fn_t2p_rt_core_ts_sortPushRun_225733____cebc9e4c10(state, local_t2p_l2027_7b6740b37e_0, local_t2p_l2028_c3e23506d4_1, local_t2p_l2029_00806345f5_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortPushRun_225733____cebc9e4c10"
    with state._heap.frame(state, (local_t2p_l2027_7b6740b37e_0, local_t2p_l2028_c3e23506d4_1, local_t2p_l2029_00806345f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2027_7b6740b37e_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = local_t2p_l2027_7b6740b37e_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_6 < value_13
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l2027_7b6740b37e_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_16 = value_20
                        except PortableFault as value_21:
                            value_15 = value_21
                            value_16 = None
                        value_22 = local_t2p_l2027_7b6740b37e_0.get()
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
                        value_25 = value_24
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = local_t2p_l2028_c3e23506d4_1.get()
                        if value_15 is not None:
                            raise value_15
                        if value_26 < 0 or value_26 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_16.cells[value_26].value = value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_28 = None
                        try:
                            value_30 = local_t2p_l2027_7b6740b37e_0.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_29 = value_33
                        except PortableFault as value_34:
                            value_28 = value_34
                            value_29 = None
                        value_35 = local_t2p_l2027_7b6740b37e_0.get()
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = local_t2p_l2029_00806345f5_2.get()
                        if value_28 is not None:
                            raise value_28
                        if value_39 < 0 or value_39 >= len(value_29.cells):
                            raise PortableFault(1, None)
                        value_29.cells[value_39].value = value_40
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_41 = None
                        try:
                            value_43 = local_t2p_l2027_7b6740b37e_0.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            value_42 = value_46
                        except PortableFault as value_47:
                            value_41 = value_47
                            value_42 = None
                        value_48 = local_t2p_l2027_7b6740b37e_0.get()
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                        value_51 = value_50
                        if math.isnan(value_51):
                            value_51 = 0
                        elif math.isinf(value_51):
                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                        else:
                            value_51 = int(value_51)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        if value_41 is not None:
                            raise value_41
                        if value_52 < 0 or value_52 >= len(value_42.cells):
                            raise PortableFault(1, None)
                        value_42.cells[value_52].value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l2027_7b6740b37e_0.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l2028_c3e23506d4_1.get()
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
                        value_60 = local_t2p_l2027_7b6740b37e_0.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l2029_00806345f5_2.get()
                        value_65 = value_63.capacity
                        try:
                            value_63.cells.append(_Cell(value_64))
                            value_66 = len(value_63.cells)
                            value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_63.capacity != value_65:
                                value_63.owner = object()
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
                        value_67 = local_t2p_l2027_7b6740b37e_0.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[5].get() if value_68._addressed & (1 << 5) else value_68._fields[5])
                        _stmt_stack[-1].append(value_69)
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = value_70.capacity
                        try:
                            value_70.cells.append(_Cell(0.0))
                            value_72 = len(value_70.cells)
                            value_70.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                            if value_70.capacity != value_71:
                                value_70.owner = object()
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
            try:
                value_73 = None
                try:
                    value_75 = local_t2p_l2027_7b6740b37e_0.get()
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                value_78 = local_t2p_l2027_7b6740b37e_0.get()
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                value_81 = value_80 + 1.0
                if value_73 is not None:
                    raise value_73
                value_74._cell(6).value = value_81
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d = False
def fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d = True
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
                value_3 = _Cell("reverse")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837, invoke, clone, state._function_code(fn_t2p_rt_core_ts_arrayReverse_195239____5046cfc837), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271655____568895b742 = False
def fn_t2p_rt_core_ts_t2p_top_271655____568895b742(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271655____568895b742"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271655____568895b742, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271655____568895b742:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271655____568895b742 = True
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
                value_3 = _Cell("find")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFind_203683____a6cf522157), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4 = False
def fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272112____88d271d4b4 = True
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
                value_3 = _Cell("concat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayConcat_211040____ecd8536131), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4 = False
def fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272418____663706cbc4 = True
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
                value_3 = _Cell("toSorted")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toSorted")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayToSorted_229103____3937b20031), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272896____b177684185 = False
def fn_t2p_rt_core_ts_t2p_top_272896____b177684185(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272896____b177684185"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272896____b177684185, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272896____b177684185:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272896____b177684185 = True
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
                value_3 = _Cell("startsWith")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringStartsWith_167352___be807d1624), (state, ))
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

_linked_fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f = False
def fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f(state, local_t2p_l2471_eb2834472f_0, local_t2p_l2472_1dd63f55ca_1):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f"
    global _linked_fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f = True
    with state._heap.frame(state, (local_t2p_l2471_eb2834472f_0, local_t2p_l2472_1dd63f55ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2471_eb2834472f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("String")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_builtinNext_277215____beb146845e(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7 = False
def fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7(state, local_t2p_l2486_f5e8b2ce39_0, local_t2p_l2487_86a6c07906_1):
    "Generated function: fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7"
    global _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7, unit_232313f05355, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsIterationFromMethod_283_34071f1ca7 = True
    with state._heap.frame(state, (local_t2p_l2486_f5e8b2ce39_0, local_t2p_l2487_86a6c07906_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2487_86a6c07906_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2486_f5e8b2ce39_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l2488_bd340704ae_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2488_bd340704ae_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_4, value_6, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2489_cb340ed380_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2489_cb340ed380_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2489_cb340ed380_12
                value_15 = value_14.tag
                value_16 = value_15 != 7
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Result of the Symbol.iterator method is not an object")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2489_cb340ed380_12
                        value_20 = local_t2p_l2489_cb340ed380_12
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("next")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_24)
                        state._heap.poll()
                        value_25 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsIteration_10317____3603b642a6(value_19, value_23, value_24, False))
                        local_t2p_l2490_26289bbcad_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l2490_26289bbcad_25)
                    value_28 = value_27
                local_t2p_l2491_5427362200_28 = value_28
                _roots.scopes[-1].append(local_t2p_l2491_5427362200_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_30)
                state._heap.poll()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2491_5427362200_28
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(26, [value_33])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_31, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_37)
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

_linked_fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd = False
def fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd(state, local_t2p_l2553_eb9a87f8f5_0, local_t2p_l2554_6908a723ec_1, local_t2p_l2555_01ba3e12d7_2):
    "Generated function: fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd"
    global _linked_fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd = True
    with state._heap.frame(state, (local_t2p_l2553_eb9a87f8f5_0, local_t2p_l2554_6908a723ec_1, local_t2p_l2555_01ba3e12d7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2553_eb9a87f8f5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2555_01ba3e12d7_2.get()
                if value_6:
                    value_7 = "WeakSet"
                else:
                    value_7 = "WeakMap"
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2555_01ba3e12d7_2.get()
                if value_9:
                    value_10 = "add"
                else:
                    value_10 = "set"
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb(state, value_5, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2556_2afbeb431a_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2556_2afbeb431a_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2554_6908a723ec_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l2557_445ce459ce_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2557_445ce459ce_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2555_01ba3e12d7_2.get()
                if value_19:
                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_21)
                    state._heap.poll()
                    value_20 = value_21
                else:
                    value_22 = local_t2p_l2554_6908a723ec_1.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(1.0)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_20 = value_25
                local_t2p_l2558_a8d147778b_25 = value_20
                _roots.scopes[-1].append(local_t2p_l2558_a8d147778b_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2557_445ce459ce_17
                value_28 = value_27.tag
                value_29 = value_28 == 7
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l2556_2afbeb431a_12
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l2557_445ce459ce_17
                        if value_33.tag != 7:
                            raise PortableFault(1, None)
                        value_34 = value_33._read(0)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l2558_a8d147778b_25
                        if not isinstance(value_32, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_32.check(state._heap, value_34, 1, "t2p: invalid weak-table handle")
                        value_32.set_entry(value_34, value_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_36 = local_t2p_l2557_445ce459ce_17
                        value_37 = value_36.tag
                        value_38 = value_37 == 6
                        value_39 = value_38
                        if value_38:
                            value_40 = local_t2p_l2557_445ce459ce_17
                            if value_40.tag != 6:
                                raise PortableFault(1, None)
                            value_41 = value_40._read(0)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_weakSymbolEligible_289827_04b612b5b9(state, value_42)
                            value_39 = value_43
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l2556_2afbeb431a_12
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l2557_445ce459ce_17
                                if value_47.tag != 6:
                                    raise PortableFault(1, None)
                                value_48 = value_47._read(0)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l2558_a8d147778b_25
                                if not isinstance(value_46, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_46.check(state._heap, value_48, 1, "t2p: invalid weak-table handle")
                                value_46.set_entry(value_48, value_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                value_50 = local_t2p_l2555_01ba3e12d7_2.get()
                                if value_50:
                                    value_51 = "Invalid value used in weak set"
                                else:
                                    value_51 = "Invalid value used as weak map key"
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_52)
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l2553_eb9a87f8f5_0.get()
                _roots.operands[0].append(value_54)
                return value_54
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

def fn_t2p_rt_core_ts_weakAdd_294948____ba2584de50(state, local_t2p_l2561_a57989ca00_0, local_t2p_l2562_38437dc815_1):
    "Generated function: fn_t2p_rt_core_ts_weakAdd_294948____ba2584de50"
    with state._heap.frame(state, (local_t2p_l2561_a57989ca00_0, local_t2p_l2562_38437dc815_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2561_a57989ca00_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2562_38437dc815_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_weakPut_294287____a1bde48bcd(state, value_4, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_mapValues_307800____f5f988ef2d = False
def fn_t2p_rt_core_ts_mapValues_307800____f5f988ef2d(state, local_t2p_l2694_94d6806fe5_0, local_t2p_l2695_12184df097_1):
    "Generated function: fn_t2p_rt_core_ts_mapValues_307800____f5f988ef2d"
    global _linked_fn_t2p_rt_core_ts_mapValues_307800____f5f988ef2d, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_mapValues_307800____f5f988ef2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_mapValues_307800____f5f988ef2d = True
    with state._heap.frame(state, (local_t2p_l2694_94d6806fe5_0, local_t2p_l2695_12184df097_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2694_94d6806fe5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("values")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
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
                value_7 = local_t2p_l2694_94d6806fe5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("map-values")
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_8, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e = False
def fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e(state, local_t2p_l2707_133509a3b6_0, local_t2p_l2708_7eb380109d_1):
    "Generated function: fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e"
    global _linked_fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e = True
    with state._heap.frame(state, (local_t2p_l2707_133509a3b6_0, local_t2p_l2708_7eb380109d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2707_133509a3b6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("size")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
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

_linked_fn_t2p_rt_core_ts_setValues_309197____14a77e6efe = False
def fn_t2p_rt_core_ts_setValues_309197____14a77e6efe(state, local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1):
    "Generated function: fn_t2p_rt_core_ts_setValues_309197____14a77e6efe"
    global _linked_fn_t2p_rt_core_ts_setValues_309197____14a77e6efe, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setValues_309197____14a77e6efe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setValues_309197____14a77e6efe = True
    with state._heap.frame(state, (local_t2p_l2716_054f26c0c1_0, local_t2p_l2717_54581630c9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2716_054f26c0c1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("values")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_4, value_5)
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
                value_7 = local_t2p_l2716_054f26c0c1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("set-values")
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_8, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_e9a9a2d2d6 = False
def fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_e9a9a2d2d6(state, local_t2p_l2849_08d6962231_0):
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_e9a9a2d2d6"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_e9a9a2d2d6, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_e9a9a2d2d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsPrimordialOwnPropertyKe_e9a9a2d2d6 = True
    with state._heap.frame(state, (local_t2p_l2849_08d6962231_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2849_08d6962231_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_3)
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

def fn_t2p_rt_core_ts_insertAt_325711____12d5132d4a(state, local_t2p_l2871_691a6d4acb_0, local_t2p_l2872_70ca752c9f_1, local_t2p_l2873_c16f6eaadb_2, local_t2p_l2874_8fdb0a19c9_3, local_t2p_l2875_fa6bfcd261_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_insertAt_325711____12d5132d4a"
    with state._heap.frame(state, (local_t2p_l2871_691a6d4acb_0, local_t2p_l2872_70ca752c9f_1, local_t2p_l2873_c16f6eaadb_2, local_t2p_l2874_8fdb0a19c9_3, local_t2p_l2875_fa6bfcd261_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2871_691a6d4acb_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2874_8fdb0a19c9_3.get()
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
                value_11 = local_t2p_l2872_70ca752c9f_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2875_fa6bfcd261_4.get()
                value_14 = value_12.capacity
                try:
                    value_12.cells.append(_Cell(value_13))
                    value_15 = len(value_12.cells)
                    value_12.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                    if value_12.capacity != value_14:
                        value_12.owner = object()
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
                try:
                    value_16 = local_t2p_l2871_691a6d4acb_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_20 - 1.0
                    local_t2p_l2876_52add3e195_21 = value_21
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2876_52add3e195_21
                            value_24 = local_t2p_l2873_c16f6eaadb_2.get()
                            value_25 = value_23 > value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = None
                                try:
                                    value_29 = local_t2p_l2871_691a6d4acb_0.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_28 = value_30
                                except PortableFault as value_31:
                                    value_27 = value_31
                                    value_28 = None
                                value_32 = local_t2p_l2876_52add3e195_21
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                value_35 = local_t2p_l2871_691a6d4acb_0.get()
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                value_37 = local_t2p_l2876_52add3e195_21
                                value_38 = value_37 - 1.0
                                value_39 = value_38
                                if math.isnan(value_39):
                                    value_39 = 0
                                elif math.isinf(value_39):
                                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                else:
                                    value_39 = int(value_39)
                                value_40 = int(value_39) & ((1 << 64) - 1)
                                if value_40 < 0 or value_40 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_41 = value_36.cells[value_40].get()
                                if value_27 is not None:
                                    raise value_27
                                if value_34 < 0 or value_34 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_28.cells[value_34].value = value_41
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_42 = None
                                try:
                                    value_44 = local_t2p_l2872_70ca752c9f_1.get()
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_43 = value_45
                                except PortableFault as value_46:
                                    value_42 = value_46
                                    value_43 = None
                                value_47 = local_t2p_l2876_52add3e195_21
                                value_48 = value_47
                                if math.isnan(value_48):
                                    value_48 = 0
                                elif math.isinf(value_48):
                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                else:
                                    value_48 = int(value_48)
                                value_49 = int(value_48) & ((1 << 64) - 1)
                                value_50 = local_t2p_l2872_70ca752c9f_1.get()
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                value_52 = local_t2p_l2876_52add3e195_21
                                value_53 = value_52 - 1.0
                                value_54 = value_53
                                if math.isnan(value_54):
                                    value_54 = 0
                                elif math.isinf(value_54):
                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                else:
                                    value_54 = int(value_54)
                                value_55 = int(value_54) & ((1 << 64) - 1)
                                if value_55 < 0 or value_55 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_56 = value_51.cells[value_55].get()
                                if value_42 is not None:
                                    raise value_42
                                if value_49 < 0 or value_49 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_43.cells[value_49].value = value_56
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
                                value_57 = local_t2p_l2876_52add3e195_21
                                value_58 = value_57 - 1.0
                                local_t2p_l2876_52add3e195_21 = value_58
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
                value_59 = None
                try:
                    value_61 = local_t2p_l2871_691a6d4acb_0.get()
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                value_64 = local_t2p_l2873_c16f6eaadb_2.get()
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                value_67 = local_t2p_l2874_8fdb0a19c9_3.get()
                if value_59 is not None:
                    raise value_59
                if value_66 < 0 or value_66 >= len(value_60.cells):
                    raise PortableFault(1, None)
                value_60.cells[value_66].value = value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = None
                try:
                    value_70 = local_t2p_l2872_70ca752c9f_1.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                value_73 = local_t2p_l2873_c16f6eaadb_2.get()
                value_74 = value_73
                if math.isnan(value_74):
                    value_74 = 0
                elif math.isinf(value_74):
                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                else:
                    value_74 = int(value_74)
                value_75 = int(value_74) & ((1 << 64) - 1)
                value_76 = local_t2p_l2875_fa6bfcd261_4.get()
                if value_68 is not None:
                    raise value_68
                if value_75 < 0 or value_75 >= len(value_69.cells):
                    raise PortableFault(1, None)
                value_69.cells[value_75].value = value_76
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9 = False
def fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9(state, local_t2p_l2937_830ad60c4b_0, local_t2p_l2938_2c4543433e_1, local_t2p_l2939_cce6236fbd_2):
    "Generated function: fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9"
    global _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9 = True
    with state._heap.frame(state, (local_t2p_l2937_830ad60c4b_0, local_t2p_l2938_2c4543433e_1, local_t2p_l2939_cce6236fbd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2937_830ad60c4b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = value_8.tag
                    value_10 = value_9 != 7
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: missing normalized property definition")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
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
                value_13 = local_t2p_l2939_cce6236fbd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("enumerable")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_14, value_15)
                local_t2p_l2940_0287974719_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2940_0287974719_16
                if value_18:
                    value_20 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell("enumerable")
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                    value_19 = value_25
                else:
                    value_19 = False
                local_t2p_l2941_324546b1cc_25 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l2939_cce6236fbd_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("configurable")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_28, value_29)
                local_t2p_l2942_6945542912_30 = value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2942_6945542912_30
                if value_32:
                    value_34 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell("configurable")
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                    value_33 = value_39
                else:
                    value_33 = False
                local_t2p_l2943_946d118f9d_39 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l2939_cce6236fbd_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("value")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_42, value_43)
                local_t2p_l2944_180957de17_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2944_180957de17_44
                if value_46:
                    value_48 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell("value")
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_47 = value_51
                else:
                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_52)
                    value_47 = value_52
                local_t2p_l2945_7700bec1cd_52 = value_47
                _roots.scopes[-1].append(local_t2p_l2945_7700bec1cd_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l2939_cce6236fbd_2.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("writable")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_55, value_56)
                local_t2p_l2946_4b03be0aed_57 = value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l2946_4b03be0aed_57
                if value_59:
                    value_61 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell("writable")
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                    value_60 = value_66
                else:
                    value_60 = False
                local_t2p_l2947_2304b6e4e7_66 = value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l2939_cce6236fbd_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("get")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_69, value_70)
                local_t2p_l2948_3345584bce_71 = value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l2948_3345584bce_71
                if value_73:
                    value_75 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = _Cell("get")
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_74 = value_78
                else:
                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_79)
                    value_74 = value_79
                local_t2p_l2949_a4d4249d01_79 = value_74
                _roots.scopes[-1].append(local_t2p_l2949_a4d4249d01_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l2948_3345584bce_71
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l2949_a4d4249d01_79
                    value_84 = value_83.tag
                    value_85 = value_84 != 0
                    value_82 = value_85
                value_86 = value_82
                if value_82:
                    value_87 = local_t2p_l2949_a4d4249d01_79
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_88)
                    value_90 = not (value_89)
                    value_86 = value_90
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_91 = _Cell("Getter must be a function")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        _roots.operands[0].append(value_92)
                        return value_92
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l2939_cce6236fbd_2.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("set")
                _stmt_stack[-1].append(value_95)
                value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_94, value_95)
                local_t2p_l2950_36737c0ead_96 = value_96
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l2950_36737c0ead_96
                if value_98:
                    value_100 = local_t2p_l2939_cce6236fbd_2.get()
                    _stmt_stack[-1].append(value_100)
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = _Cell("set")
                    _stmt_stack[-1].append(value_102)
                    value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                    _stmt_stack[-1].append(value_103)
                    value_99 = value_103
                else:
                    value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_104)
                    value_99 = value_104
                local_t2p_l2951_7890f05d04_104 = value_99
                _roots.scopes[-1].append(local_t2p_l2951_7890f05d04_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l2950_36737c0ead_96
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l2951_7890f05d04_104
                    value_109 = value_108.tag
                    value_110 = value_109 != 0
                    value_107 = value_110
                value_111 = value_107
                if value_107:
                    value_112 = local_t2p_l2951_7890f05d04_104
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_113)
                    value_115 = not (value_114)
                    value_111 = value_115
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_116 = _Cell("Setter must be a function")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_116)
                        _stmt_stack[-1].append(value_117)
                        _roots.operands[0].append(value_117)
                        return value_117
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_118 = local_t2p_l2948_3345584bce_71
                value_119 = value_118
                if not value_118:
                    value_120 = local_t2p_l2950_36737c0ead_96
                    value_119 = value_120
                local_t2p_l2952_3311061a24_120 = value_119
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_122 = local_t2p_l2944_180957de17_44
                value_123 = value_122
                if not value_122:
                    value_124 = local_t2p_l2946_4b03be0aed_57
                    value_123 = value_124
                local_t2p_l2953_c7bbb82020_124 = value_123
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_126 = local_t2p_l2952_3311061a24_120
                value_127 = value_126
                if value_126:
                    value_128 = local_t2p_l2953_c7bbb82020_124
                    value_127 = value_128
                if value_127:
                    _stmt_stack.append([])
                    try:
                        value_129 = _Cell("Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>")
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_129)
                        _stmt_stack[-1].append(value_130)
                        _roots.operands[0].append(value_130)
                        return value_130
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_131 = local_t2p_l2937_830ad60c4b_0.get()
                if value_131.tag != 7:
                    raise PortableFault(1, None)
                value_132 = value_131._read(0)
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132.get()
                value_134 = (value_133._fields[5].get() if value_133._addressed & (1 << 5) else value_133._fields[5])
                value_135 = _storage._copy_1ace6f09ebc9cd(value_134, False)
                local_t2p_l2954_cbe89587fa_135 = value_135
                _roots.scopes[-1].append(local_t2p_l2954_cbe89587fa_135)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l2954_cbe89587fa_135
                value_138 = _storage._read_tag_1ace6f09ebc9cd(value_137, _roots.operands[-1])
                value_139 = value_138 == 1
                if value_139:
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l2937_830ad60c4b_0.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l2939_cce6236fbd_2.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(True)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac(state, value_141, value_143, value_145, value_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_148 = local_t2p_l2937_830ad60c4b_0.get()
                        _roots.operands[0].append(value_148)
                        return value_148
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
                value_149 = local_t2p_l2954_cbe89587fa_135
                value_150 = _storage._read_tag_1ace6f09ebc9cd(value_149, _roots.operands[-1])
                value_151 = value_150 == 36
                value_152 = value_151
                if value_151:
                    value_153 = local_t2p_l2938_2c4543433e_1.get()
                    _stmt_stack[-1].append(value_153)
                    value_154 = value_153.tag
                    value_155 = value_154 == 4
                    value_152 = value_155
                if value_152:
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l2952_3311061a24_120
                        value_157 = value_156
                        if not value_156:
                            value_158 = local_t2p_l2944_180957de17_44
                            value_159 = not (value_158)
                            value_157 = value_159
                        if value_157:
                            _stmt_stack.append([])
                            try:
                                value_160 = _Cell("t2p: Window named-property descriptor needs its document protocol")
                                _stmt_stack[-1].append(value_160)
                                value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_160)
                                _stmt_stack[-1].append(value_161)
                                _roots.operands[0].append(value_161)
                                return value_161
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_162 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_162)
                        if value_162.tag != 4:
                            raise PortableFault(1, None)
                        value_163 = value_162._read(0)
                        value_164 = "Failed to set a named property '" + value_163
                        value_165 = value_164 + "' on 'WindowProperties': Named property setter is not supported."
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_166)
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
            _stmt_stack.append([])
            try:
                value_168 = local_t2p_l2954_cbe89587fa_135
                value_169 = _storage._read_tag_1ace6f09ebc9cd(value_168, _roots.operands[-1])
                value_170 = value_169 == 16
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_171 = local_t2p_l2954_cbe89587fa_135
                        if value_171.tag != 16:
                            raise PortableFault(1, None)
                        value_172 = value_171.cells[4].get()
                        _stmt_stack[-1].append(value_172)
                        value_173 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l2945_7700bec1cd_52
                        value_175 = local_t2p_l2944_180957de17_44
                        value_176 = value_175
                        if value_175:
                            value_177 = local_t2p_l2947_2304b6e4e7_66
                            value_176 = value_177
                        value_178 = value_176
                        if value_176:
                            value_179 = local_t2p_l2941_324546b1cc_25
                            value_178 = value_179
                        value_180 = value_178
                        if value_178:
                            value_181 = local_t2p_l2943_946d118f9d_39
                            value_180 = value_181
                        value_182 = local_t2p_l2952_3311061a24_120
                        if value_172 is None:
                            raise PortableFault(1, None)
                        value_183 = value_172.invoke(value_173, value_174, value_180, value_182)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_184 = local_t2p_l2937_830ad60c4b_0.get()
                        _roots.operands[0].append(value_184)
                        return value_184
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
                value_185 = local_t2p_l2954_cbe89587fa_135
                value_186 = _storage._read_tag_1ace6f09ebc9cd(value_185, _roots.operands[-1])
                value_187 = value_186 == 33
                value_188 = value_187
                if value_187:
                    value_189 = local_t2p_l2954_cbe89587fa_135
                    if value_189.tag != 33:
                        raise PortableFault(1, None)
                    value_190 = value_189.cells[0].get()
                    _stmt_stack[-1].append(value_190)
                    value_191 = _Cell(value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = local_t2p_l2938_2c4543433e_1.get()
                    _stmt_stack[-1].append(value_192)
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_191, value_193)
                    value_195 = -(2.0)
                    value_196 = value_194 != value_195
                    value_188 = value_196
                if value_188:
                    _stmt_stack.append([])
                    try:
                        value_197 = _Cell("t2p: defining a byte view element is not translated yet")
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_197)
                        _stmt_stack[-1].append(value_198)
                        _roots.operands[0].append(value_198)
                        return value_198
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_199 = local_t2p_l2954_cbe89587fa_135
                value_200 = _storage._read_tag_1ace6f09ebc9cd(value_199, _roots.operands[-1])
                value_201 = value_200 == 30
                value_202 = value_201
                if value_201:
                    value_203 = local_t2p_l2938_2c4543433e_1.get()
                    _stmt_stack[-1].append(value_203)
                    value_204 = value_203.tag
                    value_205 = value_204 == 4
                    value_202 = value_205
                if value_202:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l2954_cbe89587fa_135
                            if value_206.tag != 30:
                                raise PortableFault(1, None)
                            value_207 = value_206.cells[1].get()
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(value_207)
                            _stmt_stack[-1].append(value_208)
                            value_209 = local_t2p_l2938_2c4543433e_1.get()
                            _stmt_stack[-1].append(value_209)
                            if value_209.tag != 4:
                                raise PortableFault(1, None)
                            value_210 = value_209._read(0)
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_208, value_211)
                            local_t2p_l2955_f5a85080ff_212 = value_212
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_214 = local_t2p_l2955_f5a85080ff_212
                            value_215 = value_214 < 0.0
                            if value_215:
                                _stmt_stack.append([])
                                try:
                                    value_216 = local_t2p_l2938_2c4543433e_1.get()
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_217)
                                    value_219 = value_218 + ""
                                    value_220 = "Cannot redefine property: " + value_219
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_221)
                                    _stmt_stack[-1].append(value_222)
                                    _roots.operands[0].append(value_222)
                                    return value_222
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_223 = local_t2p_l2954_cbe89587fa_135
                            if value_223.tag != 30:
                                raise PortableFault(1, None)
                            value_224 = value_223.cells[0].get()
                            _stmt_stack[-1].append(value_224)
                            if value_224 is None:
                                raise PortableFault(1, None)
                            value_225 = value_224.get()
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l2955_f5a85080ff_212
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
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(True)
                            _stmt_stack[-1].append(value_231)
                            value_232 = fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_230, value_231)
                            _stmt_stack[-1].append(value_232)
                            local_t2p_l2956_fec476a979_232 = value_232
                            _roots.scopes[-1].append(local_t2p_l2956_fec476a979_232)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_234 = local_t2p_l2942_6945542912_30
                            value_235 = value_234
                            if value_234:
                                value_236 = local_t2p_l2943_946d118f9d_39
                                value_235 = value_236
                            value_237 = value_235
                            if not value_235:
                                value_238 = local_t2p_l2940_0287974719_16
                                value_239 = value_238
                                if value_238:
                                    value_240 = local_t2p_l2941_324546b1cc_25
                                    value_241 = not (value_240)
                                    value_239 = value_241
                                value_237 = value_239
                            value_242 = value_237
                            if not value_237:
                                value_243 = local_t2p_l2952_3311061a24_120
                                value_242 = value_243
                            value_244 = value_242
                            if not value_242:
                                value_245 = local_t2p_l2946_4b03be0aed_57
                                value_246 = value_245
                                if value_245:
                                    value_247 = local_t2p_l2947_2304b6e4e7_66
                                    value_248 = not (value_247)
                                    value_246 = value_248
                                value_244 = value_246
                            value_249 = value_244
                            if not value_244:
                                value_250 = local_t2p_l2944_180957de17_44
                                value_251 = value_250
                                if value_250:
                                    value_252 = local_t2p_l2956_fec476a979_232
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = local_t2p_l2945_7700bec1cd_52
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_253, value_255)
                                    value_257 = not (value_256)
                                    value_251 = value_257
                                value_249 = value_251
                            if value_249:
                                _stmt_stack.append([])
                                try:
                                    value_258 = local_t2p_l2938_2c4543433e_1.get()
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _Cell(value_258)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_259)
                                    value_261 = value_260 + ""
                                    value_262 = "Cannot redefine property: " + value_261
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_263)
                                    _stmt_stack[-1].append(value_264)
                                    _roots.operands[0].append(value_264)
                                    return value_264
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_265 = local_t2p_l2937_830ad60c4b_0.get()
                            _roots.operands[0].append(value_265)
                            return value_265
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
                value_266 = local_t2p_l2954_cbe89587fa_135
                value_267 = _storage._read_tag_1ace6f09ebc9cd(value_266, _roots.operands[-1])
                value_268 = value_267 == 3
                value_269 = value_268
                if value_268:
                    value_270 = local_t2p_l2938_2c4543433e_1.get()
                    _stmt_stack[-1].append(value_270)
                    value_271 = _Cell(value_270)
                    _stmt_stack[-1].append(value_271)
                    value_272 = _Cell("length")
                    _stmt_stack[-1].append(value_272)
                    value_273 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_271, value_272)
                    value_269 = value_273
                if value_269:
                    _stmt_stack.append([])
                    try:
                        value_274 = local_t2p_l2937_830ad60c4b_0.get()
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = local_t2p_l2944_180957de17_44
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = local_t2p_l2945_7700bec1cd_52
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = local_t2p_l2946_4b03be0aed_57
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = local_t2p_l2947_2304b6e4e7_66
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = local_t2p_l2941_324546b1cc_25
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = local_t2p_l2943_946d118f9d_39
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = local_t2p_l2952_3311061a24_120
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayDefineLength_60275___2125393c28(state, value_275, value_277, value_279, value_281, value_283, value_285, value_287, value_289)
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
            _stmt_stack.append([])
            try:
                value_291 = local_t2p_l2954_cbe89587fa_135
                value_292 = _storage._read_tag_1ace6f09ebc9cd(value_291, _roots.operands[-1])
                value_293 = value_292 == 3
                value_294 = value_293
                if value_293:
                    value_295 = local_t2p_l2938_2c4543433e_1.get()
                    _stmt_stack[-1].append(value_295)
                    value_296 = value_295.tag
                    value_297 = value_296 == 4
                    value_294 = value_297
                if value_294:
                    value_299 = local_t2p_l2938_2c4543433e_1.get()
                    _stmt_stack[-1].append(value_299)
                    if value_299.tag != 4:
                        raise PortableFault(1, None)
                    value_300 = value_299._read(0)
                    value_301 = _Cell(value_300)
                    _stmt_stack[-1].append(value_301)
                    value_302 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_301)
                    value_298 = value_302
                else:
                    value_303 = -(1.0)
                    value_298 = value_303
                local_t2p_l2957_432cc1fd51_303 = value_298
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_305 = local_t2p_l2954_cbe89587fa_135
                value_306 = _storage._read_tag_1ace6f09ebc9cd(value_305, _roots.operands[-1])
                value_307 = value_306 == 3
                value_308 = value_307
                if value_307:
                    value_309 = local_t2p_l2957_432cc1fd51_303
                    value_310 = local_t2p_l2954_cbe89587fa_135
                    if value_310.tag != 3:
                        raise PortableFault(1, None)
                    value_311 = value_310.cells[2].get()
                    _stmt_stack[-1].append(value_311)
                    if value_311 is None:
                        raise PortableFault(1, None)
                    value_312 = value_311.get()
                    _stmt_stack[-1].append(value_312)
                    value_313 = (value_312._fields[0].get() if value_312._addressed & (1 << 0) else value_312._fields[0])
                    value_314 = value_309 >= value_313
                    value_308 = value_314
                value_315 = value_308
                if value_308:
                    value_316 = local_t2p_l2954_cbe89587fa_135
                    if value_316.tag != 3:
                        raise PortableFault(1, None)
                    value_317 = value_316.cells[2].get()
                    _stmt_stack[-1].append(value_317)
                    if value_317 is None:
                        raise PortableFault(1, None)
                    value_318 = value_317.get()
                    _stmt_stack[-1].append(value_318)
                    value_319 = (value_318._fields[4].get() if value_318._addressed & (1 << 4) else value_318._fields[4])
                    value_320 = not (value_319)
                    value_315 = value_320
                if value_315:
                    _stmt_stack.append([])
                    try:
                        value_321 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_322)
                        value_324 = value_323 + ", object is not extensible"
                        value_325 = "Cannot define property " + value_324
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_326)
                        _stmt_stack[-1].append(value_327)
                        _roots.operands[0].append(value_327)
                        return value_327
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_328 = local_t2p_l2954_cbe89587fa_135
                value_329 = _storage._read_tag_1ace6f09ebc9cd(value_328, None)
                value_330 = value_329 == 3
                value_331 = value_330
                if value_330:
                    value_332 = local_t2p_l2957_432cc1fd51_303
                    value_333 = value_332 >= 0.0
                    value_331 = value_333
                value_334 = value_331
                if value_331:
                    value_335 = local_t2p_l2957_432cc1fd51_303
                    value_336 = local_t2p_l2954_cbe89587fa_135
                    if value_336.tag != 3:
                        raise PortableFault(1, None)
                    value_337 = value_336.cells[0].get()
                    if value_337 is None:
                        raise PortableFault(1, None)
                    value_338 = value_337.get()
                    value_339 = len(value_338.cells)
                    value_340 = int(value_339) & ((1 << 64) - 1)
                    value_341 = float(value_340)
                    value_342 = value_335 < value_341
                    value_334 = value_342
                value_343 = value_334
                if value_334:
                    value_344 = local_t2p_l2954_cbe89587fa_135
                    if value_344.tag != 3:
                        raise PortableFault(1, None)
                    value_345 = value_344.cells[1].get()
                    if value_345 is None:
                        raise PortableFault(1, None)
                    value_346 = value_345.get()
                    value_347 = local_t2p_l2957_432cc1fd51_303
                    value_348 = value_347
                    if math.isnan(value_348):
                        value_348 = 0
                    elif math.isinf(value_348):
                        value_348 = ((1 << 64) - 1) if value_348 > 0 else 0
                    else:
                        value_348 = int(value_348)
                    value_349 = int(value_348) & ((1 << 64) - 1)
                    if value_349 < 0 or value_349 >= len(value_346.cells):
                        raise PortableFault(1, None)
                    value_350 = value_346.cells[value_349].get()
                    value_343 = value_350
                local_t2p_l2958_1aef39de95_350 = value_343
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_352 = local_t2p_l2937_830ad60c4b_0.get()
                _stmt_stack[-1].append(value_352)
                if value_352.tag != 7:
                    raise PortableFault(1, None)
                value_353 = value_352._read(0)
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = local_t2p_l2938_2c4543433e_1.get()
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_354, value_356)
                local_t2p_l2959_8b3942af24_357 = value_357
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_359 = local_t2p_l2958_1aef39de95_350
                value_360 = not (value_359)
                value_361 = value_360
                if value_360:
                    value_362 = local_t2p_l2959_8b3942af24_357
                    value_363 = value_362 < 0.0
                    value_361 = value_363
                value_364 = value_361
                if value_361:
                    value_365 = local_t2p_l2937_830ad60c4b_0.get()
                    _stmt_stack[-1].append(value_365)
                    if value_365.tag != 7:
                        raise PortableFault(1, None)
                    value_366 = value_365._read(0)
                    _stmt_stack[-1].append(value_366)
                    if value_366 is None:
                        raise PortableFault(1, None)
                    value_367 = value_366.get()
                    _stmt_stack[-1].append(value_367)
                    value_368 = (value_367._fields[8].get() if value_367._addressed & (1 << 8) else value_367._fields[8])
                    value_369 = not (value_368)
                    value_364 = value_369
                if value_364:
                    _stmt_stack.append([])
                    try:
                        value_370 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_371)
                        value_373 = value_372 + ", object is not extensible"
                        value_374 = "Cannot define property " + value_373
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_375)
                        _stmt_stack[-1].append(value_376)
                        _roots.operands[0].append(value_376)
                        return value_376
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_377 = local_t2p_l2954_cbe89587fa_135
                value_378 = _storage._read_tag_1ace6f09ebc9cd(value_377, _roots.operands[-1])
                value_379 = value_378 == 3
                value_380 = value_379
                if value_379:
                    value_381 = local_t2p_l2958_1aef39de95_350
                    value_380 = value_381
                if value_380:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_383 = local_t2p_l2938_2c4543433e_1.get()
                            _stmt_stack[-1].append(value_383)
                            value_384 = local_t2p_l2954_cbe89587fa_135
                            if value_384.tag != 3:
                                raise PortableFault(1, None)
                            value_385 = value_384.cells[0].get()
                            _stmt_stack[-1].append(value_385)
                            if value_385 is None:
                                raise PortableFault(1, None)
                            value_386 = value_385.get()
                            _stmt_stack[-1].append(value_386)
                            value_387 = local_t2p_l2957_432cc1fd51_303
                            value_388 = value_387
                            if math.isnan(value_388):
                                value_388 = 0
                            elif math.isinf(value_388):
                                value_388 = ((1 << 64) - 1) if value_388 > 0 else 0
                            else:
                                value_388 = int(value_388)
                            value_389 = int(value_388) & ((1 << 64) - 1)
                            if value_389 < 0 or value_389 >= len(value_386.cells):
                                raise PortableFault(1, None)
                            value_390 = value_386.cells[value_389].get()
                            _stmt_stack[-1].append(value_390)
                            value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_391)
                            state._heap.poll()
                            value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_392)
                            state._heap.poll()
                            value_393 = local_t2p_l2954_cbe89587fa_135
                            if value_393.tag != 3:
                                raise PortableFault(1, None)
                            value_394 = value_393.cells[2].get()
                            _stmt_stack[-1].append(value_394)
                            if value_394 is None:
                                raise PortableFault(1, None)
                            value_395 = value_394.get()
                            _stmt_stack[-1].append(value_395)
                            value_396 = (value_395._fields[2].get() if value_395._addressed & (1 << 2) else value_395._fields[2])
                            value_397 = not (value_396)
                            value_398 = local_t2p_l2954_cbe89587fa_135
                            if value_398.tag != 3:
                                raise PortableFault(1, None)
                            value_399 = value_398.cells[2].get()
                            _stmt_stack[-1].append(value_399)
                            if value_399 is None:
                                raise PortableFault(1, None)
                            value_400 = value_399.get()
                            _stmt_stack[-1].append(value_400)
                            value_401 = (value_400._fields[3].get() if value_400._addressed & (1 << 3) else value_400._fields[3])
                            value_402 = not (value_401)
                            value_403 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_383, value_390, value_391, value_392, False, True, value_397, value_402, ""))
                            local_t2p_l2960_92b5eae8dd_403 = _roots.bind(_Cell(value_403))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_405 = _roots.keep(local_t2p_l2960_92b5eae8dd_403)
                        value_406 = value_405
                    value_382 = value_406
                else:
                    value_407 = local_t2p_l2959_8b3942af24_357
                    value_408 = value_407 >= 0.0
                    if value_408:
                        value_410 = local_t2p_l2937_830ad60c4b_0.get()
                        _stmt_stack[-1].append(value_410)
                        if value_410.tag != 7:
                            raise PortableFault(1, None)
                        value_411 = value_410._read(0)
                        _stmt_stack[-1].append(value_411)
                        if value_411 is None:
                            raise PortableFault(1, None)
                        value_412 = value_411.get()
                        _stmt_stack[-1].append(value_412)
                        value_413 = (value_412._fields[3].get() if value_412._addressed & (1 << 3) else value_412._fields[3])
                        _stmt_stack[-1].append(value_413)
                        if value_413 is None:
                            raise PortableFault(1, None)
                        value_414 = value_413.get()
                        _stmt_stack[-1].append(value_414)
                        value_415 = local_t2p_l2959_8b3942af24_357
                        value_416 = value_415
                        if math.isnan(value_416):
                            value_416 = 0
                        elif math.isinf(value_416):
                            value_416 = ((1 << 64) - 1) if value_416 > 0 else 0
                        else:
                            value_416 = int(value_416)
                        value_417 = int(value_416) & ((1 << 64) - 1)
                        if value_417 < 0 or value_417 >= len(value_414.cells):
                            raise PortableFault(1, None)
                        value_418 = value_414.cells[value_417].get()
                        _stmt_stack[-1].append(value_418)
                        value_409 = value_418
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_419 = local_t2p_l2938_2c4543433e_1.get()
                                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_423 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_419, value_420, value_421, value_422, False, False, False, False, "")
                                local_t2p_l2961_d12fe6e4bb_423 = _roots.bind(_Cell(value_423))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_425 = _roots.keep(local_t2p_l2961_d12fe6e4bb_423)
                            value_426 = value_425
                        value_409 = value_426
                    value_382 = value_409
                local_t2p_l2962_c6d30f3e06_426 = value_382
                _roots.scopes[-1].append(local_t2p_l2962_c6d30f3e06_426)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_428 = local_t2p_l2962_c6d30f3e06_426
                if value_428 is None:
                    raise PortableFault(1, None)
                value_429 = value_428.get()
                _stmt_stack[-1].append(value_429)
                value_430 = (value_429._fields[4].get() if value_429._addressed & (1 << 4) else value_429._fields[4])
                value_431 = value_430
                if not value_430:
                    value_432 = local_t2p_l2962_c6d30f3e06_426
                    if value_432 is None:
                        raise PortableFault(1, None)
                    value_433 = value_432.get()
                    _stmt_stack[-1].append(value_433)
                    value_434 = (value_433._fields[8].get() if value_433._addressed & (1 << 8) else value_433._fields[8])
                    value_435 = value_434 != ""
                    value_431 = value_435
                if value_431:
                    value_437 = local_t2p_l2962_c6d30f3e06_426
                    if value_437 is None:
                        raise PortableFault(1, None)
                    value_438 = value_437.get()
                    _stmt_stack[-1].append(value_438)
                    value_439 = (value_438._fields[1].get() if value_438._addressed & (1 << 1) else value_438._fields[1])
                    _stmt_stack[-1].append(value_439)
                    value_436 = value_439
                else:
                    value_440 = local_t2p_l2937_830ad60c4b_0.get()
                    _stmt_stack[-1].append(value_440)
                    if value_440.tag != 7:
                        raise PortableFault(1, None)
                    value_441 = value_440._read(0)
                    _stmt_stack[-1].append(value_441)
                    value_442 = _Cell(value_441)
                    _stmt_stack[-1].append(value_442)
                    value_443 = local_t2p_l2962_c6d30f3e06_426
                    value_444 = _Cell(value_443)
                    _stmt_stack[-1].append(value_444)
                    value_445 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5(state, value_442, value_444)
                    _stmt_stack[-1].append(value_445)
                    value_436 = value_445
                local_t2p_l2963_2048be8036_445 = value_436
                _roots.scopes[-1].append(local_t2p_l2963_2048be8036_445)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_447 = local_t2p_l2952_3311061a24_120
                value_448 = value_447
                if not value_447:
                    value_449 = local_t2p_l2953_c7bbb82020_124
                    value_450 = not (value_449)
                    value_451 = value_450
                    if value_450:
                        value_452 = local_t2p_l2962_c6d30f3e06_426
                        if value_452 is None:
                            raise PortableFault(1, None)
                        value_453 = value_452.get()
                        value_454 = (value_453._fields[4].get() if value_453._addressed & (1 << 4) else value_453._fields[4])
                        value_451 = value_454
                    value_448 = value_451
                local_t2p_l2964_14861fe307_454 = value_448
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2965_732eec0d1f_455 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_457 = local_t2p_l2958_1aef39de95_350
                value_458 = value_457
                if not value_457:
                    value_459 = local_t2p_l2959_8b3942af24_357
                    value_460 = value_459 >= 0.0
                    value_458 = value_460
                value_461 = value_458
                if value_458:
                    value_462 = local_t2p_l2962_c6d30f3e06_426
                    if value_462 is None:
                        raise PortableFault(1, None)
                    value_463 = value_462.get()
                    _stmt_stack[-1].append(value_463)
                    value_464 = (value_463._fields[7].get() if value_463._addressed & (1 << 7) else value_463._fields[7])
                    value_465 = not (value_464)
                    value_461 = value_465
                if value_461:
                    _stmt_stack.append([])
                    try:
                        value_466 = local_t2p_l2962_c6d30f3e06_426
                        if value_466 is None:
                            raise PortableFault(1, None)
                        value_467 = value_466.get()
                        _stmt_stack[-1].append(value_467)
                        value_468 = (value_467._fields[8].get() if value_467._addressed & (1 << 8) else value_467._fields[8])
                        value_469 = value_468 != ""
                        value_470 = value_469
                        if value_469:
                            value_471 = local_t2p_l2962_c6d30f3e06_426
                            if value_471 is None:
                                raise PortableFault(1, None)
                            value_472 = value_471.get()
                            _stmt_stack[-1].append(value_472)
                            value_473 = (value_472._fields[4].get() if value_472._addressed & (1 << 4) else value_472._fields[4])
                            value_474 = value_473
                            if value_473:
                                value_475 = local_t2p_l2948_3345584bce_71
                                value_476 = value_475
                                if not value_475:
                                    value_477 = local_t2p_l2950_36737c0ead_96
                                    value_476 = value_477
                                value_474 = value_476
                            value_478 = value_474
                            if not value_474:
                                value_479 = local_t2p_l2962_c6d30f3e06_426
                                if value_479 is None:
                                    raise PortableFault(1, None)
                                value_480 = value_479.get()
                                _stmt_stack[-1].append(value_480)
                                value_481 = (value_480._fields[4].get() if value_480._addressed & (1 << 4) else value_480._fields[4])
                                value_482 = not (value_481)
                                value_483 = value_482
                                if value_482:
                                    value_484 = local_t2p_l2962_c6d30f3e06_426
                                    if value_484 is None:
                                        raise PortableFault(1, None)
                                    value_485 = value_484.get()
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = (value_485._fields[6].get() if value_485._addressed & (1 << 6) else value_485._fields[6])
                                    value_487 = not (value_486)
                                    value_483 = value_487
                                value_488 = value_483
                                if value_483:
                                    value_489 = local_t2p_l2944_180957de17_44
                                    value_488 = value_489
                                value_478 = value_488
                            value_470 = value_478
                        if value_470:
                            _stmt_stack.append([])
                            try:
                                value_490 = local_t2p_l2962_c6d30f3e06_426
                                if value_490 is None:
                                    raise PortableFault(1, None)
                                value_491 = value_490.get()
                                _stmt_stack[-1].append(value_491)
                                value_492 = (value_491._fields[8].get() if value_491._addressed & (1 << 8) else value_491._fields[8])
                                value_493 = value_492 + " needs its original readonly descriptor value"
                                value_494 = "t2p: " + value_493
                                value_495 = _Cell(value_494)
                                _stmt_stack[-1].append(value_495)
                                value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_495)
                                _stmt_stack[-1].append(value_496)
                                _roots.operands[0].append(value_496)
                                return value_496
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_497 = local_t2p_l2942_6945542912_30
                        value_498 = value_497
                        if value_497:
                            value_499 = local_t2p_l2943_946d118f9d_39
                            value_498 = value_499
                        value_500 = value_498
                        if not value_498:
                            value_501 = local_t2p_l2940_0287974719_16
                            value_502 = value_501
                            if value_501:
                                value_503 = local_t2p_l2941_324546b1cc_25
                                value_504 = local_t2p_l2962_c6d30f3e06_426
                                if value_504 is None:
                                    raise PortableFault(1, None)
                                value_505 = value_504.get()
                                _stmt_stack[-1].append(value_505)
                                value_506 = (value_505._fields[5].get() if value_505._addressed & (1 << 5) else value_505._fields[5])
                                value_507 = value_503 != value_506
                                value_502 = value_507
                            value_500 = value_502
                        value_508 = value_500
                        if not value_500:
                            value_509 = local_t2p_l2964_14861fe307_454
                            value_510 = local_t2p_l2962_c6d30f3e06_426
                            if value_510 is None:
                                raise PortableFault(1, None)
                            value_511 = value_510.get()
                            _stmt_stack[-1].append(value_511)
                            value_512 = (value_511._fields[4].get() if value_511._addressed & (1 << 4) else value_511._fields[4])
                            value_513 = value_509 != value_512
                            value_508 = value_513
                        if value_508:
                            try:
                                local_t2p_l2965_732eec0d1f_455 = False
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
                        value_514 = local_t2p_l2962_c6d30f3e06_426
                        if value_514 is None:
                            raise PortableFault(1, None)
                        value_515 = value_514.get()
                        _stmt_stack[-1].append(value_515)
                        value_516 = (value_515._fields[4].get() if value_515._addressed & (1 << 4) else value_515._fields[4])
                        if value_516:
                            _stmt_stack.append([])
                            try:
                                value_517 = local_t2p_l2948_3345584bce_71
                                value_518 = value_517
                                if value_517:
                                    value_519 = local_t2p_l2949_a4d4249d01_79
                                    value_520 = _Cell(value_519)
                                    _stmt_stack[-1].append(value_520)
                                    value_521 = local_t2p_l2962_c6d30f3e06_426
                                    if value_521 is None:
                                        raise PortableFault(1, None)
                                    value_522 = value_521.get()
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = (value_522._fields[2].get() if value_522._addressed & (1 << 2) else value_522._fields[2])
                                    _stmt_stack[-1].append(value_523)
                                    value_524 = _Cell(value_523)
                                    _stmt_stack[-1].append(value_524)
                                    value_525 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_520, value_524)
                                    value_526 = not (value_525)
                                    value_518 = value_526
                                value_527 = value_518
                                if not value_518:
                                    value_528 = local_t2p_l2950_36737c0ead_96
                                    value_529 = value_528
                                    if value_528:
                                        value_530 = local_t2p_l2951_7890f05d04_104
                                        value_531 = _Cell(value_530)
                                        _stmt_stack[-1].append(value_531)
                                        value_532 = local_t2p_l2962_c6d30f3e06_426
                                        if value_532 is None:
                                            raise PortableFault(1, None)
                                        value_533 = value_532.get()
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = (value_533._fields[3].get() if value_533._addressed & (1 << 3) else value_533._fields[3])
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = _Cell(value_534)
                                        _stmt_stack[-1].append(value_535)
                                        value_536 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_531, value_535)
                                        value_537 = not (value_536)
                                        value_529 = value_537
                                    value_527 = value_529
                                if value_527:
                                    try:
                                        local_t2p_l2965_732eec0d1f_455 = False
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
                                value_538 = local_t2p_l2962_c6d30f3e06_426
                                if value_538 is None:
                                    raise PortableFault(1, None)
                                value_539 = value_538.get()
                                _stmt_stack[-1].append(value_539)
                                value_540 = (value_539._fields[6].get() if value_539._addressed & (1 << 6) else value_539._fields[6])
                                value_541 = not (value_540)
                                if value_541:
                                    with _roots.heap.statement_context:
                                        value_542 = local_t2p_l2946_4b03be0aed_57
                                        value_543 = value_542
                                        if value_542:
                                            value_544 = local_t2p_l2947_2304b6e4e7_66
                                            value_543 = value_544
                                        value_545 = value_543
                                        if not value_543:
                                            value_546 = local_t2p_l2944_180957de17_44
                                            value_547 = value_546
                                            if value_546:
                                                value_548 = local_t2p_l2945_7700bec1cd_52
                                                value_549 = _Cell(value_548)
                                                _stmt_stack[-1].append(value_549)
                                                value_550 = local_t2p_l2963_2048be8036_445
                                                value_551 = _Cell(value_550)
                                                _stmt_stack[-1].append(value_551)
                                                value_552 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_549, value_551)
                                                value_553 = not (value_552)
                                                value_547 = value_553
                                            value_545 = value_547
                                        if value_545:
                                            def value_554():
                                                nonlocal local_t2p_l2940_0287974719_16, local_t2p_l2941_324546b1cc_25, local_t2p_l2942_6945542912_30, local_t2p_l2943_946d118f9d_39, local_t2p_l2944_180957de17_44, local_t2p_l2946_4b03be0aed_57, local_t2p_l2947_2304b6e4e7_66, local_t2p_l2948_3345584bce_71, local_t2p_l2950_36737c0ead_96, local_t2p_l2952_3311061a24_120, local_t2p_l2953_c7bbb82020_124, local_t2p_l2957_432cc1fd51_303, local_t2p_l2958_1aef39de95_350, local_t2p_l2959_8b3942af24_357, local_t2p_l2964_14861fe307_454, local_t2p_l2965_732eec0d1f_455
                                                try:
                                                    local_t2p_l2965_732eec0d1f_455 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_554()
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
                value_555 = local_t2p_l2965_732eec0d1f_455
                value_556 = not (value_555)
                if value_556:
                    _stmt_stack.append([])
                    try:
                        value_557 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_557)
                        value_558 = _Cell(value_557)
                        _stmt_stack[-1].append(value_558)
                        value_559 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_558)
                        value_560 = value_559 + ""
                        value_561 = "Cannot redefine property: " + value_560
                        value_562 = _Cell(value_561)
                        _stmt_stack[-1].append(value_562)
                        value_563 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_562)
                        _stmt_stack[-1].append(value_563)
                        _roots.operands[0].append(value_563)
                        return value_563
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_564 = local_t2p_l2964_14861fe307_454
                value_565 = local_t2p_l2962_c6d30f3e06_426
                if value_565 is None:
                    raise PortableFault(1, None)
                value_566 = value_565.get()
                value_567 = (value_566._fields[4].get() if value_566._addressed & (1 << 4) else value_566._fields[4])
                value_568 = value_564 == value_567
                local_t2p_l2966_87a1a1fcc1_568 = value_568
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
                        value_570 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_570)
                        value_571 = local_t2p_l2964_14861fe307_454
                        value_572 = local_t2p_l2966_87a1a1fcc1_568
                        value_573 = not (value_572)
                        value_574 = value_573
                        if not value_573:
                            value_575 = local_t2p_l2964_14861fe307_454
                            value_576 = not (value_575)
                            value_577 = value_576
                            if value_576:
                                value_578 = local_t2p_l2944_180957de17_44
                                value_577 = value_578
                            value_574 = value_577
                        value_579 = value_574
                        if not value_574:
                            value_580 = local_t2p_l2964_14861fe307_454
                            value_581 = value_580
                            if value_580:
                                value_582 = local_t2p_l2948_3345584bce_71
                                value_581 = value_582
                            value_583 = value_581
                            if value_581:
                                value_584 = local_t2p_l2950_36737c0ead_96
                                value_583 = value_584
                            value_579 = value_583
                        if value_579:
                            value_585 = ""
                        else:
                            value_586 = local_t2p_l2962_c6d30f3e06_426
                            if value_586 is None:
                                raise PortableFault(1, None)
                            value_587 = value_586.get()
                            _stmt_stack[-1].append(value_587)
                            value_588 = (value_587._fields[8].get() if value_587._addressed & (1 << 8) else value_587._fields[8])
                            value_585 = value_588
                        value_589 = local_t2p_l2944_180957de17_44
                        if value_589:
                            value_591 = local_t2p_l2945_7700bec1cd_52
                            value_590 = value_591
                        else:
                            value_592 = local_t2p_l2966_87a1a1fcc1_568
                            if value_592:
                                value_594 = local_t2p_l2963_2048be8036_445
                                value_593 = value_594
                            else:
                                value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_595)
                                value_593 = value_595
                            value_590 = value_593
                        value_596 = local_t2p_l2948_3345584bce_71
                        if value_596:
                            value_598 = local_t2p_l2949_a4d4249d01_79
                            value_597 = value_598
                        else:
                            value_599 = local_t2p_l2966_87a1a1fcc1_568
                            if value_599:
                                value_601 = local_t2p_l2962_c6d30f3e06_426
                                if value_601 is None:
                                    raise PortableFault(1, None)
                                value_602 = value_601.get()
                                _stmt_stack[-1].append(value_602)
                                value_603 = (value_602._fields[2].get() if value_602._addressed & (1 << 2) else value_602._fields[2])
                                _stmt_stack[-1].append(value_603)
                                value_600 = value_603
                            else:
                                value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_604)
                                value_600 = value_604
                            value_597 = value_600
                        value_605 = local_t2p_l2950_36737c0ead_96
                        if value_605:
                            value_607 = local_t2p_l2951_7890f05d04_104
                            value_606 = value_607
                        else:
                            value_608 = local_t2p_l2966_87a1a1fcc1_568
                            if value_608:
                                value_610 = local_t2p_l2962_c6d30f3e06_426
                                if value_610 is None:
                                    raise PortableFault(1, None)
                                value_611 = value_610.get()
                                _stmt_stack[-1].append(value_611)
                                value_612 = (value_611._fields[3].get() if value_611._addressed & (1 << 3) else value_611._fields[3])
                                _stmt_stack[-1].append(value_612)
                                value_609 = value_612
                            else:
                                value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_613)
                                value_609 = value_613
                            value_606 = value_609
                        value_614 = local_t2p_l2946_4b03be0aed_57
                        if value_614:
                            value_616 = local_t2p_l2947_2304b6e4e7_66
                            value_615 = value_616
                        else:
                            value_617 = local_t2p_l2966_87a1a1fcc1_568
                            if value_617:
                                value_619 = local_t2p_l2962_c6d30f3e06_426
                                if value_619 is None:
                                    raise PortableFault(1, None)
                                value_620 = value_619.get()
                                _stmt_stack[-1].append(value_620)
                                value_621 = (value_620._fields[6].get() if value_620._addressed & (1 << 6) else value_620._fields[6])
                                value_618 = value_621
                            else:
                                value_618 = False
                            value_615 = value_618
                        value_622 = local_t2p_l2940_0287974719_16
                        if value_622:
                            value_624 = local_t2p_l2941_324546b1cc_25
                            value_623 = value_624
                        else:
                            value_625 = local_t2p_l2962_c6d30f3e06_426
                            if value_625 is None:
                                raise PortableFault(1, None)
                            value_626 = value_625.get()
                            _stmt_stack[-1].append(value_626)
                            value_627 = (value_626._fields[5].get() if value_626._addressed & (1 << 5) else value_626._fields[5])
                            value_623 = value_627
                        value_628 = local_t2p_l2942_6945542912_30
                        if value_628:
                            value_630 = local_t2p_l2943_946d118f9d_39
                            value_629 = value_630
                        else:
                            value_631 = local_t2p_l2962_c6d30f3e06_426
                            if value_631 is None:
                                raise PortableFault(1, None)
                            value_632 = value_631.get()
                            _stmt_stack[-1].append(value_632)
                            value_633 = (value_632._fields[7].get() if value_632._addressed & (1 << 7) else value_632._fields[7])
                            value_629 = value_633
                        value_634 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_570, value_590, value_597, value_606, value_571, value_623, value_615, value_629, value_585))
                        local_t2p_l2967_7e3f89cce7_634 = _roots.bind(_Cell(value_634))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_636 = _roots.keep(local_t2p_l2967_7e3f89cce7_634)
                    value_637 = value_636
                local_t2p_l2968_14d9bf9c0d_637 = value_637
                _roots.scopes[-1].append(local_t2p_l2968_14d9bf9c0d_637)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_639 = local_t2p_l2954_cbe89587fa_135
                value_640 = _storage._read_tag_1ace6f09ebc9cd(value_639, _roots.operands[-1])
                value_641 = value_640 == 3
                value_642 = value_641
                if value_641:
                    value_643 = local_t2p_l2957_432cc1fd51_303
                    value_644 = value_643 >= 0.0
                    value_642 = value_644
                if value_642:
                    _stmt_stack.append([])
                    try:
                        value_645 = local_t2p_l2937_830ad60c4b_0.get()
                        _stmt_stack[-1].append(value_645)
                        if value_645.tag != 7:
                            raise PortableFault(1, None)
                        value_646 = value_645._read(0)
                        _stmt_stack[-1].append(value_646)
                        value_647 = _Cell(value_646)
                        _stmt_stack[-1].append(value_647)
                        value_648 = local_t2p_l2957_432cc1fd51_303
                        value_649 = _Cell(value_648)
                        _stmt_stack[-1].append(value_649)
                        value_650 = local_t2p_l2968_14d9bf9c0d_637
                        value_651 = _Cell(value_650)
                        _stmt_stack[-1].append(value_651)
                        value_652 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0(state, value_647, value_649, value_651)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_653 = local_t2p_l2959_8b3942af24_357
                        value_654 = value_653 >= 0.0
                        if value_654:
                            try:
                                value_655 = None
                                try:
                                    value_657 = local_t2p_l2937_830ad60c4b_0.get()
                                    if value_657.tag != 7:
                                        raise PortableFault(1, None)
                                    value_658 = value_657._read(0)
                                    if value_658 is None:
                                        raise PortableFault(1, None)
                                    value_659 = value_658.get()
                                    value_660 = (value_659._fields[3].get() if value_659._addressed & (1 << 3) else value_659._fields[3])
                                    if value_660 is None:
                                        raise PortableFault(1, None)
                                    value_661 = value_660.get()
                                    value_656 = value_661
                                except PortableFault as value_662:
                                    value_655 = value_662
                                    value_656 = None
                                value_663 = local_t2p_l2959_8b3942af24_357
                                value_664 = value_663
                                if math.isnan(value_664):
                                    value_664 = 0
                                elif math.isinf(value_664):
                                    value_664 = ((1 << 64) - 1) if value_664 > 0 else 0
                                else:
                                    value_664 = int(value_664)
                                value_665 = int(value_664) & ((1 << 64) - 1)
                                value_666 = local_t2p_l2968_14d9bf9c0d_637
                                if value_655 is not None:
                                    raise value_655
                                if value_665 < 0 or value_665 >= len(value_656.cells):
                                    raise PortableFault(1, None)
                                value_656.cells[value_665].value = value_666
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_667 = local_t2p_l2937_830ad60c4b_0.get()
                                _stmt_stack[-1].append(value_667)
                                if value_667.tag != 7:
                                    raise PortableFault(1, None)
                                value_668 = value_667._read(0)
                                _stmt_stack[-1].append(value_668)
                                if value_668 is None:
                                    raise PortableFault(1, None)
                                value_669 = value_668.get()
                                _stmt_stack[-1].append(value_669)
                                value_670 = (value_669._fields[3].get() if value_669._addressed & (1 << 3) else value_669._fields[3])
                                _stmt_stack[-1].append(value_670)
                                if value_670 is None:
                                    raise PortableFault(1, None)
                                value_671 = value_670.get()
                                _stmt_stack[-1].append(value_671)
                                value_672 = local_t2p_l2968_14d9bf9c0d_637
                                value_673 = value_671.capacity
                                try:
                                    value_671.cells.append(_Cell(value_672))
                                    value_674 = len(value_671.cells)
                                    value_671.capacity = value_673 if value_674 <= value_673 else max(value_674, max(1, value_673 * 2))
                                    if value_671.capacity != value_673:
                                        value_671.owner = object()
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
                value_675 = local_t2p_l2952_3311061a24_120
                if value_675:
                    _stmt_stack.append([])
                    try:
                        value_676 = local_t2p_l2938_2c4543433e_1.get()
                        _stmt_stack[-1].append(value_676)
                        value_677 = value_676.tag
                        value_678 = value_677 == 4
                        if value_678:
                            _stmt_stack.append([])
                            try:
                                value_679 = local_t2p_l2937_830ad60c4b_0.get()
                                _stmt_stack[-1].append(value_679)
                                if value_679.tag != 7:
                                    raise PortableFault(1, None)
                                value_680 = value_679._read(0)
                                _stmt_stack[-1].append(value_680)
                                value_681 = _Cell(value_680)
                                _stmt_stack[-1].append(value_681)
                                value_682 = local_t2p_l2938_2c4543433e_1.get()
                                _stmt_stack[-1].append(value_682)
                                if value_682.tag != 4:
                                    raise PortableFault(1, None)
                                value_683 = value_682._read(0)
                                value_684 = _Cell(value_683)
                                _stmt_stack[-1].append(value_684)
                                value_685 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0(state, value_681, value_684)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_686 = local_t2p_l2944_180957de17_44
                        value_687 = value_686
                        if value_686:
                            value_688 = local_t2p_l2938_2c4543433e_1.get()
                            _stmt_stack[-1].append(value_688)
                            value_689 = value_688.tag
                            value_690 = value_689 == 4
                            value_687 = value_690
                        if value_687:
                            _stmt_stack.append([])
                            try:
                                value_691 = local_t2p_l2937_830ad60c4b_0.get()
                                _stmt_stack[-1].append(value_691)
                                if value_691.tag != 7:
                                    raise PortableFault(1, None)
                                value_692 = value_691._read(0)
                                _stmt_stack[-1].append(value_692)
                                value_693 = _Cell(value_692)
                                _stmt_stack[-1].append(value_693)
                                value_694 = local_t2p_l2938_2c4543433e_1.get()
                                _stmt_stack[-1].append(value_694)
                                if value_694.tag != 4:
                                    raise PortableFault(1, None)
                                value_695 = value_694._read(0)
                                value_696 = _Cell(value_695)
                                _stmt_stack[-1].append(value_696)
                                value_697 = local_t2p_l2945_7700bec1cd_52
                                value_698 = _Cell(value_697)
                                _stmt_stack[-1].append(value_698)
                                value_699 = unit_73e301235121.fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f(state, value_693, value_696, value_698)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_700 = local_t2p_l2946_4b03be0aed_57
                        value_701 = value_700
                        if value_700:
                            value_702 = local_t2p_l2947_2304b6e4e7_66
                            value_703 = not (value_702)
                            value_701 = value_703
                        value_704 = value_701
                        if value_701:
                            value_705 = local_t2p_l2938_2c4543433e_1.get()
                            _stmt_stack[-1].append(value_705)
                            value_706 = value_705.tag
                            value_707 = value_706 == 4
                            value_704 = value_707
                        if value_704:
                            _stmt_stack.append([])
                            try:
                                value_708 = local_t2p_l2937_830ad60c4b_0.get()
                                _stmt_stack[-1].append(value_708)
                                if value_708.tag != 7:
                                    raise PortableFault(1, None)
                                value_709 = value_708._read(0)
                                _stmt_stack[-1].append(value_709)
                                value_710 = _Cell(value_709)
                                _stmt_stack[-1].append(value_710)
                                value_711 = local_t2p_l2938_2c4543433e_1.get()
                                _stmt_stack[-1].append(value_711)
                                if value_711.tag != 4:
                                    raise PortableFault(1, None)
                                value_712 = value_711._read(0)
                                value_713 = _Cell(value_712)
                                _stmt_stack[-1].append(value_713)
                                value_714 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0(state, value_710, value_713)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                value_715 = local_t2p_l2937_830ad60c4b_0.get()
                _roots.operands[0].append(value_715)
                return value_715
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

_linked_fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7 = False
def fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7(state, local_t2p_l2983_3faeab1e86_0, local_t2p_l2984_cbe4bb373e_1):
    "Generated function: fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7"
    global _linked_fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setObjectIntegrity_343010_99d5208ce7 = True
    with state._heap.frame(state, (local_t2p_l2983_3faeab1e86_0, local_t2p_l2984_cbe4bb373e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2983_3faeab1e86_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    try:
                        value_6 = local_t2p_l2983_3faeab1e86_0.get()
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
            with _roots.heap.statement_context:
                value_7 = local_t2p_l2983_3faeab1e86_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_1ace6f09ebc9cd(value_10, _roots.operands[-1])
                value_12 = value_11 == 1
                if value_12:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l2983_3faeab1e86_0.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_proxyPreventExtensions_25_eb01a898d2(state, value_14)
                            value_16 = not (value_15)
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_17 = _Cell("'preventExtensions' on proxy: trap returned falsish")
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_17)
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
                            value_19 = local_t2p_l2983_3faeab1e86_0.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c(state, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l2985_684f23c99a_21 = _roots.bind(_Cell(value_21))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2986_928f54bfa2_22 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_24 = local_t2p_l2986_928f54bfa2_22
                                        value_25 = local_t2p_l2985_684f23c99a_21.get()
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = len(value_26.cells)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        value_29 = float(value_28)
                                        value_30 = value_24 < value_29
                                        value_31 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_31:
                                        break
                                    try:
                                        def value_32():
                                            nonlocal local_t2p_l2986_928f54bfa2_22
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_33)
                                                    local_t2p_l2987_500d4e8520_33 = value_33
                                                    _roots.scopes[-1].append(local_t2p_l2987_500d4e8520_33)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_35 = local_t2p_l2987_500d4e8520_33
                                                    value_36 = _Cell(value_35)
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = _Cell("configurable")
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = False
                                                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                                                    _stmt_stack[-1].append(value_39)
                                                    state._heap.poll()
                                                    value_40 = _Cell(value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_36, value_37, value_40)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_42 = local_t2p_l2984_cbe4bb373e_1.get()
                                                    if value_42:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_43 = local_t2p_l2983_3faeab1e86_0.get()
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = _Cell(value_43)
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = local_t2p_l2985_684f23c99a_21.get()
                                                                _stmt_stack[-1].append(value_45)
                                                                if value_45 is None:
                                                                    raise PortableFault(1, None)
                                                                value_46 = value_45.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = local_t2p_l2986_928f54bfa2_22
                                                                value_48 = value_47
                                                                if math.isnan(value_48):
                                                                    value_48 = 0
                                                                elif math.isinf(value_48):
                                                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                                                else:
                                                                    value_48 = int(value_48)
                                                                value_49 = int(value_48) & ((1 << 64) - 1)
                                                                if value_49 < 0 or value_49 >= len(value_46.cells):
                                                                    raise PortableFault(1, None)
                                                                value_50 = value_46.cells[value_49].get()
                                                                _stmt_stack[-1].append(value_50)
                                                                value_51 = _Cell(value_50)
                                                                _stmt_stack[-1].append(value_51)
                                                                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1(state, value_44, value_51)
                                                                _stmt_stack[-1].append(value_52)
                                                                local_t2p_l2988_e06f566516_52 = value_52
                                                                _roots.scopes[-1].append(local_t2p_l2988_e06f566516_52)
                                                            with _roots.heap.statement_context:
                                                                value_54 = local_t2p_l2988_e06f566516_52
                                                                value_55 = value_54.tag
                                                                value_56 = value_55 == 0
                                                                if value_56:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_57 = local_t2p_l2988_e06f566516_52
                                                                value_58 = _Cell(value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = _Cell("writable")
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_58, value_59)
                                                                if value_60:
                                                                    with _roots.heap.statement_context:
                                                                        value_61 = local_t2p_l2987_500d4e8520_33
                                                                        value_62 = _Cell(value_61)
                                                                        _stmt_stack[-1].append(value_62)
                                                                        value_63 = _Cell("writable")
                                                                        _stmt_stack[-1].append(value_63)
                                                                        value_64 = False
                                                                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                                                        _stmt_stack[-1].append(value_65)
                                                                        state._heap.poll()
                                                                        value_66 = _Cell(value_65)
                                                                        _stmt_stack[-1].append(value_66)
                                                                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_66)
                                                                else:
                                                                    pass
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_68 = local_t2p_l2983_3faeab1e86_0.get()
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = local_t2p_l2985_684f23c99a_21.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = local_t2p_l2986_928f54bfa2_22
                                                    value_73 = value_72
                                                    if math.isnan(value_73):
                                                        value_73 = 0
                                                    elif math.isinf(value_73):
                                                        value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                    else:
                                                        value_73 = int(value_73)
                                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                                    if value_74 < 0 or value_74 >= len(value_71.cells):
                                                        raise PortableFault(1, None)
                                                    value_75 = value_71.cells[value_74].get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _Cell(value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = local_t2p_l2987_500d4e8520_33
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(True)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac(state, value_69, value_76, value_78, value_79)
                                        value_32()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_81():
                                            nonlocal local_t2p_l2986_928f54bfa2_22
                                            try:
                                                value_82 = local_t2p_l2986_928f54bfa2_22
                                                value_83 = value_82 + 1.0
                                                local_t2p_l2986_928f54bfa2_22 = value_83
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_81()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_84 = local_t2p_l2983_3faeab1e86_0.get()
                            _roots.operands[0].append(value_84)
                            return value_84
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2983_3faeab1e86_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_preventObjectExtensions_3_9b44ea6cd6(state, value_86)
                value_88 = not (value_87)
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l2984_cbe4bb373e_1.get()
                        if value_89:
                            value_90 = "Cannot freeze"
                        else:
                            value_90 = "Cannot seal"
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        _roots.operands[0].append(value_92)
                        return value_92
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l2983_3faeab1e86_0.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_94)
                _stmt_stack[-1].append(value_95)
                local_t2p_l2989_ac45644fe9_95 = value_95
                _roots.scopes[-1].append(local_t2p_l2989_ac45644fe9_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_97 = local_t2p_l2983_3faeab1e86_0.get()
                if value_97.tag != 7:
                    raise PortableFault(1, None)
                value_98 = value_97._read(0)
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98.get()
                value_100 = (value_99._fields[5].get() if value_99._addressed & (1 << 5) else value_99._fields[5])
                value_101 = _storage._copy_1ace6f09ebc9cd(value_100, False)
                local_t2p_l2990_f665050296_101 = _roots.bind(_Cell(value_101))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_103 = local_t2p_l2990_f665050296_101.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _storage._read_tag_1ace6f09ebc9cd(value_103, _roots.operands[-1])
                value_105 = value_104 == 3
                if value_105:
                    try:
                        value_106 = None
                        try:
                            value_108 = local_t2p_l2990_f665050296_101.get()
                            if value_108.tag != 3:
                                raise PortableFault(1, None)
                            value_109 = value_108.cells[2].get()
                            if value_109 is None:
                                raise PortableFault(1, None)
                            value_110 = value_109.get()
                            value_107 = value_110
                        except PortableFault as value_111:
                            value_106 = value_111
                            value_107 = None
                        if value_106 is not None:
                            raise value_106
                        value_107._cell(3).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_112 = local_t2p_l2984_cbe4bb373e_1.get()
                        if value_112:
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l2983_3faeab1e86_0.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4(state, value_114)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                    local_t2p_l2991_8388de3926_115 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_117 = local_t2p_l2991_8388de3926_115
                                            value_118 = local_t2p_l2983_3faeab1e86_0.get()
                                            if value_118.tag != 7:
                                                raise PortableFault(1, None)
                                            value_119 = value_118._read(0)
                                            if value_119 is None:
                                                raise PortableFault(1, None)
                                            value_120 = value_119.get()
                                            value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                                            if value_121 is None:
                                                raise PortableFault(1, None)
                                            value_122 = value_121.get()
                                            value_123 = len(value_122.cells)
                                            value_124 = int(value_123) & ((1 << 64) - 1)
                                            value_125 = float(value_124)
                                            value_126 = value_117 < value_125
                                            value_127 = value_126
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_127:
                                            break
                                        try:
                                            def value_128():
                                                nonlocal local_t2p_l2991_8388de3926_115
                                                try:
                                                    value_129 = None
                                                    try:
                                                        value_131 = local_t2p_l2983_3faeab1e86_0.get()
                                                        if value_131.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_132 = value_131._read(0)
                                                        if value_132 is None:
                                                            raise PortableFault(1, None)
                                                        value_133 = value_132.get()
                                                        value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
                                                        if value_134 is None:
                                                            raise PortableFault(1, None)
                                                        value_135 = value_134.get()
                                                        value_136 = local_t2p_l2991_8388de3926_115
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
                                                        if value_139 is None:
                                                            raise PortableFault(1, None)
                                                        value_140 = value_139.get()
                                                        value_130 = value_140
                                                    except PortableFault as value_141:
                                                        value_129 = value_141
                                                        value_130 = None
                                                    if value_129 is not None:
                                                        raise value_129
                                                    value_130._cell(7).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_128()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_142():
                                                nonlocal local_t2p_l2991_8388de3926_115
                                                try:
                                                    value_143 = local_t2p_l2991_8388de3926_115
                                                    value_144 = value_143 + 1.0
                                                    local_t2p_l2991_8388de3926_115 = value_144
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_142()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    try:
                        value_145 = local_t2p_l2983_3faeab1e86_0.get()
                        _roots.operands[0].append(value_145)
                        return value_145
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2992_3109e5909f_145 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_147 = local_t2p_l2992_3109e5909f_145
                            value_148 = local_t2p_l2989_ac45644fe9_95
                            if value_148 is None:
                                raise PortableFault(1, None)
                            value_149 = value_148.get()
                            value_150 = len(value_149.cells)
                            value_151 = int(value_150) & ((1 << 64) - 1)
                            value_152 = float(value_151)
                            value_153 = value_147 < value_152
                            value_154 = value_153
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_154:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_155 = local_t2p_l2989_ac45644fe9_95
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    value_157 = local_t2p_l2992_3109e5909f_145
                                    value_158 = value_157
                                    if math.isnan(value_158):
                                        value_158 = 0
                                    elif math.isinf(value_158):
                                        value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                                    else:
                                        value_158 = int(value_158)
                                    value_159 = int(value_158) & ((1 << 64) - 1)
                                    if value_159 < 0 or value_159 >= len(value_156.cells):
                                        raise PortableFault(1, None)
                                    value_160 = value_156.cells[value_159].get()
                                    local_t2p_l2993_e5cea47005_160 = _roots.bind(_Cell(value_160))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_162 = local_t2p_l2990_f665050296_101.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _storage._read_tag_1ace6f09ebc9cd(value_162, _roots.operands[-1])
                                    value_164 = value_163 == 30
                                    value_165 = value_164
                                    if value_164:
                                        value_166 = local_t2p_l2993_e5cea47005_160.get()
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = value_166.tag
                                        value_168 = value_167 == 4
                                        value_165 = value_168
                                    if value_165:
                                        def value_169():
                                            nonlocal local_t2p_l2992_3109e5909f_145
                                            _stmt_stack.append([])
                                            try:
                                                value_170 = local_t2p_l2990_f665050296_101.get()
                                                _stmt_stack[-1].append(value_170)
                                                if value_170.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_171 = value_170.cells[1].get()
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = _Cell(value_171)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = local_t2p_l2993_e5cea47005_160.get()
                                                _stmt_stack[-1].append(value_173)
                                                if value_173.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_174 = value_173._read(0)
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_172, value_175)
                                                local_t2p_l2994_cd3209d387_176 = value_176
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_178 = local_t2p_l2994_cd3209d387_176
                                                value_179 = value_178 >= 0.0
                                                if value_179:
                                                    with _roots.heap.statement_context:
                                                        value_180 = local_t2p_l2990_f665050296_101.get()
                                                        _stmt_stack[-1].append(value_180)
                                                        if value_180.tag != 30:
                                                            raise PortableFault(1, None)
                                                        value_181 = value_180.cells[0].get()
                                                        _stmt_stack[-1].append(value_181)
                                                        if value_181 is None:
                                                            raise PortableFault(1, None)
                                                        value_182 = value_181.get()
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = local_t2p_l2994_cd3209d387_176
                                                        value_184 = value_183
                                                        if math.isnan(value_184):
                                                            value_184 = 0
                                                        elif math.isinf(value_184):
                                                            value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                                                        else:
                                                            value_184 = int(value_184)
                                                        value_185 = int(value_184) & ((1 << 64) - 1)
                                                        if value_185 < 0 or value_185 >= len(value_182.cells):
                                                            raise PortableFault(1, None)
                                                        value_186 = value_182.cells[value_185].get()
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _Cell(True)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_187, value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                    with _roots.heap.statement_context:
                                                        value_190 = local_t2p_l2984_cbe4bb373e_1.get()
                                                        if value_190:
                                                            with _roots.heap.statement_context:
                                                                value_191 = local_t2p_l2993_e5cea47005_160.get()
                                                                _stmt_stack[-1].append(value_191)
                                                                if value_191.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_192 = value_191._read(0)
                                                                value_193 = value_192 + ""
                                                                value_194 = "Cannot redefine property: " + value_193
                                                                value_195 = _Cell(value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_195)
                                                                _stmt_stack[-1].append(value_196)
                                                                _roots.operands[0].append(value_196)
                                                                return (value_196,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                        _forwarded = value_169()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l2983_3faeab1e86_0.get()
                                    _stmt_stack[-1].append(value_197)
                                    if value_197.tag != 7:
                                        raise PortableFault(1, None)
                                    value_198 = value_197._read(0)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = local_t2p_l2993_e5cea47005_160.get()
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_199, value_201)
                                    local_t2p_l2995_862335a8ef_202 = value_202
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_204 = local_t2p_l2995_862335a8ef_202
                                    value_205 = value_204 >= 0.0
                                    if value_205:
                                        def value_206():
                                            nonlocal local_t2p_l2992_3109e5909f_145, local_t2p_l2995_862335a8ef_202
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_207 = local_t2p_l2983_3faeab1e86_0.get()
                                                    if value_207.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_208 = value_207._read(0)
                                                    if value_208 is None:
                                                        raise PortableFault(1, None)
                                                    value_209 = value_208.get()
                                                    value_210 = (value_209._fields[3].get() if value_209._addressed & (1 << 3) else value_209._fields[3])
                                                    if value_210 is None:
                                                        raise PortableFault(1, None)
                                                    value_211 = value_210.get()
                                                    value_212 = local_t2p_l2995_862335a8ef_202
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
                                                    local_t2p_l2996_476de69057_215 = value_215
                                                    _roots.scopes[-1].append(local_t2p_l2996_476de69057_215)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_217 = local_t2p_l2984_cbe4bb373e_1.get()
                                                    value_218 = value_217
                                                    if value_217:
                                                        value_219 = local_t2p_l2996_476de69057_215
                                                        if value_219 is None:
                                                            raise PortableFault(1, None)
                                                        value_220 = value_219.get()
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = (value_220._fields[4].get() if value_220._addressed & (1 << 4) else value_220._fields[4])
                                                        value_222 = not (value_221)
                                                        value_218 = value_222
                                                    if value_218:
                                                        with _roots.heap.statement_context:
                                                            value_223 = local_t2p_l2996_476de69057_215
                                                            if value_223 is None:
                                                                raise PortableFault(1, None)
                                                            value_224 = value_223.get()
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = (value_224._fields[8].get() if value_224._addressed & (1 << 8) else value_224._fields[8])
                                                            value_226 = value_225 == ""
                                                            if value_226:
                                                                with _roots.heap.statement_context:
                                                                    value_227 = None
                                                                    try:
                                                                        value_229 = local_t2p_l2996_476de69057_215
                                                                        if value_229 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_230 = value_229.get()
                                                                        _stmt_stack[-1].append(value_230)
                                                                        value_228 = value_230
                                                                    except PortableFault as value_231:
                                                                        value_227 = value_231
                                                                        value_228 = None
                                                                    value_232 = local_t2p_l2983_3faeab1e86_0.get()
                                                                    _stmt_stack[-1].append(value_232)
                                                                    if value_232.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_233 = value_232._read(0)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = _Cell(value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = local_t2p_l2996_476de69057_215
                                                                    value_236 = _Cell(value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30583____8819dd93c5(state, value_234, value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    if value_227 is not None:
                                                                        raise value_227
                                                                    value_228._cell(1).value = value_237
                                                            else:
                                                                pass
                                                        try:
                                                            value_238 = None
                                                            try:
                                                                value_240 = local_t2p_l2996_476de69057_215
                                                                if value_240 is None:
                                                                    raise PortableFault(1, None)
                                                                value_241 = value_240.get()
                                                                value_239 = value_241
                                                            except PortableFault as value_242:
                                                                value_238 = value_242
                                                                value_239 = None
                                                            if value_238 is not None:
                                                                raise value_238
                                                            value_239._cell(6).value = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_243 = local_t2p_l2993_e5cea47005_160.get()
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = value_243.tag
                                                            value_245 = value_244 == 4
                                                            if value_245:
                                                                with _roots.heap.statement_context:
                                                                    value_246 = local_t2p_l2983_3faeab1e86_0.get()
                                                                    _stmt_stack[-1].append(value_246)
                                                                    if value_246.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_247 = value_246._read(0)
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = _Cell(value_247)
                                                                    _stmt_stack[-1].append(value_248)
                                                                    value_249 = local_t2p_l2993_e5cea47005_160.get()
                                                                    _stmt_stack[-1].append(value_249)
                                                                    if value_249.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_250 = value_249._read(0)
                                                                    value_251 = _Cell(value_250)
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_0bd6e7a3a0(state, value_248, value_251)
                                                            else:
                                                                pass
                                                    else:
                                                        pass
                                                try:
                                                    value_253 = None
                                                    try:
                                                        value_255 = local_t2p_l2996_476de69057_215
                                                        if value_255 is None:
                                                            raise PortableFault(1, None)
                                                        value_256 = value_255.get()
                                                        value_254 = value_256
                                                    except PortableFault as value_257:
                                                        value_253 = value_257
                                                        value_254 = None
                                                    if value_253 is not None:
                                                        raise value_253
                                                    value_254._cell(7).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_206()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_258 = local_t2p_l2992_3109e5909f_145
                                value_259 = value_258 + 1.0
                                local_t2p_l2992_3109e5909f_145 = value_259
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
                value_260 = local_t2p_l2983_3faeab1e86_0.get()
                _roots.operands[0].append(value_260)
                return value_260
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

_linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e = False
def fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, local_t2p_l3119_29b6ccba9a_0):
    "Generated function: fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e"
    global _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e = True
    with state._heap.frame(state, (local_t2p_l3119_29b6ccba9a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3119_29b6ccba9a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3119_29b6ccba9a_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = value_6.tag
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_9)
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
            try:
                value_11 = local_t2p_l3119_29b6ccba9a_0.get()
                _roots.operands[0].append(value_11)
                return value_11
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

def fn_t2p_rt_core_ts_objectConstruct_359956____e7979f66ce(state, local_t2p_l3155_6f830824e2_0, local_t2p_l3156_e573643a58_1):
    "Generated function: fn_t2p_rt_core_ts_objectConstruct_359956____e7979f66ce"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l3155_6f830824e2_0.get()
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3155_6f830824e2_0, local_t2p_l3156_e573643a58_1, _leaf_result))

def fn_t2p_rt_core_ts_unitsAre_370703____141cfc5f69(state, local_t2p_l3225_46a14e70c9_0, local_t2p_l3226_5037ae6c20_1, local_t2p_l3227_038c017f9f_2, local_t2p_l3228_178f1589fd_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unitsAre_370703____141cfc5f69"
    with state._heap.frame(state, (local_t2p_l3225_46a14e70c9_0, local_t2p_l3226_5037ae6c20_1, local_t2p_l3227_038c017f9f_2, local_t2p_l3228_178f1589fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l3228_178f1589fd_3.get()
                        value_6 = value_5.encode('utf-16-le')
                        def value_7(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_8 = value_7(value_6)
                        local_t2p_l3229_37f4c55120_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l3229_37f4c55120_8)
                    value_11 = value_10
                local_t2p_l3230_face99d4a9_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3230_face99d4a9_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3227_038c017f9f_2.get()
                value_14 = local_t2p_l3226_5037ae6c20_1.get()
                value_15 = value_13 - value_14
                value_16 = local_t2p_l3230_face99d4a9_11
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_15 != value_20
                if value_21:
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
                try:
                    local_t2p_l3231_c7aa039632_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l3231_c7aa039632_21
                            value_24 = local_t2p_l3230_face99d4a9_11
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
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l3225_46a14e70c9_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l3226_5037ae6c20_1.get()
                                value_34 = local_t2p_l3231_c7aa039632_21
                                value_35 = value_33 + value_34
                                value_36 = value_35
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_32.cells[value_37].get()
                                value_39 = local_t2p_l3230_face99d4a9_11
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l3231_c7aa039632_21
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
                                value_45 = value_38 != value_44
                                if value_45:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l3231_c7aa039632_21
                                value_47 = value_46 + 1.0
                                local_t2p_l3231_c7aa039632_21 = value_47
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

_linked_fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f = False
def fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f(state, local_t2p_l3232_9ee610461c_0, local_t2p_l3233_dadc03ec19_1, local_t2p_l3234_0d7bef37b3_2, local_t2p_l3235_8ad622198f_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f"
    global _linked_fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_radixInteger_371070____86870ccf1f = True
    with state._heap.frame(state, (local_t2p_l3232_9ee610461c_0, local_t2p_l3233_dadc03ec19_1, local_t2p_l3234_0d7bef37b3_2, local_t2p_l3235_8ad622198f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3233_dadc03ec19_1.get()
                value_6 = local_t2p_l3234_0d7bef37b3_2.get()
                value_7 = value_5 >= value_6
                if value_7:
                    try:
                        if 0.0 == 0.0:
                            value_8 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_8 = 0.0 / 0.0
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
            try:
                local_t2p_l3236_51ea311a8c_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_10 = local_t2p_l3233_dadc03ec19_1.get()
                    local_t2p_l3237_7843472b51_10 = value_10
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l3237_7843472b51_10
                            value_13 = local_t2p_l3234_0d7bef37b3_2.get()
                            value_14 = value_12 < value_13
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
                                value_16 = local_t2p_l3232_9ee610461c_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l3237_7843472b51_10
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
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l3235_8ad622198f_3.get()
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_digitValue_370390____e83c267063(state, value_22, value_24)
                                local_t2p_l3238_a976f5c348_25 = value_25
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l3238_a976f5c348_25
                                value_28 = value_27 < 0.0
                                if value_28:
                                    try:
                                        if 0.0 == 0.0:
                                            value_29 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_29 = 0.0 / 0.0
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
                            try:
                                value_30 = local_t2p_l3236_51ea311a8c_8
                                value_31 = local_t2p_l3235_8ad622198f_3.get()
                                value_32 = value_30 * value_31
                                value_33 = local_t2p_l3238_a976f5c348_25
                                value_34 = value_32 + value_33
                                local_t2p_l3236_51ea311a8c_8 = value_34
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
                                value_35 = local_t2p_l3237_7843472b51_10
                                value_36 = value_35 + 1.0
                                local_t2p_l3237_7843472b51_10 = value_36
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
                value_37 = local_t2p_l3236_51ea311a8c_8
                return value_37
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

_linked_fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85 = False
def fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85(state, local_t2p_l3276_4568ea5a5a_0, local_t2p_l3277_bf08cdcc57_1):
    "Generated function: fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85"
    global _linked_fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathFloor_375465____a4742e7f85 = True
    with state._heap.frame(state, (local_t2p_l3276_4568ea5a5a_0, local_t2p_l3277_bf08cdcc57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3277_bf08cdcc57_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_numberArg_375369____bd78505077(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_374827____53837ef41e(state, value_7)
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

_linked_fn_t2p_rt_core_ts_precise_378474____9a65f15daa = False
def fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, local_t2p_l3312_45632b74b8_0):
    "Generated function: fn_t2p_rt_core_ts_precise_378474____9a65f15daa"
    global _linked_fn_t2p_rt_core_ts_precise_378474____9a65f15daa, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_precise_378474____9a65f15daa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_precise_378474____9a65f15daa = True
    with state._heap.frame(state, (local_t2p_l3312_45632b74b8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l3312_45632b74b8_0.get()
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ExtendedNumber_378423____0e3bacee86(value_2, 0.0)
                        local_t2p_l3313_2444d29389_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l3313_2444d29389_3)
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

_linked_fn_t2p_rt_core_ts_productParts_378847____a6ae59004e = False
def fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, local_t2p_l3322_67e6dba040_0, local_t2p_l3323_94f13788cc_1):
    "Generated function: fn_t2p_rt_core_ts_productParts_378847____a6ae59004e"
    global _linked_fn_t2p_rt_core_ts_productParts_378847____a6ae59004e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_productParts_378847____a6ae59004e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_productParts_378847____a6ae59004e = True
    with state._heap.frame(state, (local_t2p_l3322_67e6dba040_0, local_t2p_l3323_94f13788cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3322_67e6dba040_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                local_t2p_l3324_37eb72f12d_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l3323_94f13788cc_1.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l3325_9e6930b6bb_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l3324_37eb72f12d_5
                value_12 = local_t2p_l3325_9e6930b6bb_9
                value_13 = value_11 * value_12
                local_t2p_l3326_d331f9726f_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3324_37eb72f12d_5
                value_16 = value_15 * 134217729.0
                local_t2p_l3327_91aa1147b3_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l3325_9e6930b6bb_9
                value_19 = value_18 * 134217729.0
                local_t2p_l3328_9ad2bfd0f0_19 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = local_t2p_l3327_91aa1147b3_16
                value_22 = local_t2p_l3327_91aa1147b3_16
                value_23 = local_t2p_l3324_37eb72f12d_5
                value_24 = value_22 - value_23
                value_25 = value_21 - value_24
                local_t2p_l3329_6352c0c9cb_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = local_t2p_l3328_9ad2bfd0f0_19
                value_28 = local_t2p_l3328_9ad2bfd0f0_19
                value_29 = local_t2p_l3325_9e6930b6bb_9
                value_30 = value_28 - value_29
                value_31 = value_27 - value_30
                local_t2p_l3330_5e325d9e76_31 = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = local_t2p_l3324_37eb72f12d_5
                value_34 = local_t2p_l3329_6352c0c9cb_25
                value_35 = value_33 - value_34
                local_t2p_l3331_e95f03ea3f_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = local_t2p_l3325_9e6930b6bb_9
                value_38 = local_t2p_l3330_5e325d9e76_31
                value_39 = value_37 - value_38
                local_t2p_l3332_52e6bf1c59_39 = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l3329_6352c0c9cb_25
                value_42 = local_t2p_l3330_5e325d9e76_31
                value_43 = value_41 * value_42
                value_44 = local_t2p_l3326_d331f9726f_13
                value_45 = value_43 - value_44
                value_46 = local_t2p_l3329_6352c0c9cb_25
                value_47 = local_t2p_l3332_52e6bf1c59_39
                value_48 = value_46 * value_47
                value_49 = value_45 + value_48
                value_50 = local_t2p_l3331_e95f03ea3f_35
                value_51 = local_t2p_l3330_5e325d9e76_31
                value_52 = value_50 * value_51
                value_53 = value_49 + value_52
                value_54 = local_t2p_l3331_e95f03ea3f_35
                value_55 = local_t2p_l3332_52e6bf1c59_39
                value_56 = value_54 * value_55
                value_57 = value_53 + value_56
                local_t2p_l3333_71fb1aca8e_57 = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l3326_d331f9726f_13
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l3333_71fb1aca8e_57
                value_62 = local_t2p_l3322_67e6dba040_0.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                value_65 = local_t2p_l3325_9e6930b6bb_9
                value_66 = value_64 * value_65
                value_67 = local_t2p_l3324_37eb72f12d_5
                value_68 = local_t2p_l3323_94f13788cc_1.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = value_67 * value_70
                value_72 = value_66 + value_71
                value_73 = value_61 + value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_twoSum_378541____b7cf429410(state, value_60, value_74)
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

_linked_fn_t2p_rt_core_ts_numberToString_386028____2b0ffffff3 = False
def fn_t2p_rt_core_ts_numberToString_386028____2b0ffffff3(state, local_t2p_l3397_1473bcac19_0, local_t2p_l3398_792d8bd1de_1):
    "Generated function: fn_t2p_rt_core_ts_numberToString_386028____2b0ffffff3"
    global _linked_fn_t2p_rt_core_ts_numberToString_386028____2b0ffffff3, unit_232313f05355, unit_3d0c4d3b503e, unit_4f29d38dbbfe, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_numberToString_386028____2b0ffffff3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import number_radix_df7785892e as unit_4f29d38dbbfe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_numberToString_386028____2b0ffffff3 = True
    with state._heap.frame(state, (local_t2p_l3397_1473bcac19_0, local_t2p_l3398_792d8bd1de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3397_1473bcac19_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("toString")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611(state, value_4, value_5)
                local_t2p_l3399_1233cb1172_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3398_792d8bd1de_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3400_32e76cf25c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3400_32e76cf25c_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3400_32e76cf25c_11
                value_14 = value_13.tag
                value_15 = value_14 == 0
                if value_15:
                    value_16 = 10.0
                else:
                    value_17 = local_t2p_l3400_32e76cf25c_11
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_18)
                    value_16 = value_19
                local_t2p_l3401_8f31919b13_19 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3401_8f31919b13_19
                value_22 = value_21 < 2.0
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l3401_8f31919b13_19
                    value_25 = value_24 > 36.0
                    value_23 = value_25
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("toString() radix argument must be between 2 and 36")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_30)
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
                value_32 = local_t2p_l3401_8f31919b13_19
                value_33 = value_32 == 10.0
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l3399_1233cb1172_6
                    value_36 = local_t2p_l3399_1233cb1172_6
                    value_37 = value_35 != value_36
                    value_34 = value_37
                value_38 = value_34
                if not value_34:
                    value_39 = local_t2p_l3399_1233cb1172_6
                    if 0.0 == 0.0:
                        value_40 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_40 = 1.0 / 0.0
                    value_41 = value_39 == value_40
                    value_38 = value_41
                value_42 = value_38
                if not value_38:
                    value_43 = local_t2p_l3399_1233cb1172_6
                    value_44 = -(1.0)
                    if 0.0 == 0.0:
                        value_45 = float('nan') if value_44 == 0.0 or math.isnan(value_44) else math.copysign(float('inf'), value_44 * math.copysign(1.0, 0.0))
                    else:
                        value_45 = value_44 / 0.0
                    value_46 = value_43 == value_45
                    value_42 = value_46
                value_47 = value_42
                if not value_42:
                    value_48 = local_t2p_l3399_1233cb1172_6
                    value_49 = value_48 == 0.0
                    value_47 = value_49
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l3399_1233cb1172_6
                        value_51 = value_50
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        state._heap.poll()
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        state._heap.poll()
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
                value_57 = local_t2p_l3399_1233cb1172_6
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l3401_8f31919b13_19
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_4f29d38dbbfe.fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3(state, value_58, value_60)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                _stmt_stack[-1].append(value_63)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0 = False
def fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0(state, local_t2p_l3424_d24daca6a5_0, local_t2p_l3425_330ce8f53c_1):
    "Generated function: fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0"
    global _linked_fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_numberCall_388447____cb89795bf0 = True
    with state._heap.frame(state, (local_t2p_l3424_d24daca6a5_0, local_t2p_l3425_330ce8f53c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3425_330ce8f53c_1.get()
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
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3425_330ce8f53c_1.get()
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
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("number")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l3426_51c0f60b32_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3426_51c0f60b32_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3426_51c0f60b32_18
                value_21 = value_20.tag
                value_22 = value_21 == 8
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l3426_51c0f60b32_18
                        if value_23.tag != 8:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(0)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a(state, value_25)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l3426_51c0f60b32_18
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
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

_linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d = False
def fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, local_t2p_l3440_f3d3d34c4e_0, local_t2p_l3441_0678027da0_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d"
    global _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d = True
    with state._heap.frame(state, (local_t2p_l3440_f3d3d34c4e_0, local_t2p_l3441_0678027da0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3441_0678027da0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3441_0678027da0_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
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
                value_10 = local_t2p_l3440_f3d3d34c4e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3441_0678027da0_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l3442_1323d90cc9_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l3442_1323d90cc9_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3(state, value_11, value_13, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_destructureState_397832___f097802045 = False
def fn_t2p_rt_core_ts_destructureState_397832___f097802045(state, local_t2p_l3479_a63f242e84_0):
    "Generated function: fn_t2p_rt_core_ts_destructureState_397832___f097802045"
    global _linked_fn_t2p_rt_core_ts_destructureState_397832___f097802045, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_destructureState_397832___f097802045:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_destructureState_397832___f097802045 = True
    with state._heap.frame(state, (local_t2p_l3479_a63f242e84_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3479_a63f242e84_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l3479_a63f242e84_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l3480_6338e68385_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l3480_6338e68385_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3480_6338e68385_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 29
                            if value_13:
                                try:
                                    value_14 = local_t2p_l3480_6338e68385_9
                                    if value_14.tag != 29:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.cells[0].get()
                                    _roots.operands[0].append(value_15)
                                    return value_15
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
                value_16 = _Cell("t2p: missing private destructuring record")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_16)
                _stmt_stack[-1].append(value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13396____e036c8a757(value_18, 0.0, 0.0, True)
                        local_t2p_l3481_3b3fd71662_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l3481_3b3fd71662_19)
                    value_22 = value_21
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

_linked_fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b = False
def fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, local_t2p_l3498_c54e159bfa_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b"
    global _linked_fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b = True
    with state._heap.frame(state, (local_t2p_l3498_c54e159bfa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3498_c54e159bfa_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_core_ts_destructureState_397832___f097802045(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l3499_8388715c64_4 = value_4
                _roots.scopes[-1].append(local_t2p_l3499_8388715c64_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3499_8388715c64_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                    value_13 = local_t2p_l3499_8388715c64_4
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_11 is not None:
                    raise value_11
                value_12._cell(0).value = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l3499_8388715c64_4
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                if value_17 is not None:
                    raise value_17
                value_18._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936 = False
def fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936(state, local_t2p_l3554_884b109c2d_0, local_t2p_l3555_e1c9dee67b_1, local_t2p_l3556_609aa072bd_2, local_t2p_l3557_9f20ba3c7f_3, local_t2p_l3558_f02ceb81fd_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936"
    global _linked_fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936 = True
    with state._heap.frame(state, (local_t2p_l3554_884b109c2d_0, local_t2p_l3555_e1c9dee67b_1, local_t2p_l3556_609aa072bd_2, local_t2p_l3557_9f20ba3c7f_3, local_t2p_l3558_f02ceb81fd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3554_884b109c2d_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    state._heap.poll()
                    value_10 = value_11
                else:
                    value_12 = local_t2p_l3554_884b109c2d_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l3557_9f20ba3c7f_3.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l3558_f02ceb81fd_4.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_14, value_16, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_10 = value_19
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

_linked_fn_t2p_rt_core_ts_mapClassCache_14732___ini_301a605d83 = False
def fn_t2p_rt_core_ts_mapClassCache_14732___ini_301a605d83(state):
    "Generated function: fn_t2p_rt_core_ts_mapClassCache_14732___ini_301a605d83"
    global _linked_fn_t2p_rt_core_ts_mapClassCache_14732___ini_301a605d83, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClassCache_14732___ini_301a605d83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClassCache_14732___ini_301a605d83 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_stringGlobalCache_15051___55498a181a = False
def fn_t2p_rt_core_ts_stringGlobalCache_15051___55498a181a(state):
    "Generated function: fn_t2p_rt_core_ts_stringGlobalCache_15051___55498a181a"
    global _linked_fn_t2p_rt_core_ts_stringGlobalCache_15051___55498a181a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringGlobalCache_15051___55498a181a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringGlobalCache_15051___55498a181a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_f356dc3e8b = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_f356dc3e8b(state):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_f356dc3e8b"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_f356dc3e8b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_f356dc3e8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_f356dc3e8b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc = False
def fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc(state):
    "Generated function: fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc"
    global _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_enumerationBooleanPrototy_05c09643bc = True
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
                value_5 = False
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
                _stmt_stack[-1].append(value_6)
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

def fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__bdd145c9ed(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148244__bdd145c9ed"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 16777216.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe = False
def fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe"
    global _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe, unit_8bbb157562b1, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsObjectToStringMethod_26_8529332dbe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("toString")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(0.0)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_3()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_1, value_2, value_5)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f = False
def fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_272576_done___ini_398873d43f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_272576____178a82d23c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e = False
def fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273362_done___ini_1819a4b00e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273362____655596a9df(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6 = False
def fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_273566_done___ini_e9b8a02fd6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_273566____4a96766ad0(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24 = False
def fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_273662_done___ini_a4bf8f5b24 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273662____fe2471ec81(state)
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

_linked_fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391 = False
def fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391(state):
    "Generated function: fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391"
    global _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setIteratorPrototype_2753_a611db6391 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_2)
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

_linked_fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5 = False
def fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5"
    global _linked_fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_realmHostRelease_401693___17840e56f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a(state)
                    def clone():
                        return value_1()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_emptyRealmJob_401774____db237b064a), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92 = False
def fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_405593_done___ini_c216665e92 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_405593____11dd042a35(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226 = False
def fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226"
    global _linked_fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_406050_done___ini_e9c274c226 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_406050____09bf35d78e(state)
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
