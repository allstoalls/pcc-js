# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1 = False
def fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2):
    "Generated function: fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1"
    global _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l47_e24738c294_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l48_6e13c3f6c3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_9, value_11, value_13)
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

_linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1 = False
def fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2):
    "Generated function: fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1"
    global _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1, unit_10a897eda7c4, unit_232313f05355, unit_276a81d31fb4, unit_3709fadcad49, unit_65cf4c55b078, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b5e5486ca7f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1 = True
    with state._heap.frame(state, (local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l161_56399994a4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l164_eedf7b2887_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l165_e9f40e69ab_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_10 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l161_56399994a4_0.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell("resolve")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l166_17780fbaaa_15 = _roots.bind(_Cell(value_15))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l166_17780fbaaa_15.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_18)
                                value_20 = not (value_19)
                                if value_20:
                                    _stmt_stack.append([])
                                    try:
                                        value_21 = _Cell("Promise resolve is not callable")
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                                        _stmt_stack[-1].append(value_22)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l162_8080691cd2_1.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(0.0)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l165_e9f40e69ab_8.value = value_28
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_29 = _Vector([], 0)
                                        local_t2p_l167_539316a31d_29 = _roots.bind(_Cell(value_29))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_31 = _roots.keep(local_t2p_l167_539316a31d_29)
                                    value_32 = value_31
                                local_t2p_l168_b0cb593167_32 = _roots.bind(_Cell(value_32))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_34 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(1.0)
                                        local_t2p_l169_cfb1510321_34 = _roots.bind(_Cell(value_34))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_36 = _roots.keep(local_t2p_l169_cfb1510321_34)
                                    value_37 = value_36
                                local_t2p_l170_ee05324780_37 = _roots.bind(_Cell(value_37))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l165_e9f40e69ab_8.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(0.0)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_40, value_41)
                                local_t2p_l171_a234491217_42 = value_42
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_44 = local_t2p_l171_a234491217_42
                                        value_45 = value_44 >= 0.0
                                        value_46 = value_45
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_46:
                                        break
                                    try:
                                        def value_47():
                                            nonlocal local_t2p_l171_a234491217_42
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_48 = local_t2p_l165_e9f40e69ab_8.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l171_a234491217_42
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_49, value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    local_t2p_l172_329f1406cf_52 = value_52
                                                    _roots.scopes[-1].append(local_t2p_l172_329f1406cf_52)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_54 = local_t2p_l168_b0cb593167_32.get()
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    value_56 = len(value_55.cells)
                                                    value_57 = int(value_56) & ((1 << 64) - 1)
                                                    value_58 = float(value_57)
                                                    local_t2p_l173_06567c6827_58 = value_58
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_60 = local_t2p_l168_b0cb593167_32.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    if value_60 is None:
                                                        raise PortableFault(1, None)
                                                    value_61 = value_60.get()
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = value_61.capacity
                                                    try:
                                                        value_61.cells.append(_Cell(value_62))
                                                        value_64 = len(value_61.cells)
                                                        value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                                        if value_61.capacity != value_63:
                                                            value_61.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_65 = None
                                                    try:
                                                        value_67 = local_t2p_l170_ee05324780_37.get()
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        value_66 = value_68
                                                    except PortableFault as value_69:
                                                        value_65 = value_69
                                                        value_66 = None
                                                    value_70 = local_t2p_l170_ee05324780_37.get()
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                                    value_73 = value_72 + 1.0
                                                    if value_65 is not None:
                                                        raise value_65
                                                    value_66._cell(0).value = value_73
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_74 = local_t2p_l166_17780fbaaa_15.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = local_t2p_l161_56399994a4_0.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_78 = local_t2p_l172_329f1406cf_52
                                                            value_79 = _Cell(value_78)
                                                            value_80 = _Vector([value_79], 1)
                                                            local_t2p_l174_40543aba3e_80 = _roots.bind(_Cell(value_80))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_82 = _roots.keep(local_t2p_l174_40543aba3e_80)
                                                        value_83 = value_82
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_75, value_77, value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    local_t2p_l175_9a4619eb6b_85 = value_85
                                                    _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_85)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_87 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(False)
                                                            local_t2p_l176_e12fe5541c_87 = _roots.bind(_Cell(value_87))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_89 = _roots.keep(local_t2p_l176_e12fe5541c_87)
                                                        value_90 = value_89
                                                    local_t2p_l177_6943ff4e80_90 = value_90
                                                    _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_90)
                                                with _roots.heap.statement_context:
                                                    value_92 = local_t2p_l163_2b47db7f96_2.get()
                                                    value_93 = value_92 == 1.0
                                                    value_94 = value_93
                                                    if not value_93:
                                                        value_95 = local_t2p_l163_2b47db7f96_2.get()
                                                        value_96 = value_95 == 3.0
                                                        value_94 = value_96
                                                    if value_94:
                                                        value_98 = local_t2p_l164_eedf7b2887_6.get()
                                                        _stmt_stack[-1].append(value_98)
                                                        if value_98 is None:
                                                            raise PortableFault(1, None)
                                                        value_99 = value_98.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                                                        _stmt_stack[-1].append(value_100)
                                                        value_97 = value_100
                                                    else:
                                                        value_101 = _Cell("")
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = local_t2p_l163_2b47db7f96_2.get()
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = local_t2p_l164_eedf7b2887_6.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l168_b0cb593167_32.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = local_t2p_l170_ee05324780_37.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = local_t2p_l173_06567c6827_58
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = local_t2p_l177_6943ff4e80_90
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        def value_115(capture0, capture1, capture2, capture3, capture4, capture5):
                                                            def invoke(argument6, argument7):
                                                                return unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_116 = capture0.get()
                                                                value_117 = _Cell(value_116)
                                                                value_118 = capture1.get()
                                                                value_119 = _Cell(value_118)
                                                                value_120 = capture2.get()
                                                                value_121 = _Cell(value_120)
                                                                value_122 = capture3.get()
                                                                value_123 = _Cell(value_122)
                                                                value_124 = capture4.get()
                                                                value_125 = _Cell(value_124)
                                                                value_126 = capture5.get()
                                                                value_127 = _Cell(value_126)
                                                                return value_115(value_117, value_119, value_121, value_123, value_125, value_127)
                                                            return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                        value_128 = _roots.keep(value_115(value_104, value_106, value_108, value_110, value_112, value_114))
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_101, value_102, value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_97 = value_130
                                                    local_t2p_l178_3fae759af4_130 = value_97
                                                    _roots.scopes[-1].append(local_t2p_l178_3fae759af4_130)
                                                with _roots.heap.statement_context:
                                                    value_132 = local_t2p_l163_2b47db7f96_2.get()
                                                    value_133 = value_132 == 0.0
                                                    value_134 = value_133
                                                    if not value_133:
                                                        value_135 = local_t2p_l163_2b47db7f96_2.get()
                                                        value_136 = value_135 == 1.0
                                                        value_134 = value_136
                                                    if value_134:
                                                        value_138 = local_t2p_l164_eedf7b2887_6.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        if value_138 is None:
                                                            raise PortableFault(1, None)
                                                        value_139 = value_138.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = (value_139._fields[2].get() if value_139._addressed & (1 << 2) else value_139._fields[2])
                                                        _stmt_stack[-1].append(value_140)
                                                        value_137 = value_140
                                                    else:
                                                        value_141 = _Cell("")
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = local_t2p_l163_2b47db7f96_2.get()
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = local_t2p_l164_eedf7b2887_6.get()
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = _Cell(value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = local_t2p_l168_b0cb593167_32.get()
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = local_t2p_l170_ee05324780_37.get()
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _Cell(value_149)
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = local_t2p_l173_06567c6827_58
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l177_6943ff4e80_90
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        def value_155(capture0, capture1, capture2, capture3, capture4, capture5):
                                                            def invoke(argument6, argument7):
                                                                return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                                            def clone():
                                                                value_156 = capture0.get()
                                                                value_157 = _Cell(value_156)
                                                                value_158 = capture1.get()
                                                                value_159 = _Cell(value_158)
                                                                value_160 = capture2.get()
                                                                value_161 = _Cell(value_160)
                                                                value_162 = capture3.get()
                                                                value_163 = _Cell(value_162)
                                                                value_164 = capture4.get()
                                                                value_165 = _Cell(value_164)
                                                                value_166 = capture5.get()
                                                                value_167 = _Cell(value_166)
                                                                return value_155(value_157, value_159, value_161, value_163, value_165, value_167)
                                                            return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                        value_168 = _roots.keep(value_155(value_144, value_146, value_148, value_150, value_152, value_154))
                                                        value_169 = _Cell(value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_141, value_142, value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_137 = value_170
                                                    local_t2p_l179_3f91bb9e57_170 = value_137
                                                    _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_170)
                                                with _roots.heap.statement_context:
                                                    value_172 = local_t2p_l175_9a4619eb6b_85
                                                    value_173 = _Cell(value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell("then")
                                                    _stmt_stack[-1].append(value_174)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_175 = local_t2p_l178_3fae759af4_130
                                                            value_176 = _Cell(value_175)
                                                            value_177 = local_t2p_l179_3f91bb9e57_170
                                                            value_178 = _Cell(value_177)
                                                            value_179 = _Vector([value_176, value_178], 2)
                                                            local_t2p_l180_1b5db7117d_179 = _roots.bind(_Cell(value_179))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_181 = _roots.keep(local_t2p_l180_1b5db7117d_179)
                                                        value_182 = value_181
                                                    value_183 = _Cell(value_182)
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_173, value_174, value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                _stmt_stack.append([])
                                                try:
                                                    value_185 = local_t2p_l165_e9f40e69ab_8.get()
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = _Cell(value_185)
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = local_t2p_l171_a234491217_42
                                                    value_188 = value_187 + 1.0
                                                    value_189 = _Cell(value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_186, value_189)
                                                    local_t2p_l171_a234491217_42 = value_190
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_47()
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
                                value_191 = local_t2p_l163_2b47db7f96_2.get()
                                value_192 = value_191 == 3.0
                                if value_192:
                                    try:
                                        value_193 = None
                                        try:
                                            value_195 = local_t2p_l170_ee05324780_37.get()
                                            if value_195 is None:
                                                raise PortableFault(1, None)
                                            value_196 = value_195.get()
                                            value_194 = value_196
                                        except PortableFault as value_197:
                                            value_193 = value_197
                                            value_194 = None
                                        value_198 = local_t2p_l170_ee05324780_37.get()
                                        if value_198 is None:
                                            raise PortableFault(1, None)
                                        value_199 = value_198.get()
                                        value_200 = (value_199._fields[0].get() if value_199._addressed & (1 << 0) else value_199._fields[0])
                                        value_201 = value_200 - 1.0
                                        if value_193 is not None:
                                            raise value_193
                                        value_194._cell(0).value = value_201
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_202 = local_t2p_l170_ee05324780_37.get()
                                        _stmt_stack[-1].append(value_202)
                                        if value_202 is None:
                                            raise PortableFault(1, None)
                                        value_203 = value_202.get()
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                                        value_205 = value_204 == 0.0
                                        if value_205:
                                            def value_206():
                                                nonlocal local_t2p_l171_a234491217_42
                                                _stmt_stack.append([])
                                                try:
                                                    value_207 = local_t2p_l168_b0cb593167_32.get()
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = _Cell(value_207)
                                                    _stmt_stack[-1].append(value_208)
                                                    value_209 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell(value_209)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_210)
                                                    _stmt_stack[-1].append(value_211)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_206()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                        value_212 = local_t2p_l163_2b47db7f96_2.get()
                                        value_213 = value_212 != 1.0
                                        if value_213:
                                            def value_214():
                                                nonlocal local_t2p_l171_a234491217_42
                                                _stmt_stack.append([])
                                                try:
                                                    value_215 = local_t2p_l164_eedf7b2887_6.get()
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = local_t2p_l168_b0cb593167_32.get()
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = local_t2p_l170_ee05324780_37.get()
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = local_t2p_l163_2b47db7f96_2.get()
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_3709fadcad49.fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, value_216, value_218, value_220, value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                except (_Return, _Thrown) as _stmt_error:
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
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l181_d33c509333_223 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_225 = None
                                    try:
                                        try:
                                            def value_227():
                                                _stmt_stack.append([])
                                                try:
                                                    value_228 = local_t2p_l165_e9f40e69ab_8.get()
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_229)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_227()
                                        except _Thrown as value_226:
                                            if value_226.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l182_cadb927072_230 = _roots.bind(_Cell(value_226.value))
                                            else:
                                                raise
                                    except BaseException as value_226:
                                        value_225 = value_226
                                    if not isinstance(value_225, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_225):
                                                pass
                                        except BaseException as value_226:
                                            value_225 = value_226
                                    if value_225 is not None:
                                        raise value_225
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_232 = local_t2p_l164_eedf7b2887_6.get()
                                    _stmt_stack[-1].append(value_232)
                                    if value_232 is None:
                                        raise PortableFault(1, None)
                                    value_233 = value_232.get()
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = (value_233._fields[2].get() if value_233._addressed & (1 << 2) else value_233._fields[2])
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_238 = local_t2p_l181_d33c509333_223.get()
                                            value_239 = _Cell(value_238)
                                            value_240 = _Vector([value_239], 1)
                                            local_t2p_l183_c8ce4b4dfb_240 = _roots.bind(_Cell(value_240))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_242 = _roots.keep(local_t2p_l183_c8ce4b4dfb_240)
                                        value_243 = value_242
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_235, value_237, value_244)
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
                        else:
                            raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            _stmt_stack.append([])
            try:
                value_246 = local_t2p_l164_eedf7b2887_6.get()
                _stmt_stack[-1].append(value_246)
                if value_246 is None:
                    raise PortableFault(1, None)
                value_247 = value_246.get()
                _stmt_stack[-1].append(value_247)
                value_248 = (value_247._fields[0].get() if value_247._addressed & (1 << 0) else value_247._fields[0])
                _stmt_stack[-1].append(value_248)
                raise _Return(value_248)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140 = False
def fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140"
    global _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140, unit_10a897eda7c4, unit_4f0fc2f83cfb, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l207_f203ca8f52_0 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = local_t2p_l207_f203ca8f52_0
                            value_3 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                            if value_3 is None:
                                raise PortableFault(1, None)
                            value_4 = value_3.get()
                            value_5 = len(value_4.cells)
                            value_6 = int(value_5) & ((1 << 64) - 1)
                            value_7 = float(value_6)
                            value_8 = value_2 < value_7
                            value_9 = value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_9:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.get()
                                    if value_10 is None:
                                        raise PortableFault(1, None)
                                    value_11 = value_10.get()
                                    value_12 = local_t2p_l207_f203ca8f52_0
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
                                    local_t2p_l208_22c452a454_15 = _roots.bind(_Cell(value_15))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_17 = local_t2p_l208_22c452a454_15.get()
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = value_17.tag
                                    value_19 = value_18 == 7
                                    if value_19:
                                        def value_20():
                                            nonlocal local_t2p_l207_f203ca8f52_0
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_21 = local_t2p_l208_22c452a454_15.get()
                                                    if value_21.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_22 = value_21._read(0)
                                                    if value_22 is None:
                                                        raise PortableFault(1, None)
                                                    value_23 = value_22.get()
                                                    value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                                                    value_25 = _storage._copy_1ace6f09ebc9cd(value_24, False)
                                                    local_t2p_l209_724b6680cc_25 = value_25
                                                    _roots.scopes[-1].append(local_t2p_l209_724b6680cc_25)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_27 = local_t2p_l209_724b6680cc_25
                                                    value_28 = _storage._read_tag_1ace6f09ebc9cd(value_27, _roots.operands[-1])
                                                    value_29 = value_28 == 23
                                                    value_30 = value_29
                                                    if value_29:
                                                        value_31 = local_t2p_l209_724b6680cc_25
                                                        if value_31.tag != 23:
                                                            raise PortableFault(1, None)
                                                        value_32 = value_31.cells[0].get()
                                                        _stmt_stack[-1].append(value_32)
                                                        if value_32 is None:
                                                            raise PortableFault(1, None)
                                                        value_33 = value_32.get()
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                                        value_35 = not (value_34)
                                                        value_30 = value_35
                                                    if value_30:
                                                        with _roots.heap.statement_context:
                                                            value_36 = local_t2p_l209_724b6680cc_25
                                                            if value_36.tag != 23:
                                                                raise PortableFault(1, None)
                                                            value_37 = value_36.cells[0].get()
                                                            _stmt_stack[-1].append(value_37)
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            _stmt_stack[-1].append(value_38)
                                                            value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                                            _stmt_stack[-1].append(value_39)
                                                            value_40 = _Cell(value_39)
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f(state, value_40)
                                                            value_42 = "t2p: unhandled Promise rejection diagnostics and process hooks are not translated yet (reason: " + value_41
                                                            value_43 = value_42 + ")"
                                                            value_44 = _Cell(value_43)
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_44)
                                                            _stmt_stack[-1].append(value_45)
                                                    else:
                                                        pass
                                        value_20()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_46 = local_t2p_l207_f203ca8f52_0
                                value_47 = value_46 + 1.0
                                local_t2p_l207_f203ca8f52_0 = value_47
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
                with _roots.heap.scope_context:
                    try:
                        value_48 = _Vector([], 0)
                        local_t2p_l210_0f00f135c2_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l210_0f00f135c2_48)
                    value_51 = value_50
                state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.value = value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e = False
def fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke():
                        return fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140(state)
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallJobFinalizer_402_8285c2ea95(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a = False
def fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a, unit_b5e5486ca7f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a = True
    with state._heap.frame(state, (local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l234_99f8724dff_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7:
                    try:
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l234_99f8724dff_1.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l233_e0ea624ee3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l236_fe30b3e5b5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5(state, value_15, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c = False
def fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, local_t2p_l240_b2de68daa3_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c, unit_276a81d31fb4, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c = True
    with state._heap.frame(state, (local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, local_t2p_l240_b2de68daa3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l238_82cc8a8f4f_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7:
                    try:
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l238_82cc8a8f4f_1.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l237_c486ecb3d7_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l240_b2de68daa3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_15, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3"
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3, unit_83e9fd0f714b, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3 = True
    with state._heap.frame(state, (local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l269_2fffba3d24_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l270_e75ef8568a_8 = value_8
                _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l267_652bd99482_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l271_bf8de92c10_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l271_bf8de92c10_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l272_de3e04135b_19 = value_19
                _roots.scopes[-1].append(local_t2p_l272_de3e04135b_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l266_fee92970db_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l272_de3e04135b_19
                        value_24 = _Cell(value_23)
                        value_25 = _Vector([value_24], 1)
                        local_t2p_l273_599ca134c8_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l273_599ca134c8_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_22, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l274_814c01004e_30 = value_30
                _roots.scopes[-1].append(local_t2p_l274_814c01004e_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(0.0)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l270_e75ef8568a_8
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0):
                    def invoke(argument1, argument2):
                        return unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_37 = capture0.get()
                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                        value_39 = _Cell(value_38)
                        return value_36(value_39)
                    return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943), (state, capture0,))
                value_40 = _roots.keep(value_36(value_35))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_32, value_33, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l275_13f950b6f8_42 = value_42
                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l274_814c01004e_30
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("then")
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l275_13f950b6f8_42
                        value_48 = _Cell(value_47)
                        value_49 = _Vector([value_48], 1)
                        local_t2p_l276_55f02fefb6_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l276_55f02fefb6_49)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_45, value_46, value_53)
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
