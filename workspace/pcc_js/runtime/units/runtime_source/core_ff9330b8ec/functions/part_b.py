# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7 = False
def fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1):
    "Generated function: fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7"
    global _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_52087426b7 = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l77_93acd82ba8_1.get()
                value_4 = value_3 == ""
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: an unproved prototype needs its provider identity")
                        _stmt_stack[-1].append(value_5)
                        value_6 = fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540(state, value_5)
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
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_1ace6f09ebc9cd(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l78_74f2c69a00_12 = value_12
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l78_74f2c69a00_12
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l77_93acd82ba8_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(1).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l78_74f2c69a00_12
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540 = False
def fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540(state, local_t2p_l79_e582939d8a_0):
    "Generated function: fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540"
    global _linked_fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFaultObject_17536____c9366b7540 = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l79_e582939d8a_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
                _stmt_stack[-1].append(value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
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

_linked_fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d = False
def fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d"
    global _linked_fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d = True
    with state._heap.frame(state, (local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l242_b6edf2537f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l243_ca8ea9adc4_1.get()
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                state._heap.poll()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l244_a1c0e986e2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l245_2dbae27358_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l246_0cb76d6b74_4.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_defineAccessorKey_34592___cb707f08f8(state, value_7, value_11, value_13, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5 = False
def fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5"
    global _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5 = True
    with state._heap.frame(state, (local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l323_ed570822ba_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l326_c078a6d1d4_3.get()
                        value_9 = not (value_8)
                        value_10 = value_9
                        if value_9:
                            value_11 = local_t2p_l323_ed570822ba_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = value_11.tag
                            value_13 = value_12 != 0
                            value_10 = value_13
                        value_14 = value_10
                        if value_10:
                            value_15 = local_t2p_l323_ed570822ba_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = value_15.tag
                            value_17 = value_16 != 1
                            value_14 = value_17
                        if value_14:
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
                        value_18 = local_t2p_l323_ed570822ba_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = value_18.tag
                        value_20 = value_19 == 0
                        value_21 = value_20
                        if not value_20:
                            value_22 = local_t2p_l323_ed570822ba_0.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = value_22.tag
                            value_24 = value_23 == 1
                            value_21 = value_24
                        if value_21:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l323_ed570822ba_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l324_b4cf9a5979_1.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(False)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_nullishPropertyError_3520_eae5e68b6c(state, value_26, value_28, value_29)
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
                        value_31 = local_t2p_l323_ed570822ba_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_32)
                        value_34 = "Cannot set properties of " + value_33
                        value_35 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_36)
                        value_38 = value_37 + "')"
                        value_39 = " (setting '" + value_38
                        value_40 = value_34 + value_39
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_41)
                        _stmt_stack[-1].append(value_42)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l323_ed570822ba_0.get()
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                value_47 = _storage._copy_1ace6f09ebc9cd(value_46, False)
                local_t2p_l327_e6eb69a503_47 = _roots.bind(_Cell(value_47))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l327_e6eb69a503_47.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._read_tag_1ace6f09ebc9cd(value_49, _roots.operands[-1])
                value_51 = value_50 == 1
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l323_ed570822ba_0.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l325_70cef00322_2.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l323_ed570822ba_0.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l326_c078a6d1d4_3.get()
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1(state, value_53, value_55, value_57, value_59, value_61)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l327_e6eb69a503_47.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._read_tag_1ace6f09ebc9cd(value_63, _roots.operands[-1])
                value_65 = value_64 == 36
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l324_b4cf9a5979_1.get()
                    _stmt_stack[-1].append(value_67)
                    value_68 = value_67.tag
                    value_69 = value_68 == 4
                    value_66 = value_69
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_70)
                        if value_70.tag != 4:
                            raise PortableFault(1, None)
                        value_71 = value_70._read(0)
                        value_72 = "Failed to set a named property '" + value_71
                        value_73 = value_72 + "' on 'WindowProperties': Named property setter is not supported."
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_74)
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
                value_76 = local_t2p_l327_e6eb69a503_47.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _storage._read_tag_1ace6f09ebc9cd(value_76, _roots.operands[-1])
                value_78 = value_77 == 16
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l327_e6eb69a503_47.get()
                        _stmt_stack[-1].append(value_79)
                        if value_79.tag != 16:
                            raise PortableFault(1, None)
                        value_80 = value_79.cells[1].get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l325_70cef00322_2.get()
                        _stmt_stack[-1].append(value_82)
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_83 = value_80.invoke(value_81, value_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l327_e6eb69a503_47.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _storage._read_tag_1ace6f09ebc9cd(value_84, _roots.operands[-1])
                value_86 = value_85 == 33
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l327_e6eb69a503_47.get()
                        _stmt_stack[-1].append(value_87)
                        if value_87.tag != 33:
                            raise PortableFault(1, None)
                        value_88 = value_87.cells[0].get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_89, value_91)
                        local_t2p_l328_670452ffce_92 = value_92
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l328_670452ffce_92
                        value_95 = -(2.0)
                        value_96 = value_94 != value_95
                        if value_96:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l327_e6eb69a503_47.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97.tag != 33:
                                    raise PortableFault(1, None)
                                value_98 = value_97.cells[0].get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l328_670452ffce_92
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = local_t2p_l325_70cef00322_2.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_73e301235121.fn_t2p_rt_core_ts_viewWrite_52654____05ef34ef3f(state, value_99, value_101, value_103)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l327_e6eb69a503_47.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _storage._read_tag_1ace6f09ebc9cd(value_105, _roots.operands[-1])
                value_107 = value_106 == 30
                value_108 = value_107
                if value_107:
                    value_109 = local_t2p_l324_b4cf9a5979_1.get()
                    _stmt_stack[-1].append(value_109)
                    value_110 = value_109.tag
                    value_111 = value_110 == 4
                    value_108 = value_111
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l326_c078a6d1d4_3.get()
                        value_113 = not (value_112)
                        if value_113:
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
                        value_114 = local_t2p_l327_e6eb69a503_47.get()
                        _stmt_stack[-1].append(value_114)
                        if value_114.tag != 30:
                            raise PortableFault(1, None)
                        value_115 = value_114.cells[1].get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_117)
                        if value_117.tag != 4:
                            raise PortableFault(1, None)
                        value_118 = value_117._read(0)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_116, value_119)
                        value_121 = value_120 < 0.0
                        if value_121:
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l324_b4cf9a5979_1.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_123)
                                value_125 = value_124 + ", object is not extensible"
                                value_126 = "Cannot add property " + value_125
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_127)
                                _stmt_stack[-1].append(value_128)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_129 = local_t2p_l324_b4cf9a5979_1.get()
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_130)
                                value_132 = value_131 + "' of object '[object Module]'"
                                value_133 = "Cannot assign to read only property '" + value_132
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_134)
                                _stmt_stack[-1].append(value_135)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l327_e6eb69a503_47.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _storage._read_tag_1ace6f09ebc9cd(value_136, _roots.operands[-1])
                value_138 = value_137 == 3
                value_139 = value_138
                if value_138:
                    value_140 = local_t2p_l324_b4cf9a5979_1.get()
                    _stmt_stack[-1].append(value_140)
                    value_141 = value_140.tag
                    value_142 = value_141 == 4
                    value_139 = value_142
                if value_139:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l324_b4cf9a5979_1.get()
                        _stmt_stack[-1].append(value_143)
                        if value_143.tag != 4:
                            raise PortableFault(1, None)
                        value_144 = value_143._read(0)
                        value_145 = value_144 == "length"
                        if value_145:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l327_e6eb69a503_47.get()
                                _stmt_stack[-1].append(value_146)
                                if value_146.tag != 3:
                                    raise PortableFault(1, None)
                                value_147 = value_146.cells[2].get()
                                _stmt_stack[-1].append(value_147)
                                if value_147 is None:
                                    raise PortableFault(1, None)
                                value_148 = value_147.get()
                                _stmt_stack[-1].append(value_148)
                                value_149 = (value_148._fields[4].get() if value_148._addressed & (1 << 4) else value_148._fields[4])
                                value_150 = not (value_149)
                                if value_150:
                                    with _roots.heap.statement_context:
                                        value_151 = local_t2p_l326_c078a6d1d4_3.get()
                                        if value_151:
                                            def value_152():
                                                with _roots.heap.statement_context:
                                                    value_153 = _Cell("Cannot assign to read only property 'length' of object '[object Array]'")
                                                    _stmt_stack[-1].append(value_153)
                                                    value_154 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_153)
                                                    _stmt_stack[-1].append(value_154)
                                            value_152()
                                        else:
                                            pass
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
                                value_155 = local_t2p_l323_ed570822ba_0.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l325_70cef00322_2.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l326_c078a6d1d4_3.get()
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea(state, value_156, value_158, value_160)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_162 = local_t2p_l323_ed570822ba_0.get()
                if value_162.tag != 7:
                    raise PortableFault(1, None)
                value_163 = value_162._read(0)
                local_t2p_l329_66e44cccec_163 = _roots.bind(_Cell(value_163))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_165 = local_t2p_l327_e6eb69a503_47.get()
                value_166 = _storage._read_tag_1ace6f09ebc9cd(value_165, None)
                value_167 = value_166 == 0
                local_t2p_l330_a7a556d2e6_167 = value_167
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_169 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_169:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_170 = local_t2p_l329_66e44cccec_163.get()
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    value_172 = (value_171._fields[5].get() if value_171._addressed & (1 << 5) else value_171._fields[5])
                                    value_173 = _storage._copy_1ace6f09ebc9cd(value_172, False)
                                    local_t2p_l331_04a0b96ad3_173 = _roots.bind(_Cell(value_173))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l331_04a0b96ad3_173.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _storage._read_tag_1ace6f09ebc9cd(value_175, _roots.operands[-1])
                                    value_177 = value_176 != 0
                                    if value_177:
                                        def value_178():
                                            nonlocal local_t2p_l330_a7a556d2e6_167
                                            try:
                                                local_t2p_l330_a7a556d2e6_167 = False
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_178()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_179 = local_t2p_l331_04a0b96ad3_173.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _storage._read_tag_1ace6f09ebc9cd(value_179, _roots.operands[-1])
                                    value_181 = value_180 == 1
                                    if value_181:
                                        def value_182():
                                            nonlocal local_t2p_l330_a7a556d2e6_167
                                            _stmt_stack.append([])
                                            try:
                                                value_183 = local_t2p_l329_66e44cccec_163.get()
                                                _stmt_stack[-1].append(value_183)
                                                value_184 = _Cell(value_183)
                                                _stmt_stack[-1].append(value_184)
                                                value_185 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_184)
                                                _stmt_stack[-1].append(value_185)
                                                value_186 = _Cell(value_185)
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = local_t2p_l324_b4cf9a5979_1.get()
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = _Cell(value_187)
                                                _stmt_stack[-1].append(value_188)
                                                value_189 = local_t2p_l325_70cef00322_2.get()
                                                _stmt_stack[-1].append(value_189)
                                                value_190 = _Cell(value_189)
                                                _stmt_stack[-1].append(value_190)
                                                value_191 = local_t2p_l323_ed570822ba_0.get()
                                                _stmt_stack[-1].append(value_191)
                                                value_192 = _Cell(value_191)
                                                _stmt_stack[-1].append(value_192)
                                                value_193 = local_t2p_l326_c078a6d1d4_3.get()
                                                value_194 = _Cell(value_193)
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1(state, value_186, value_188, value_190, value_192, value_194)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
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
                                        value_182()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_196 = local_t2p_l331_04a0b96ad3_173.get()
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _storage._read_tag_1ace6f09ebc9cd(value_196, _roots.operands[-1])
                                    value_198 = value_197 == 33
                                    value_199 = value_198
                                    if value_198:
                                        value_200 = local_t2p_l329_66e44cccec_163.get()
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = local_t2p_l323_ed570822ba_0.get()
                                        _stmt_stack[-1].append(value_201)
                                        if value_201.tag != 7:
                                            raise PortableFault(1, None)
                                        value_202 = value_201._read(0)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = _reference_identity(value_200) != _reference_identity(value_202)
                                        value_199 = value_203
                                    value_204 = value_199
                                    if value_199:
                                        value_205 = local_t2p_l331_04a0b96ad3_173.get()
                                        _stmt_stack[-1].append(value_205)
                                        if value_205.tag != 33:
                                            raise PortableFault(1, None)
                                        value_206 = value_205.cells[0].get()
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l324_b4cf9a5979_1.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_207, value_209)
                                        value_211 = -(2.0)
                                        value_212 = value_210 != value_211
                                        value_204 = value_212
                                    if value_204:
                                        def value_213():
                                            nonlocal local_t2p_l330_a7a556d2e6_167
                                            _stmt_stack.append([])
                                            try:
                                                value_214 = _Cell("t2p: assigning through an inherited byte view element is not translated yet")
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_214)
                                                _stmt_stack[-1].append(value_215)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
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
                                        value_213()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_216 = local_t2p_l331_04a0b96ad3_173.get()
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _storage._read_tag_1ace6f09ebc9cd(value_216, _roots.operands[-1])
                                    value_218 = value_217 == 3
                                    value_219 = value_218
                                    if value_218:
                                        value_220 = local_t2p_l324_b4cf9a5979_1.get()
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = value_220.tag
                                        value_222 = value_221 == 4
                                        value_219 = value_222
                                    if value_219:
                                        def value_223():
                                            nonlocal local_t2p_l330_a7a556d2e6_167
                                            _stmt_stack.append([])
                                            try:
                                                value_224 = local_t2p_l324_b4cf9a5979_1.get()
                                                _stmt_stack[-1].append(value_224)
                                                if value_224.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_225 = value_224._read(0)
                                                value_226 = _Cell(value_225)
                                                _stmt_stack[-1].append(value_226)
                                                value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_226)
                                                local_t2p_l332_2e8e5cea2c_227 = value_227
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_229 = local_t2p_l324_b4cf9a5979_1.get()
                                                _stmt_stack[-1].append(value_229)
                                                if value_229.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_230 = value_229._read(0)
                                                value_231 = value_230 == "length"
                                                value_232 = value_231
                                                if not value_231:
                                                    value_233 = local_t2p_l332_2e8e5cea2c_227
                                                    value_234 = value_233 >= 0.0
                                                    value_235 = value_234
                                                    if value_234:
                                                        value_236 = local_t2p_l332_2e8e5cea2c_227
                                                        value_237 = local_t2p_l331_04a0b96ad3_173.get()
                                                        _stmt_stack[-1].append(value_237)
                                                        if value_237.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_238 = value_237.cells[0].get()
                                                        _stmt_stack[-1].append(value_238)
                                                        if value_238 is None:
                                                            raise PortableFault(1, None)
                                                        value_239 = value_238.get()
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = len(value_239.cells)
                                                        value_241 = int(value_240) & ((1 << 64) - 1)
                                                        value_242 = float(value_241)
                                                        value_243 = value_236 < value_242
                                                        value_235 = value_243
                                                    value_244 = value_235
                                                    if value_235:
                                                        value_245 = local_t2p_l331_04a0b96ad3_173.get()
                                                        _stmt_stack[-1].append(value_245)
                                                        if value_245.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_246 = value_245.cells[1].get()
                                                        _stmt_stack[-1].append(value_246)
                                                        if value_246 is None:
                                                            raise PortableFault(1, None)
                                                        value_247 = value_246.get()
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = local_t2p_l332_2e8e5cea2c_227
                                                        value_249 = value_248
                                                        if math.isnan(value_249):
                                                            value_249 = 0
                                                        elif math.isinf(value_249):
                                                            value_249 = ((1 << 64) - 1) if value_249 > 0 else 0
                                                        else:
                                                            value_249 = int(value_249)
                                                        value_250 = int(value_249) & ((1 << 64) - 1)
                                                        if value_250 < 0 or value_250 >= len(value_247.cells):
                                                            raise PortableFault(1, None)
                                                        value_251 = value_247.cells[value_250].get()
                                                        value_244 = value_251
                                                    value_232 = value_244
                                                if value_232:
                                                    with _roots.heap.statement_context:
                                                        value_252 = local_t2p_l324_b4cf9a5979_1.get()
                                                        _stmt_stack[-1].append(value_252)
                                                        if value_252.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_253 = value_252._read(0)
                                                        value_254 = value_253 == "length"
                                                        if value_254:
                                                            value_256 = local_t2p_l331_04a0b96ad3_173.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            if value_256.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_257 = value_256.cells[2].get()
                                                            _stmt_stack[-1].append(value_257)
                                                            if value_257 is None:
                                                                raise PortableFault(1, None)
                                                            value_258 = value_257.get()
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = (value_258._fields[4].get() if value_258._addressed & (1 << 4) else value_258._fields[4])
                                                            value_260 = not (value_259)
                                                            value_255 = value_260
                                                        else:
                                                            value_261 = local_t2p_l331_04a0b96ad3_173.get()
                                                            _stmt_stack[-1].append(value_261)
                                                            if value_261.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_262 = value_261.cells[2].get()
                                                            _stmt_stack[-1].append(value_262)
                                                            if value_262 is None:
                                                                raise PortableFault(1, None)
                                                            value_263 = value_262.get()
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = (value_263._fields[2].get() if value_263._addressed & (1 << 2) else value_263._fields[2])
                                                            value_255 = value_264
                                                        local_t2p_l333_c4a0bbdee7_264 = value_255
                                                    with _roots.heap.statement_context:
                                                        value_266 = local_t2p_l333_c4a0bbdee7_264
                                                        if value_266:
                                                            with _roots.heap.statement_context:
                                                                value_267 = local_t2p_l326_c078a6d1d4_3.get()
                                                                if value_267:
                                                                    with _roots.heap.statement_context:
                                                                        value_268 = local_t2p_l323_ed570822ba_0.get()
                                                                        _stmt_stack[-1].append(value_268)
                                                                        value_269 = _Cell(value_268)
                                                                        _stmt_stack[-1].append(value_269)
                                                                        value_270 = local_t2p_l324_b4cf9a5979_1.get()
                                                                        _stmt_stack[-1].append(value_270)
                                                                        value_271 = _Cell(value_270)
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_269, value_271)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_273 = local_t2p_l329_66e44cccec_163.get()
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = local_t2p_l323_ed570822ba_0.get()
                                                        _stmt_stack[-1].append(value_274)
                                                        if value_274.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_275 = value_274._read(0)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _reference_identity(value_273) == _reference_identity(value_275)
                                                        value_277 = value_276
                                                        if value_276:
                                                            value_278 = local_t2p_l332_2e8e5cea2c_227
                                                            value_279 = value_278 >= 0.0
                                                            value_277 = value_279
                                                        if value_277:
                                                            try:
                                                                value_280 = None
                                                                try:
                                                                    value_282 = local_t2p_l331_04a0b96ad3_173.get()
                                                                    if value_282.tag != 3:
                                                                        raise PortableFault(1, None)
                                                                    value_283 = value_282.cells[0].get()
                                                                    if value_283 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_284 = value_283.get()
                                                                    value_281 = value_284
                                                                except PortableFault as value_285:
                                                                    value_280 = value_285
                                                                    value_281 = None
                                                                value_286 = local_t2p_l332_2e8e5cea2c_227
                                                                value_287 = value_286
                                                                if math.isnan(value_287):
                                                                    value_287 = 0
                                                                elif math.isinf(value_287):
                                                                    value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
                                                                else:
                                                                    value_287 = int(value_287)
                                                                value_288 = int(value_287) & ((1 << 64) - 1)
                                                                value_289 = local_t2p_l325_70cef00322_2.get()
                                                                if value_280 is not None:
                                                                    raise value_280
                                                                if value_288 < 0 or value_288 >= len(value_281.cells):
                                                                    raise PortableFault(1, None)
                                                                value_281.cells[value_288].value = value_289
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_290 = local_t2p_l323_ed570822ba_0.get()
                                                        _stmt_stack[-1].append(value_290)
                                                        if value_290.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_291 = value_290._read(0)
                                                        _stmt_stack[-1].append(value_291)
                                                        if value_291 is None:
                                                            raise PortableFault(1, None)
                                                        value_292 = value_291.get()
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = (value_292._fields[8].get() if value_292._addressed & (1 << 8) else value_292._fields[8])
                                                        value_294 = not (value_293)
                                                        value_295 = value_294
                                                        if value_294:
                                                            value_296 = local_t2p_l329_66e44cccec_163.get()
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = local_t2p_l323_ed570822ba_0.get()
                                                            _stmt_stack[-1].append(value_297)
                                                            if value_297.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_298 = value_297._read(0)
                                                            _stmt_stack[-1].append(value_298)
                                                            value_299 = _reference_identity(value_296) != _reference_identity(value_298)
                                                            value_295 = value_299
                                                        if value_295:
                                                            with _roots.heap.statement_context:
                                                                value_300 = local_t2p_l326_c078a6d1d4_3.get()
                                                                if value_300:
                                                                    with _roots.heap.statement_context:
                                                                        value_301 = local_t2p_l324_b4cf9a5979_1.get()
                                                                        _stmt_stack[-1].append(value_301)
                                                                        value_302 = _Cell(value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        value_303 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_302)
                                                                        value_304 = value_303 + ", object is not extensible"
                                                                        value_305 = "Cannot add property " + value_304
                                                                        value_306 = _Cell(value_305)
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_306)
                                                                        _stmt_stack[-1].append(value_307)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_308 = local_t2p_l327_e6eb69a503_47.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = _storage._read_tag_1ace6f09ebc9cd(value_308, _roots.operands[-1])
                                                        value_310 = value_309 == 3
                                                        value_311 = value_310
                                                        if value_310:
                                                            value_312 = local_t2p_l332_2e8e5cea2c_227
                                                            value_313 = local_t2p_l327_e6eb69a503_47.get()
                                                            _stmt_stack[-1].append(value_313)
                                                            if value_313.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_314 = value_313.cells[2].get()
                                                            _stmt_stack[-1].append(value_314)
                                                            if value_314 is None:
                                                                raise PortableFault(1, None)
                                                            value_315 = value_314.get()
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = (value_315._fields[0].get() if value_315._addressed & (1 << 0) else value_315._fields[0])
                                                            value_317 = value_312 >= value_316
                                                            value_311 = value_317
                                                        value_318 = value_311
                                                        if value_311:
                                                            value_319 = local_t2p_l327_e6eb69a503_47.get()
                                                            _stmt_stack[-1].append(value_319)
                                                            if value_319.tag != 3:
                                                                raise PortableFault(1, None)
                                                            value_320 = value_319.cells[2].get()
                                                            _stmt_stack[-1].append(value_320)
                                                            if value_320 is None:
                                                                raise PortableFault(1, None)
                                                            value_321 = value_320.get()
                                                            _stmt_stack[-1].append(value_321)
                                                            value_322 = (value_321._fields[4].get() if value_321._addressed & (1 << 4) else value_321._fields[4])
                                                            value_323 = not (value_322)
                                                            value_318 = value_323
                                                        if value_318:
                                                            with _roots.heap.statement_context:
                                                                value_324 = local_t2p_l326_c078a6d1d4_3.get()
                                                                if value_324:
                                                                    with _roots.heap.statement_context:
                                                                        value_325 = local_t2p_l323_ed570822ba_0.get()
                                                                        _stmt_stack[-1].append(value_325)
                                                                        value_326 = _Cell(value_325)
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = "length"
                                                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                                                                        _stmt_stack[-1].append(value_328)
                                                                        state._heap.poll()
                                                                        value_329 = _Cell(value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_326, value_329)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                raise _Return(None)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_331 = local_t2p_l323_ed570822ba_0.get()
                                                        _stmt_stack[-1].append(value_331)
                                                        if value_331.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_332 = value_331._read(0)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = local_t2p_l324_b4cf9a5979_1.get()
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = _Cell(value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = local_t2p_l325_70cef00322_2.get()
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = _Cell(value_336)
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = _Cell(True)
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = _Cell(True)
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = _Cell(True)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_333, value_335, value_337, value_338, value_339, value_340)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                        value_223()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_342 = local_t2p_l329_66e44cccec_163.get()
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l324_b4cf9a5979_1.get()
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_343, value_345)
                                    local_t2p_l334_b526001ead_346 = value_346
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_348 = local_t2p_l334_b526001ead_346
                                    value_349 = value_348 >= 0.0
                                    if value_349:
                                        def value_350():
                                            nonlocal local_t2p_l330_a7a556d2e6_167, local_t2p_l334_b526001ead_346
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_351 = local_t2p_l329_66e44cccec_163.get()
                                                    if value_351 is None:
                                                        raise PortableFault(1, None)
                                                    value_352 = value_351.get()
                                                    value_353 = (value_352._fields[3].get() if value_352._addressed & (1 << 3) else value_352._fields[3])
                                                    if value_353 is None:
                                                        raise PortableFault(1, None)
                                                    value_354 = value_353.get()
                                                    value_355 = local_t2p_l334_b526001ead_346
                                                    value_356 = value_355
                                                    if math.isnan(value_356):
                                                        value_356 = 0
                                                    elif math.isinf(value_356):
                                                        value_356 = ((1 << 64) - 1) if value_356 > 0 else 0
                                                    else:
                                                        value_356 = int(value_356)
                                                    value_357 = int(value_356) & ((1 << 64) - 1)
                                                    if value_357 < 0 or value_357 >= len(value_354.cells):
                                                        raise PortableFault(1, None)
                                                    value_358 = value_354.cells[value_357].get()
                                                    local_t2p_l335_a902c26e78_358 = value_358
                                                    _roots.scopes[-1].append(local_t2p_l335_a902c26e78_358)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_360 = local_t2p_l335_a902c26e78_358
                                                    if value_360 is None:
                                                        raise PortableFault(1, None)
                                                    value_361 = value_360.get()
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = (value_361._fields[4].get() if value_361._addressed & (1 << 4) else value_361._fields[4])
                                                    if value_362:
                                                        with _roots.heap.statement_context:
                                                            value_363 = local_t2p_l329_66e44cccec_163.get()
                                                            _stmt_stack[-1].append(value_363)
                                                            value_364 = _Cell(value_363)
                                                            _stmt_stack[-1].append(value_364)
                                                            value_365 = local_t2p_l335_a902c26e78_358
                                                            value_366 = _Cell(value_365)
                                                            _stmt_stack[-1].append(value_366)
                                                            value_367 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_materializeGlobalProperty_8732d4d5f1(state, value_364, value_366)
                                                        with _roots.heap.statement_context:
                                                            value_368 = local_t2p_l335_a902c26e78_358
                                                            if value_368 is None:
                                                                raise PortableFault(1, None)
                                                            value_369 = value_368.get()
                                                            _stmt_stack[-1].append(value_369)
                                                            value_370 = (value_369._fields[8].get() if value_369._addressed & (1 << 8) else value_369._fields[8])
                                                            value_371 = value_370 != ""
                                                            if value_371:
                                                                with _roots.heap.statement_context:
                                                                    value_372 = local_t2p_l335_a902c26e78_358
                                                                    if value_372 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_373 = value_372.get()
                                                                    _stmt_stack[-1].append(value_373)
                                                                    value_374 = (value_373._fields[8].get() if value_373._addressed & (1 << 8) else value_373._fields[8])
                                                                    value_375 = value_374 + " needs its original builtin setter protocol"
                                                                    value_376 = "t2p: " + value_375
                                                                    value_377 = _Cell(value_376)
                                                                    _stmt_stack[-1].append(value_377)
                                                                    value_378 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_377)
                                                                    _stmt_stack[-1].append(value_378)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_379 = local_t2p_l335_a902c26e78_358
                                                            if value_379 is None:
                                                                raise PortableFault(1, None)
                                                            value_380 = value_379.get()
                                                            _stmt_stack[-1].append(value_380)
                                                            value_381 = (value_380._fields[3].get() if value_380._addressed & (1 << 3) else value_380._fields[3])
                                                            _stmt_stack[-1].append(value_381)
                                                            value_382 = value_381.tag
                                                            value_383 = value_382 == 0
                                                            if value_383:
                                                                with _roots.heap.statement_context:
                                                                    value_384 = local_t2p_l326_c078a6d1d4_3.get()
                                                                    value_385 = not (value_384)
                                                                    if value_385:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_386 = local_t2p_l327_e6eb69a503_47.get()
                                                                    _stmt_stack[-1].append(value_386)
                                                                    value_387 = _storage._read_tag_1ace6f09ebc9cd(value_386, _roots.operands[-1])
                                                                    value_388 = value_387 == 3
                                                                    if value_388:
                                                                        with _roots.heap.statement_context:
                                                                            value_389 = local_t2p_l324_b4cf9a5979_1.get()
                                                                            _stmt_stack[-1].append(value_389)
                                                                            value_390 = _Cell(value_389)
                                                                            _stmt_stack[-1].append(value_390)
                                                                            value_391 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_390)
                                                                            value_392 = value_391 + " of [object Array] which has only a getter"
                                                                            value_393 = "Cannot set property " + value_392
                                                                            value_394 = _Cell(value_393)
                                                                            _stmt_stack[-1].append(value_394)
                                                                            value_395 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_394)
                                                                            _stmt_stack[-1].append(value_395)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_396 = local_t2p_l327_e6eb69a503_47.get()
                                                                    _stmt_stack[-1].append(value_396)
                                                                    value_397 = _storage._read_tag_1ace6f09ebc9cd(value_396, _roots.operands[-1])
                                                                    value_398 = value_397 == 31
                                                                    if value_398:
                                                                        with _roots.heap.statement_context:
                                                                            value_399 = local_t2p_l324_b4cf9a5979_1.get()
                                                                            _stmt_stack[-1].append(value_399)
                                                                            value_400 = _Cell(value_399)
                                                                            _stmt_stack[-1].append(value_400)
                                                                            value_401 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_400)
                                                                            value_402 = value_401 + " of #<Object> which has only a getter"
                                                                            value_403 = "Cannot set property " + value_402
                                                                            value_404 = _Cell(value_403)
                                                                            _stmt_stack[-1].append(value_404)
                                                                            value_405 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_404)
                                                                            _stmt_stack[-1].append(value_405)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_406 = local_t2p_l327_e6eb69a503_47.get()
                                                                    _stmt_stack[-1].append(value_406)
                                                                    value_407 = _storage._read_tag_1ace6f09ebc9cd(value_406, _roots.operands[-1])
                                                                    value_408 = value_407 == 14
                                                                    if value_408:
                                                                        with _roots.heap.statement_context:
                                                                            value_409 = local_t2p_l324_b4cf9a5979_1.get()
                                                                            _stmt_stack[-1].append(value_409)
                                                                            value_410 = _Cell(value_409)
                                                                            _stmt_stack[-1].append(value_410)
                                                                            value_411 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_410)
                                                                            value_412 = value_411 + " of #<Object> which has only a getter"
                                                                            value_413 = "Cannot set property " + value_412
                                                                            value_414 = _Cell(value_413)
                                                                            _stmt_stack[-1].append(value_414)
                                                                            value_415 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_414)
                                                                            _stmt_stack[-1].append(value_415)
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(None)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_416 = local_t2p_l324_b4cf9a5979_1.get()
                                                                    _stmt_stack[-1].append(value_416)
                                                                    value_417 = _Cell(value_416)
                                                                    _stmt_stack[-1].append(value_417)
                                                                    value_418 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_417)
                                                                    value_419 = "Cannot set property " + value_418
                                                                    value_420 = local_t2p_l323_ed570822ba_0.get()
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = _Cell(value_420)
                                                                    _stmt_stack[-1].append(value_421)
                                                                    value_422 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084(state, value_421)
                                                                    value_423 = value_422 + " which has only a getter"
                                                                    value_424 = " of " + value_423
                                                                    value_425 = value_419 + value_424
                                                                    value_426 = _Cell(value_425)
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_426)
                                                                    _stmt_stack[-1].append(value_427)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_428 = local_t2p_l335_a902c26e78_358
                                                            if value_428 is None:
                                                                raise PortableFault(1, None)
                                                            value_429 = value_428.get()
                                                            _stmt_stack[-1].append(value_429)
                                                            value_430 = (value_429._fields[3].get() if value_429._addressed & (1 << 3) else value_429._fields[3])
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = _Cell(value_430)
                                                            _stmt_stack[-1].append(value_431)
                                                            value_432 = local_t2p_l323_ed570822ba_0.get()
                                                            _stmt_stack[-1].append(value_432)
                                                            value_433 = _Cell(value_432)
                                                            _stmt_stack[-1].append(value_433)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_434 = local_t2p_l325_70cef00322_2.get()
                                                                    value_435 = _Cell(value_434)
                                                                    value_436 = _Vector([value_435], 1)
                                                                    local_t2p_l336_38fbb941ca_436 = _roots.bind(_Cell(value_436))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_438 = _roots.keep(local_t2p_l336_38fbb941ca_436)
                                                                value_439 = value_438
                                                            value_440 = _Cell(value_439)
                                                            _stmt_stack[-1].append(value_440)
                                                            value_441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_431, value_433, value_440)
                                                            _stmt_stack[-1].append(value_441)
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_442 = local_t2p_l335_a902c26e78_358
                                                    if value_442 is None:
                                                        raise PortableFault(1, None)
                                                    value_443 = value_442.get()
                                                    _stmt_stack[-1].append(value_443)
                                                    value_444 = (value_443._fields[6].get() if value_443._addressed & (1 << 6) else value_443._fields[6])
                                                    value_445 = not (value_444)
                                                    if value_445:
                                                        with _roots.heap.statement_context:
                                                            value_446 = local_t2p_l326_c078a6d1d4_3.get()
                                                            if value_446:
                                                                with _roots.heap.statement_context:
                                                                    value_447 = local_t2p_l323_ed570822ba_0.get()
                                                                    _stmt_stack[-1].append(value_447)
                                                                    value_448 = _Cell(value_447)
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = local_t2p_l324_b4cf9a5979_1.get()
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = _Cell(value_449)
                                                                    _stmt_stack[-1].append(value_450)
                                                                    value_451 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_448, value_450)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_452 = local_t2p_l329_66e44cccec_163.get()
                                                    _stmt_stack[-1].append(value_452)
                                                    value_453 = local_t2p_l323_ed570822ba_0.get()
                                                    _stmt_stack[-1].append(value_453)
                                                    if value_453.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_454 = value_453._read(0)
                                                    _stmt_stack[-1].append(value_454)
                                                    value_455 = _reference_identity(value_452) == _reference_identity(value_454)
                                                    if value_455:
                                                        with _roots.heap.statement_context:
                                                            value_456 = local_t2p_l331_04a0b96ad3_173.get()
                                                            _stmt_stack[-1].append(value_456)
                                                            value_457 = _storage._read_tag_1ace6f09ebc9cd(value_456, _roots.operands[-1])
                                                            value_458 = value_457 == 31
                                                            value_459 = value_458
                                                            if value_458:
                                                                value_460 = local_t2p_l324_b4cf9a5979_1.get()
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = value_460.tag
                                                                value_462 = value_461 == 4
                                                                value_459 = value_462
                                                            if value_459:
                                                                with _roots.heap.statement_context:
                                                                    value_463 = local_t2p_l329_66e44cccec_163.get()
                                                                    _stmt_stack[-1].append(value_463)
                                                                    value_464 = _Cell(value_463)
                                                                    _stmt_stack[-1].append(value_464)
                                                                    value_465 = local_t2p_l324_b4cf9a5979_1.get()
                                                                    _stmt_stack[-1].append(value_465)
                                                                    if value_465.tag != 4:
                                                                        raise PortableFault(1, None)
                                                                    value_466 = value_465._read(0)
                                                                    value_467 = _Cell(value_466)
                                                                    _stmt_stack[-1].append(value_467)
                                                                    value_468 = local_t2p_l325_70cef00322_2.get()
                                                                    _stmt_stack[-1].append(value_468)
                                                                    value_469 = _Cell(value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = unit_73e301235121.fn_t2p_rt_core_ts_writeArgumentAlias_31428__5ee1bfd70f(state, value_464, value_467, value_469)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_471 = None
                                                            try:
                                                                value_473 = local_t2p_l329_66e44cccec_163.get()
                                                                _stmt_stack[-1].append(value_473)
                                                                if value_473 is None:
                                                                    raise PortableFault(1, None)
                                                                value_474 = value_473.get()
                                                                _stmt_stack[-1].append(value_474)
                                                                value_475 = (value_474._fields[3].get() if value_474._addressed & (1 << 3) else value_474._fields[3])
                                                                _stmt_stack[-1].append(value_475)
                                                                if value_475 is None:
                                                                    raise PortableFault(1, None)
                                                                value_476 = value_475.get()
                                                                _stmt_stack[-1].append(value_476)
                                                                value_472 = value_476
                                                            except PortableFault as value_477:
                                                                value_471 = value_477
                                                                value_472 = None
                                                            value_478 = local_t2p_l334_b526001ead_346
                                                            value_479 = value_478
                                                            if math.isnan(value_479):
                                                                value_479 = 0
                                                            elif math.isinf(value_479):
                                                                value_479 = ((1 << 64) - 1) if value_479 > 0 else 0
                                                            else:
                                                                value_479 = int(value_479)
                                                            value_480 = int(value_479) & ((1 << 64) - 1)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_481 = local_t2p_l324_b4cf9a5979_1.get()
                                                                    value_482 = local_t2p_l325_70cef00322_2.get()
                                                                    value_483 = local_t2p_l335_a902c26e78_358
                                                                    if value_483 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_484 = value_483.get()
                                                                    value_485 = (value_484._fields[2].get() if value_484._addressed & (1 << 2) else value_484._fields[2])
                                                                    value_486 = local_t2p_l335_a902c26e78_358
                                                                    if value_486 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_487 = value_486.get()
                                                                    value_488 = (value_487._fields[3].get() if value_487._addressed & (1 << 3) else value_487._fields[3])
                                                                    value_489 = local_t2p_l335_a902c26e78_358
                                                                    if value_489 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_490 = value_489.get()
                                                                    value_491 = (value_490._fields[5].get() if value_490._addressed & (1 << 5) else value_490._fields[5])
                                                                    value_492 = local_t2p_l335_a902c26e78_358
                                                                    if value_492 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_493 = value_492.get()
                                                                    value_494 = (value_493._fields[7].get() if value_493._addressed & (1 << 7) else value_493._fields[7])
                                                                    value_495 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_481, value_482, value_485, value_488, False, value_491, True, value_494, "")
                                                                    local_t2p_l337_e2a8cb9c5b_495 = _roots.bind(_Cell(value_495))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_497 = _roots.keep(local_t2p_l337_e2a8cb9c5b_495)
                                                                value_498 = value_497
                                                            if value_471 is not None:
                                                                raise value_471
                                                            if value_480 < 0 or value_480 >= len(value_472.cells):
                                                                raise PortableFault(1, None)
                                                            value_472.cells[value_480].value = value_498
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_499 = local_t2p_l323_ed570822ba_0.get()
                                                    _stmt_stack[-1].append(value_499)
                                                    if value_499.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_500 = value_499._read(0)
                                                    _stmt_stack[-1].append(value_500)
                                                    if value_500 is None:
                                                        raise PortableFault(1, None)
                                                    value_501 = value_500.get()
                                                    _stmt_stack[-1].append(value_501)
                                                    value_502 = (value_501._fields[8].get() if value_501._addressed & (1 << 8) else value_501._fields[8])
                                                    value_503 = not (value_502)
                                                    if value_503:
                                                        with _roots.heap.statement_context:
                                                            value_504 = local_t2p_l326_c078a6d1d4_3.get()
                                                            if value_504:
                                                                with _roots.heap.statement_context:
                                                                    value_505 = local_t2p_l324_b4cf9a5979_1.get()
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = _Cell(value_505)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    value_507 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_506)
                                                                    value_508 = value_507 + ", object is not extensible"
                                                                    value_509 = "Cannot add property " + value_508
                                                                    value_510 = _Cell(value_509)
                                                                    _stmt_stack[-1].append(value_510)
                                                                    value_511 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_510)
                                                                    _stmt_stack[-1].append(value_511)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_512 = local_t2p_l327_e6eb69a503_47.get()
                                                    _stmt_stack[-1].append(value_512)
                                                    value_513 = _storage._read_tag_1ace6f09ebc9cd(value_512, _roots.operands[-1])
                                                    value_514 = value_513 == 3
                                                    value_515 = value_514
                                                    if value_514:
                                                        value_516 = local_t2p_l324_b4cf9a5979_1.get()
                                                        _stmt_stack[-1].append(value_516)
                                                        value_517 = value_516.tag
                                                        value_518 = value_517 == 4
                                                        value_515 = value_518
                                                    value_519 = value_515
                                                    if value_515:
                                                        value_520 = local_t2p_l324_b4cf9a5979_1.get()
                                                        _stmt_stack[-1].append(value_520)
                                                        if value_520.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_521 = value_520._read(0)
                                                        value_522 = _Cell(value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        value_523 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_522)
                                                        value_524 = local_t2p_l327_e6eb69a503_47.get()
                                                        _stmt_stack[-1].append(value_524)
                                                        if value_524.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_525 = value_524.cells[2].get()
                                                        _stmt_stack[-1].append(value_525)
                                                        if value_525 is None:
                                                            raise PortableFault(1, None)
                                                        value_526 = value_525.get()
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = (value_526._fields[0].get() if value_526._addressed & (1 << 0) else value_526._fields[0])
                                                        value_528 = value_523 >= value_527
                                                        value_519 = value_528
                                                    value_529 = value_519
                                                    if value_519:
                                                        value_530 = local_t2p_l327_e6eb69a503_47.get()
                                                        _stmt_stack[-1].append(value_530)
                                                        if value_530.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_531 = value_530.cells[2].get()
                                                        _stmt_stack[-1].append(value_531)
                                                        if value_531 is None:
                                                            raise PortableFault(1, None)
                                                        value_532 = value_531.get()
                                                        _stmt_stack[-1].append(value_532)
                                                        value_533 = (value_532._fields[4].get() if value_532._addressed & (1 << 4) else value_532._fields[4])
                                                        value_534 = not (value_533)
                                                        value_529 = value_534
                                                    if value_529:
                                                        with _roots.heap.statement_context:
                                                            value_535 = local_t2p_l326_c078a6d1d4_3.get()
                                                            if value_535:
                                                                with _roots.heap.statement_context:
                                                                    value_536 = local_t2p_l323_ed570822ba_0.get()
                                                                    _stmt_stack[-1].append(value_536)
                                                                    value_537 = _Cell(value_536)
                                                                    _stmt_stack[-1].append(value_537)
                                                                    value_538 = "length"
                                                                    value_539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_538,))
                                                                    _stmt_stack[-1].append(value_539)
                                                                    state._heap.poll()
                                                                    value_540 = _Cell(value_539)
                                                                    _stmt_stack[-1].append(value_540)
                                                                    value_541 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_537, value_540)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Return(None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_542 = local_t2p_l323_ed570822ba_0.get()
                                                    _stmt_stack[-1].append(value_542)
                                                    if value_542.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_543 = value_542._read(0)
                                                    _stmt_stack[-1].append(value_543)
                                                    value_544 = _Cell(value_543)
                                                    _stmt_stack[-1].append(value_544)
                                                    value_545 = local_t2p_l324_b4cf9a5979_1.get()
                                                    _stmt_stack[-1].append(value_545)
                                                    value_546 = _Cell(value_545)
                                                    _stmt_stack[-1].append(value_546)
                                                    value_547 = local_t2p_l325_70cef00322_2.get()
                                                    _stmt_stack[-1].append(value_547)
                                                    value_548 = _Cell(value_547)
                                                    _stmt_stack[-1].append(value_548)
                                                    value_549 = _Cell(True)
                                                    _stmt_stack[-1].append(value_549)
                                                    value_550 = _Cell(True)
                                                    _stmt_stack[-1].append(value_550)
                                                    value_551 = _Cell(True)
                                                    _stmt_stack[-1].append(value_551)
                                                    value_552 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_544, value_546, value_548, value_549, value_550, value_551)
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
                                        value_350()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_553 = local_t2p_l329_66e44cccec_163.get()
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = _Cell(value_553)
                                    _stmt_stack[-1].append(value_554)
                                    value_555 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_554)
                                    _stmt_stack[-1].append(value_555)
                                    local_t2p_l338_73e917c1d2_555 = value_555
                                    _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_555)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_557 = local_t2p_l338_73e917c1d2_555
                                    value_558 = value_557.tag
                                    value_559 = value_558 != 7
                                    if value_559:
                                        def value_560():
                                            nonlocal local_t2p_l330_a7a556d2e6_167, local_t2p_l334_b526001ead_346
                                            with _roots.heap.statement_context:
                                                value_561 = local_t2p_l323_ed570822ba_0.get()
                                                _stmt_stack[-1].append(value_561)
                                                if value_561.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_562 = value_561._read(0)
                                                _stmt_stack[-1].append(value_562)
                                                if value_562 is None:
                                                    raise PortableFault(1, None)
                                                value_563 = value_562.get()
                                                _stmt_stack[-1].append(value_563)
                                                value_564 = (value_563._fields[8].get() if value_563._addressed & (1 << 8) else value_563._fields[8])
                                                value_565 = not (value_564)
                                                if value_565:
                                                    with _roots.heap.statement_context:
                                                        value_566 = local_t2p_l326_c078a6d1d4_3.get()
                                                        if value_566:
                                                            with _roots.heap.statement_context:
                                                                value_567 = local_t2p_l324_b4cf9a5979_1.get()
                                                                _stmt_stack[-1].append(value_567)
                                                                value_568 = _Cell(value_567)
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_568)
                                                                value_570 = value_569 + ", object is not extensible"
                                                                value_571 = "Cannot add property " + value_570
                                                                value_572 = _Cell(value_571)
                                                                _stmt_stack[-1].append(value_572)
                                                                value_573 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_572)
                                                                _stmt_stack[-1].append(value_573)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_574 = local_t2p_l327_e6eb69a503_47.get()
                                                _stmt_stack[-1].append(value_574)
                                                value_575 = _storage._read_tag_1ace6f09ebc9cd(value_574, _roots.operands[-1])
                                                value_576 = value_575 == 3
                                                value_577 = value_576
                                                if value_576:
                                                    value_578 = local_t2p_l324_b4cf9a5979_1.get()
                                                    _stmt_stack[-1].append(value_578)
                                                    value_579 = value_578.tag
                                                    value_580 = value_579 == 4
                                                    value_577 = value_580
                                                value_581 = value_577
                                                if value_577:
                                                    value_582 = local_t2p_l324_b4cf9a5979_1.get()
                                                    _stmt_stack[-1].append(value_582)
                                                    if value_582.tag != 4:
                                                        raise PortableFault(1, None)
                                                    value_583 = value_582._read(0)
                                                    value_584 = _Cell(value_583)
                                                    _stmt_stack[-1].append(value_584)
                                                    value_585 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_584)
                                                    value_586 = local_t2p_l327_e6eb69a503_47.get()
                                                    _stmt_stack[-1].append(value_586)
                                                    if value_586.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_587 = value_586.cells[2].get()
                                                    _stmt_stack[-1].append(value_587)
                                                    if value_587 is None:
                                                        raise PortableFault(1, None)
                                                    value_588 = value_587.get()
                                                    _stmt_stack[-1].append(value_588)
                                                    value_589 = (value_588._fields[0].get() if value_588._addressed & (1 << 0) else value_588._fields[0])
                                                    value_590 = value_585 >= value_589
                                                    value_581 = value_590
                                                value_591 = value_581
                                                if value_581:
                                                    value_592 = local_t2p_l327_e6eb69a503_47.get()
                                                    _stmt_stack[-1].append(value_592)
                                                    if value_592.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_593 = value_592.cells[2].get()
                                                    _stmt_stack[-1].append(value_593)
                                                    if value_593 is None:
                                                        raise PortableFault(1, None)
                                                    value_594 = value_593.get()
                                                    _stmt_stack[-1].append(value_594)
                                                    value_595 = (value_594._fields[4].get() if value_594._addressed & (1 << 4) else value_594._fields[4])
                                                    value_596 = not (value_595)
                                                    value_591 = value_596
                                                if value_591:
                                                    with _roots.heap.statement_context:
                                                        value_597 = local_t2p_l326_c078a6d1d4_3.get()
                                                        if value_597:
                                                            with _roots.heap.statement_context:
                                                                value_598 = local_t2p_l323_ed570822ba_0.get()
                                                                _stmt_stack[-1].append(value_598)
                                                                value_599 = _Cell(value_598)
                                                                _stmt_stack[-1].append(value_599)
                                                                value_600 = "length"
                                                                value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_600,))
                                                                _stmt_stack[-1].append(value_601)
                                                                state._heap.poll()
                                                                value_602 = _Cell(value_601)
                                                                _stmt_stack[-1].append(value_602)
                                                                value_603 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_599, value_602)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_604 = local_t2p_l330_a7a556d2e6_167
                                                if value_604:
                                                    with _roots.heap.statement_context:
                                                        value_605 = local_t2p_l323_ed570822ba_0.get()
                                                        _stmt_stack[-1].append(value_605)
                                                        if value_605.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_606 = value_605._read(0)
                                                        _stmt_stack[-1].append(value_606)
                                                        value_607 = _Cell(value_606)
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = local_t2p_l324_b4cf9a5979_1.get()
                                                        _stmt_stack[-1].append(value_608)
                                                        value_609 = _Cell(value_608)
                                                        _stmt_stack[-1].append(value_609)
                                                        value_610 = local_t2p_l325_70cef00322_2.get()
                                                        _stmt_stack[-1].append(value_610)
                                                        value_611 = _Cell(value_610)
                                                        _stmt_stack[-1].append(value_611)
                                                        value_612 = _Cell(True)
                                                        _stmt_stack[-1].append(value_612)
                                                        value_613 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010(state, value_607, value_609, value_611, value_612)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_614 = local_t2p_l323_ed570822ba_0.get()
                                                        _stmt_stack[-1].append(value_614)
                                                        if value_614.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_615 = value_614._read(0)
                                                        _stmt_stack[-1].append(value_615)
                                                        value_616 = _Cell(value_615)
                                                        _stmt_stack[-1].append(value_616)
                                                        value_617 = local_t2p_l324_b4cf9a5979_1.get()
                                                        _stmt_stack[-1].append(value_617)
                                                        value_618 = _Cell(value_617)
                                                        _stmt_stack[-1].append(value_618)
                                                        value_619 = local_t2p_l325_70cef00322_2.get()
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = _Cell(value_619)
                                                        _stmt_stack[-1].append(value_620)
                                                        value_621 = _Cell(True)
                                                        _stmt_stack[-1].append(value_621)
                                                        value_622 = _Cell(True)
                                                        _stmt_stack[-1].append(value_622)
                                                        value_623 = _Cell(True)
                                                        _stmt_stack[-1].append(value_623)
                                                        value_624 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_616, value_618, value_620, value_621, value_622, value_623)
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
                                        value_560()
                                    else:
                                        pass
                                try:
                                    value_625 = local_t2p_l338_73e917c1d2_555
                                    if value_625.tag != 7:
                                        raise PortableFault(1, None)
                                    value_626 = value_625._read(0)
                                    local_t2p_l329_66e44cccec_163.value = value_626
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0 = False
def fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0(state, local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, local_t2p_l458_738c2d6f83_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0"
    global _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayStoreDescriptor_6130_ff88938dc0 = True
    with state._heap.frame(state, (local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, local_t2p_l458_738c2d6f83_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l456_b9221b7e47_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                value_7 = _storage._copy_1ace6f09ebc9cd(value_6, False)
                local_t2p_l459_f025a8fe43_7 = value_7
                _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_7)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l459_f025a8fe43_7
                value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                value_11 = value_10 != 3
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: missing array descriptor storage")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l457_5c93c63624_1.get()
                value_15 = local_t2p_l459_f025a8fe43_7
                if value_15.tag != 3:
                    raise PortableFault(1, None)
                value_16 = value_15.cells[0].get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_14 < value_20
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l459_f025a8fe43_7
                    if value_23.tag != 3:
                        raise PortableFault(1, None)
                    value_24 = value_23.cells[1].get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = local_t2p_l457_5c93c63624_1.get()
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
                    value_22 = value_29
                local_t2p_l460_9b507ad7c4_29 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = local_t2p_l458_738c2d6f83_2.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                value_34 = not (value_33)
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l458_738c2d6f83_2.get()
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                    value_35 = value_38
                value_39 = value_35
                if value_35:
                    value_40 = local_t2p_l458_738c2d6f83_2.get()
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_42 = (value_41._fields[6].get() if value_41._addressed & (1 << 6) else value_41._fields[6])
                    value_43 = local_t2p_l459_f025a8fe43_7
                    if value_43.tag != 3:
                        raise PortableFault(1, None)
                    value_44 = value_43.cells[2].get()
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                    value_47 = not (value_46)
                    value_48 = value_42 == value_47
                    value_39 = value_48
                value_49 = value_39
                if value_39:
                    value_50 = local_t2p_l458_738c2d6f83_2.get()
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50.get()
                    value_52 = (value_51._fields[7].get() if value_51._addressed & (1 << 7) else value_51._fields[7])
                    value_53 = local_t2p_l459_f025a8fe43_7
                    if value_53.tag != 3:
                        raise PortableFault(1, None)
                    value_54 = value_53.cells[2].get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                    value_57 = not (value_56)
                    value_58 = value_52 == value_57
                    value_49 = value_58
                local_t2p_l461_2459c399db_58 = value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l460_9b507ad7c4_29
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l461_2459c399db_58
                    value_61 = value_62
                if value_61:
                    try:
                        value_63 = None
                        try:
                            value_65 = local_t2p_l459_f025a8fe43_7
                            if value_65.tag != 3:
                                raise PortableFault(1, None)
                            value_66 = value_65.cells[0].get()
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_64 = value_67
                        except PortableFault as value_68:
                            value_63 = value_68
                            value_64 = None
                        value_69 = local_t2p_l457_5c93c63624_1.get()
                        value_70 = value_69
                        if math.isnan(value_70):
                            value_70 = 0
                        elif math.isinf(value_70):
                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                        else:
                            value_70 = int(value_70)
                        value_71 = int(value_70) & ((1 << 64) - 1)
                        value_72 = local_t2p_l458_738c2d6f83_2.get()
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                        if value_63 is not None:
                            raise value_63
                        if value_71 < 0 or value_71 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_64.cells[value_71].value = value_74
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l461_2459c399db_58
                        value_76 = value_75
                        if value_75:
                            value_77 = local_t2p_l457_5c93c63624_1.get()
                            value_78 = local_t2p_l459_f025a8fe43_7
                            if value_78.tag != 3:
                                raise PortableFault(1, None)
                            value_79 = value_78.cells[0].get()
                            _stmt_stack[-1].append(value_79)
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = len(value_80.cells)
                            value_82 = int(value_81) & ((1 << 64) - 1)
                            value_83 = float(value_82)
                            value_84 = value_77 <= value_83
                            value_76 = value_84
                        value_85 = value_76
                        if value_76:
                            value_86 = local_t2p_l456_b9221b7e47_0.get()
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            with _roots.heap.scope_context:
                                try:
                                    value_88 = local_t2p_l457_5c93c63624_1.get()
                                    local_t2p_l462_8dbc4a143e_88 = value_88
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l462_8dbc4a143e_88
                                value_91 = value_90 == 0.0
                                if value_91:
                                    value_92 = "0"
                                else:
                                    value_93 = local_t2p_l462_8dbc4a143e_88
                                    value_94 = _roots.keep(_t2p_float_text(value_93, 64, "Decimal"))
                                    value_92 = value_94
                                value_95 = _roots.keep(value_92)
                            value_96 = "" + value_95
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_87, value_97)
                            value_99 = value_98 < 0.0
                            value_85 = value_99
                        if value_85:
                            _stmt_stack.append([])
                            try:
                                value_100 = local_t2p_l457_5c93c63624_1.get()
                                value_101 = local_t2p_l459_f025a8fe43_7
                                if value_101.tag != 3:
                                    raise PortableFault(1, None)
                                value_102 = value_101.cells[0].get()
                                _stmt_stack[-1].append(value_102)
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = len(value_103.cells)
                                value_105 = int(value_104) & ((1 << 64) - 1)
                                value_106 = float(value_105)
                                value_107 = value_100 == value_106
                                if value_107:
                                    with _roots.heap.statement_context:
                                        value_108 = local_t2p_l459_f025a8fe43_7
                                        if value_108.tag != 3:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.cells[0].get()
                                        _stmt_stack[-1].append(value_109)
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l458_738c2d6f83_2.get()
                                        _stmt_stack[-1].append(value_111)
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = value_110.capacity
                                        try:
                                            value_110.cells.append(_Cell(value_113))
                                            value_115 = len(value_110.cells)
                                            value_110.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                                            if value_110.capacity != value_114:
                                                value_110.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_116 = local_t2p_l459_f025a8fe43_7
                                        if value_116.tag != 3:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.cells[1].get()
                                        _stmt_stack[-1].append(value_117)
                                        if value_117 is None:
                                            raise PortableFault(1, None)
                                        value_118 = value_117.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = value_118.capacity
                                        try:
                                            value_118.cells.append(_Cell(True))
                                            value_120 = len(value_118.cells)
                                            value_118.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                                            if value_118.capacity != value_119:
                                                value_118.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_121 = None
                                        try:
                                            value_123 = local_t2p_l459_f025a8fe43_7
                                            if value_123.tag != 3:
                                                raise PortableFault(1, None)
                                            value_124 = value_123.cells[0].get()
                                            if value_124 is None:
                                                raise PortableFault(1, None)
                                            value_125 = value_124.get()
                                            value_122 = value_125
                                        except PortableFault as value_126:
                                            value_121 = value_126
                                            value_122 = None
                                        value_127 = local_t2p_l457_5c93c63624_1.get()
                                        value_128 = value_127
                                        if math.isnan(value_128):
                                            value_128 = 0
                                        elif math.isinf(value_128):
                                            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                        else:
                                            value_128 = int(value_128)
                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                        value_130 = local_t2p_l458_738c2d6f83_2.get()
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130.get()
                                        value_132 = (value_131._fields[1].get() if value_131._addressed & (1 << 1) else value_131._fields[1])
                                        if value_121 is not None:
                                            raise value_121
                                        if value_129 < 0 or value_129 >= len(value_122.cells):
                                            raise PortableFault(1, None)
                                        value_122.cells[value_129].value = value_132
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_133 = None
                                        try:
                                            value_135 = local_t2p_l459_f025a8fe43_7
                                            if value_135.tag != 3:
                                                raise PortableFault(1, None)
                                            value_136 = value_135.cells[1].get()
                                            if value_136 is None:
                                                raise PortableFault(1, None)
                                            value_137 = value_136.get()
                                            value_134 = value_137
                                        except PortableFault as value_138:
                                            value_133 = value_138
                                            value_134 = None
                                        value_139 = local_t2p_l457_5c93c63624_1.get()
                                        value_140 = value_139
                                        if math.isnan(value_140):
                                            value_140 = 0
                                        elif math.isinf(value_140):
                                            value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                        else:
                                            value_140 = int(value_140)
                                        value_141 = int(value_140) & ((1 << 64) - 1)
                                        if value_133 is not None:
                                            raise value_133
                                        if value_141 < 0 or value_141 >= len(value_134.cells):
                                            raise PortableFault(1, None)
                                        value_134.cells[value_141].value = True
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
                        else:
                            _stmt_stack.append([])
                            try:
                                value_142 = local_t2p_l460_9b507ad7c4_29
                                if value_142:
                                    try:
                                        value_143 = None
                                        try:
                                            value_145 = local_t2p_l459_f025a8fe43_7
                                            if value_145.tag != 3:
                                                raise PortableFault(1, None)
                                            value_146 = value_145.cells[1].get()
                                            if value_146 is None:
                                                raise PortableFault(1, None)
                                            value_147 = value_146.get()
                                            value_144 = value_147
                                        except PortableFault as value_148:
                                            value_143 = value_148
                                            value_144 = None
                                        value_149 = local_t2p_l457_5c93c63624_1.get()
                                        value_150 = value_149
                                        if math.isnan(value_150):
                                            value_150 = 0
                                        elif math.isinf(value_150):
                                            value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                        else:
                                            value_150 = int(value_150)
                                        value_151 = int(value_150) & ((1 << 64) - 1)
                                        if value_143 is not None:
                                            raise value_143
                                        if value_151 < 0 or value_151 >= len(value_144.cells):
                                            raise PortableFault(1, None)
                                        value_144.cells[value_151].value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_152 = None
                                        try:
                                            value_154 = local_t2p_l459_f025a8fe43_7
                                            if value_154.tag != 3:
                                                raise PortableFault(1, None)
                                            value_155 = value_154.cells[0].get()
                                            _stmt_stack[-1].append(value_155)
                                            if value_155 is None:
                                                raise PortableFault(1, None)
                                            value_156 = value_155.get()
                                            _stmt_stack[-1].append(value_156)
                                            value_153 = value_156
                                        except PortableFault as value_157:
                                            value_152 = value_157
                                            value_153 = None
                                        value_158 = local_t2p_l457_5c93c63624_1.get()
                                        value_159 = value_158
                                        if math.isnan(value_159):
                                            value_159 = 0
                                        elif math.isinf(value_159):
                                            value_159 = ((1 << 64) - 1) if value_159 > 0 else 0
                                        else:
                                            value_159 = int(value_159)
                                        value_160 = int(value_159) & ((1 << 64) - 1)
                                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_161)
                                        state._heap.poll()
                                        if value_152 is not None:
                                            raise value_152
                                        if value_160 < 0 or value_160 >= len(value_153.cells):
                                            raise PortableFault(1, None)
                                        value_153.cells[value_160].value = value_161
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_162 = local_t2p_l456_b9221b7e47_0.get()
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                with _roots.heap.scope_context:
                                    try:
                                        value_164 = local_t2p_l457_5c93c63624_1.get()
                                        local_t2p_l463_04970c883d_164 = value_164
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_166 = local_t2p_l463_04970c883d_164
                                    value_167 = value_166 == 0.0
                                    if value_167:
                                        value_168 = "0"
                                    else:
                                        value_169 = local_t2p_l463_04970c883d_164
                                        value_170 = _roots.keep(_t2p_float_text(value_169, 64, "Decimal"))
                                        value_168 = value_170
                                    value_171 = _roots.keep(value_168)
                                value_172 = "" + value_171
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_findOwn_24794____6bc4a74820(state, value_163, value_173)
                                local_t2p_l464_06b95a23fa_174 = value_174
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l464_06b95a23fa_174
                                value_177 = value_176 < 0.0
                                if value_177:
                                    with _roots.heap.statement_context:
                                        value_178 = local_t2p_l456_b9221b7e47_0.get()
                                        _stmt_stack[-1].append(value_178)
                                        if value_178 is None:
                                            raise PortableFault(1, None)
                                        value_179 = value_178.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = (value_179._fields[3].get() if value_179._addressed & (1 << 3) else value_179._fields[3])
                                        _stmt_stack[-1].append(value_180)
                                        if value_180 is None:
                                            raise PortableFault(1, None)
                                        value_181 = value_180.get()
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = local_t2p_l458_738c2d6f83_2.get()
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = value_181.capacity
                                        try:
                                            value_181.cells.append(_Cell(value_182))
                                            value_184 = len(value_181.cells)
                                            value_181.capacity = value_183 if value_184 <= value_183 else max(value_184, max(1, value_183 * 2))
                                            if value_181.capacity != value_183:
                                                value_181.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    try:
                                        value_185 = None
                                        try:
                                            value_187 = local_t2p_l456_b9221b7e47_0.get()
                                            if value_187 is None:
                                                raise PortableFault(1, None)
                                            value_188 = value_187.get()
                                            value_189 = (value_188._fields[3].get() if value_188._addressed & (1 << 3) else value_188._fields[3])
                                            if value_189 is None:
                                                raise PortableFault(1, None)
                                            value_190 = value_189.get()
                                            value_186 = value_190
                                        except PortableFault as value_191:
                                            value_185 = value_191
                                            value_186 = None
                                        value_192 = local_t2p_l464_06b95a23fa_174
                                        value_193 = value_192
                                        if math.isnan(value_193):
                                            value_193 = 0
                                        elif math.isinf(value_193):
                                            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                        else:
                                            value_193 = int(value_193)
                                        value_194 = int(value_193) & ((1 << 64) - 1)
                                        value_195 = local_t2p_l458_738c2d6f83_2.get()
                                        if value_185 is not None:
                                            raise value_185
                                        if value_194 < 0 or value_194 >= len(value_186.cells):
                                            raise PortableFault(1, None)
                                        value_186.cells[value_194].value = value_195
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
                                value_196 = None
                                try:
                                    value_198 = local_t2p_l459_f025a8fe43_7
                                    if value_198.tag != 3:
                                        raise PortableFault(1, None)
                                    value_199 = value_198.cells[2].get()
                                    if value_199 is None:
                                        raise PortableFault(1, None)
                                    value_200 = value_199.get()
                                    value_197 = value_200
                                except PortableFault as value_201:
                                    value_196 = value_201
                                    value_197 = None
                                if value_196 is not None:
                                    raise value_196
                                value_197._cell(1).value = False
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_202 = local_t2p_l457_5c93c63624_1.get()
                value_203 = local_t2p_l459_f025a8fe43_7
                if value_203.tag != 3:
                    raise PortableFault(1, None)
                value_204 = value_203.cells[2].get()
                _stmt_stack[-1].append(value_204)
                if value_204 is None:
                    raise PortableFault(1, None)
                value_205 = value_204.get()
                _stmt_stack[-1].append(value_205)
                value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
                value_207 = value_202 >= value_206
                if value_207:
                    try:
                        value_208 = None
                        try:
                            value_210 = local_t2p_l459_f025a8fe43_7
                            if value_210.tag != 3:
                                raise PortableFault(1, None)
                            value_211 = value_210.cells[2].get()
                            if value_211 is None:
                                raise PortableFault(1, None)
                            value_212 = value_211.get()
                            value_209 = value_212
                        except PortableFault as value_213:
                            value_208 = value_213
                            value_209 = None
                        value_214 = local_t2p_l457_5c93c63624_1.get()
                        value_215 = value_214 + 1.0
                        if value_208 is not None:
                            raise value_208
                        value_209._cell(0).value = value_215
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

_linked_fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e = False
def fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, local_t2p_l467_77efe3b9a4_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e"
    global _linked_fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e = True
    with state._heap.frame(state, (local_t2p_l467_77efe3b9a4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l467_77efe3b9a4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l467_77efe3b9a4_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                    value_11 = value_10 == 3
                    value_5 = value_11
                if value_5:
                    try:
                        value_12 = local_t2p_l467_77efe3b9a4_0.get()
                        if value_12.tag != 7:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                        if value_15.tag != 3:
                            raise PortableFault(1, None)
                        value_16 = value_15.cells[2].get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        return value_18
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
                value_19 = _Cell("t2p: this array operation needs its source receiver protocol")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_19)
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5 = False
def fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_651_8216f8f1a5 = True
    with state._heap.frame(state, (local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l481_b96326ab50_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l481_b96326ab50_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_6)
                        local_t2p_l483_22f2ebc3d5_7 = value_7
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l483_22f2ebc3d5_7
                    value_10 = value_9 == 0.0
                    if value_10:
                        value_11 = "0"
                    else:
                        value_12 = local_t2p_l483_22f2ebc3d5_7
                        value_13 = _roots.keep(_t2p_float_text(value_12, 64, "Decimal"))
                        value_11 = value_13
                    value_14 = _roots.keep(value_11)
                value_15 = "" + value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l482_951451dd01_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_4, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsModuleFunction_71346____5bd4679128 = False
def fn_t2p_rt_core_ts_jsModuleFunction_71346____5bd4679128(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3):
    "Generated function: fn_t2p_rt_core_ts_jsModuleFunction_71346____5bd4679128"
    global _linked_fn_t2p_rt_core_ts_jsModuleFunction_71346____5bd4679128, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsModuleFunction_71346____5bd4679128:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsModuleFunction_71346____5bd4679128 = True
    with state._heap.frame(state, (local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, local_t2p_l536_9efe786c56_2, local_t2p_l537_b6bbef3564_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l534_4bfc2a95c8_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_6, value_8)
                local_t2p_l538_5b7157ca52_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l538_5b7157ca52_9
                value_12 = value_11 >= 0.0
                if value_12:
                    try:
                        value_13 = state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = local_t2p_l538_5b7157ca52_9
                        value_16 = value_15
                        if math.isnan(value_16):
                            value_16 = 0
                        elif math.isinf(value_16):
                            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                        else:
                            value_16 = int(value_16)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        if value_17 < 0 or value_17 >= len(value_14.cells):
                            raise PortableFault(1, None)
                        value_18 = value_14.cells[value_17].get()
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l535_ce7ac7303c_1.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l537_b6bbef3564_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l539_8d81df9e6d_23 = value_23
                _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l539_8d81df9e6d_23
                value_26 = value_25.tag
                value_27 = value_26 == 7
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l539_8d81df9e6d_23
                        if value_28.tag != 7:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("length")
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l536_9efe786c56_2.get()
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_30, value_31, value_35, value_36, value_37, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l534_4bfc2a95c8_0.get()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4(state, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l539_8d81df9e6d_23
                value_48 = value_46.capacity
                try:
                    value_46.cells.append(_Cell(value_47))
                    value_49 = len(value_46.cells)
                    value_46.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                    if value_46.capacity != value_48:
                        value_46.owner = object()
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
                value_50 = local_t2p_l539_8d81df9e6d_23
                _roots.operands[0].append(value_50)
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

_linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68 = False
def fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68(state):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68"
    global _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionConstructorCache__959e064fbb.get()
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
                            value_8 = _Cell("Function")
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(8, [value_8])
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_7, value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = value_11
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l603_659002e41b_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l603_659002e41b_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l603_659002e41b_13
                            if value_15.tag != 7:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell("Function")
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(1.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, value_17, value_18, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l603_659002e41b_13
                            if value_21.tag != 7:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("prototype")
                            _stmt_stack[-1].append(value_24)
                            value_25 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = value_25
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_26,))
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_23, value_24, value_28, value_29, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l603_659002e41b_13
                            value_34 = value_33.tag
                            value_35 = value_34 == 7
                            if value_35:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l603_659002e41b_13
                                    if value_36.tag != 7:
                                        raise PortableFault(1, None)
                                    value_37 = value_36._read(0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("Function")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_38, value_39)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_41 = local_t2p_l603_659002e41b_13
                            state.global_t2p_rt_core_ts_functionConstructorCache__959e064fbb.value = value_41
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
                value_42 = state.global_t2p_rt_core_ts_functionConstructorCache__959e064fbb.get()
                _roots.operands[0].append(value_42)
                return value_42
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

_linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7 = False
def fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3):
    "Generated function: fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7"
    global _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsNativeAllocatingFunctio_ea334484b7 = True
    with state._heap.frame(state, (local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l638_6444e06f1d_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l639_d53044111a_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l640_85f8367caa_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__7c65dd66bc(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_11()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__7c65dd66bc, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__7c65dd66bc), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83142_4c4cf9fd37(state, value_6, value_8, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l642_998f1173c8_14 = value_14
                _roots.scopes[-1].append(local_t2p_l642_998f1173c8_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l642_998f1173c8_14
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = state.global_t2p_rt_core_ts_nativeAllocators_83418____57a834d471.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l642_998f1173c8_14
                        if value_20.tag != 7:
                            raise PortableFault(1, None)
                        value_21 = value_20._read(0)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l641_85da2fe7a1_3.get()
                        _stmt_stack[-1].append(value_22)
                        if not isinstance(value_19, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_19.check(state._heap, value_21, 1, "t2p: invalid weak-table handle")
                        value_19.set_entry(value_21, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l642_998f1173c8_14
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

_linked_fn_t2p_rt_core_ts_jsGetSuperKey_91948____3ca486d1b8 = False
def fn_t2p_rt_core_ts_jsGetSuperKey_91948____3ca486d1b8(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2):
    "Generated function: fn_t2p_rt_core_ts_jsGetSuperKey_91948____3ca486d1b8"
    global _linked_fn_t2p_rt_core_ts_jsGetSuperKey_91948____3ca486d1b8, unit_232313f05355, unit_4d89f1d7a209, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetSuperKey_91948____3ca486d1b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetSuperKey_91948____3ca486d1b8 = True
    with state._heap.frame(state, (local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l707_808941561b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing class home object for super")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l707_808941561b_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l710_4392852b6a_12 = value_12
                _roots.scopes[-1].append(local_t2p_l710_4392852b6a_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l708_5e30f2c0b4_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l711_e6ca9a797e_16 = value_16
                _roots.scopes[-1].append(local_t2p_l711_e6ca9a797e_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l710_4392852b6a_12
                value_19 = value_18.tag
                value_20 = value_19 == 1
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l710_4392852b6a_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l711_e6ca9a797e_16
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l710_4392852b6a_12
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l711_e6ca9a797e_16
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l709_b1faa52625_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_27, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d = False
def fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, local_t2p_l721_7cc20d5e03_2):
    "Generated function: fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d"
    global _linked_fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d = True
    with state._heap.frame(state, (local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, local_t2p_l721_7cc20d5e03_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l719_923b901014_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l719_923b901014_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_8)
                value_10 = not (value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l719_923b901014_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_12)
                        value_14 = value_13 + " is not a constructor"
                        value_15 = "" + value_14
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        raise _Return(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l721_7cc20d5e03_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_102989____0bbcb8f225(state, value_19)
                value_21 = not (value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l721_7cc20d5e03_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_23)
                        value_25 = value_24 + " is not a constructor"
                        value_26 = "" + value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        raise _Return(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l719_923b901014_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = value_29.tag
                value_31 = value_30 == 7
                if value_31:
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l719_923b901014_0.get()
                            if value_32.tag != 7:
                                raise PortableFault(1, None)
                            value_33 = value_32._read(0)
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = (value_34._fields[5].get() if value_34._addressed & (1 << 5) else value_34._fields[5])
                            value_36 = _storage._copy_1ace6f09ebc9cd(value_35, False)
                            local_t2p_l722_eadf510c11_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l722_eadf510c11_36.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _storage._read_tag_1ace6f09ebc9cd(value_38, _roots.operands[-1])
                            value_40 = value_39 == 1
                            if value_40:
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l719_923b901014_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l720_5eb1284116_1.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l721_7cc20d5e03_2.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyConstruct_251025____654f49c2d4(state, value_42, value_44, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    raise _Return(value_47)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_48 = local_t2p_l722_eadf510c11_36.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _storage._read_tag_1ace6f09ebc9cd(value_48, _roots.operands[-1])
                            value_50 = value_49 == 6
                            if value_50:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l722_eadf510c11_36.get()
                                    _stmt_stack[-1].append(value_51)
                                    if value_51.tag != 6:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.cells[0].get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l722_eadf510c11_36.get()
                                    _stmt_stack[-1].append(value_54)
                                    if value_54.tag != 6:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.cells[2].get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l720_5eb1284116_1.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_boundArguments_232043____438d69743d(state, value_56, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l719_923b901014_0.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l721_7cc20d5e03_2.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_62, value_64)
                                    if value_65:
                                        value_67 = local_t2p_l722_eadf510c11_36.get()
                                        _stmt_stack[-1].append(value_67)
                                        if value_67.tag != 6:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.cells[0].get()
                                        _stmt_stack[-1].append(value_68)
                                        value_66 = value_68
                                    else:
                                        value_69 = local_t2p_l721_7cc20d5e03_2.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_66 = value_69
                                    value_70 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = fn_t2p_rt_core_ts_jsConstructTarget_93141___199e3dbc2d(state, value_53, value_60, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    raise _Return(value_71)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_72 = local_t2p_l722_eadf510c11_36.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _storage._read_tag_1ace6f09ebc9cd(value_72, _roots.operands[-1])
                            value_74 = value_73 == 8
                            if value_74:
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l722_eadf510c11_36.get()
                                    _stmt_stack[-1].append(value_75)
                                    if value_75.tag != 8:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.cells[0].get()
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l721_7cc20d5e03_2.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l720_5eb1284116_1.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9(state, value_77, value_79, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    raise _Return(value_82)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_83 = local_t2p_l722_eadf510c11_36.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _storage._read_tag_1ace6f09ebc9cd(value_83, _roots.operands[-1])
                            value_85 = value_84 == 5
                            if value_85:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_86 = local_t2p_l721_7cc20d5e03_2.get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = value_88
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_89,))
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d(state, value_87, value_91)
                                        _stmt_stack[-1].append(value_92)
                                        local_t2p_l723_b1605f31d7_92 = _roots.bind(_Cell(value_92))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_94 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                        _stmt_stack[-1].append(value_94)
                                        if value_94 is None:
                                            raise PortableFault(1, None)
                                        value_95 = value_94.get()
                                        _stmt_stack[-1].append(value_95)
                                        def value_96():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_97 = local_t2p_l719_923b901014_0.get()
                                                    value_98 = local_t2p_l722_eadf510c11_36.get()
                                                    if value_98.tag != 5:
                                                        raise PortableFault(1, None)
                                                    value_99 = value_98.cells[0].get()
                                                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105000____bffe435ad8(value_97, value_99, True)
                                                    local_t2p_l724_f6c3da6884_100 = _roots.bind(_Cell(value_100))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_102 = _roots.keep(local_t2p_l724_f6c3da6884_100)
                                                value_103 = value_102
                                            return value_103
                                        value_104 = _roots.keep(value_96())
                                        value_105 = value_95.capacity
                                        try:
                                            value_95.cells.append(_Cell(value_104))
                                            value_106 = len(value_95.cells)
                                            value_95.capacity = value_105 if value_106 <= value_105 else max(value_106, max(1, value_105 * 2))
                                            if value_95.capacity != value_105:
                                                value_95.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_107 = None
                                        try:
                                            try:
                                                def value_109():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_110 = local_t2p_l722_eadf510c11_36.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            if value_110.tag != 5:
                                                                raise PortableFault(1, None)
                                                            value_111 = value_110.cells[1].get()
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = local_t2p_l719_923b901014_0.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = local_t2p_l721_7cc20d5e03_2.get()
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = local_t2p_l723_b1605f31d7_92.get()
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = local_t2p_l720_5eb1284116_1.get()
                                                            _stmt_stack[-1].append(value_115)
                                                            if value_111 is None:
                                                                raise PortableFault(1, None)
                                                            value_116 = value_111.invoke(value_112, value_113, value_114, value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            local_t2p_l725_4c74794d5e_116 = value_116
                                                            _roots.scopes[-1].append(local_t2p_l725_4c74794d5e_116)
                                                        with _roots.heap.statement_context:
                                                            value_118 = local_t2p_l725_4c74794d5e_116
                                                            value_119 = value_118.tag
                                                            value_120 = value_119 == 7
                                                            if value_120:
                                                                value_122 = local_t2p_l725_4c74794d5e_116
                                                                value_121 = value_122
                                                            else:
                                                                value_123 = local_t2p_l723_b1605f31d7_92.get()
                                                                _stmt_stack[-1].append(value_123)
                                                                value_121 = value_123
                                                            raise _Return(value_121)
                                                value_109()
                                            except _Thrown as value_108:
                                                raise
                                        except BaseException as value_108:
                                            value_107 = value_108
                                        if not isinstance(value_107, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_107):
                                                    def value_124():
                                                        with _roots.heap.statement_context:
                                                            value_125 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                                            _stmt_stack[-1].append(value_125)
                                                            if value_125 is None:
                                                                raise PortableFault(1, None)
                                                            value_126 = value_125.get()
                                                            _stmt_stack[-1].append(value_126)
                                                            value_127 = len(value_126.cells)
                                                            value_128 = int(value_127) & ((1 << 64) - 1)
                                                            value_129 = value_128 > 0
                                                            if value_129:
                                                                with _roots.heap.statement_context:
                                                                    value_130 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = state.global_t2p_rt_core_ts_sourceCallFrames_105143___db70baee23.get()
                                                                    _stmt_stack[-1].append(value_131)
                                                                    if value_131 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_132 = value_131.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = len(value_132.cells)
                                                                    value_134 = int(value_133) & ((1 << 64) - 1)
                                                                    value_135 = value_134 - 1
                                                                    value_136 = int(value_135) & ((1 << 64) - 1)
                                                                    if value_130 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_137 = value_130.get()
                                                                    _stmt_stack[-1].append(value_137)
                                                                    if value_136 < 0 or value_136 > len(value_137.cells):
                                                                        raise PortableFault(1, None)
                                                                    for value_138 in value_137.cells[value_136:]:
                                                                        value_138.clear()
                                                                    del value_137.cells[value_136:]
                                                            else:
                                                                pass
                                                    value_124()
                                            except BaseException as value_108:
                                                value_107 = value_108
                                        if value_107 is not None:
                                            raise value_107
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_139 = local_t2p_l722_eadf510c11_36.get()
                            _stmt_stack[-1].append(value_139)
                            value_140 = _storage._read_tag_1ace6f09ebc9cd(value_139, _roots.operands[-1])
                            value_141 = value_140 == 10
                            if value_141:
                                with _roots.heap.statement_context:
                                    value_142 = state.global_t2p_rt_core_ts_nativeAllocators_83418____57a834d471.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = local_t2p_l719_923b901014_0.get()
                                    _stmt_stack[-1].append(value_143)
                                    if value_143.tag != 7:
                                        raise PortableFault(1, None)
                                    value_144 = value_143._read(0)
                                    _stmt_stack[-1].append(value_144)
                                    if not isinstance(value_142, _WeakMap):
                                        raise PortableFault(1, "t2p: invalid weak-table handle")
                                    value_142.check(state._heap, value_144, 1, "t2p: invalid weak-table handle")
                                    value_145 = id(value_144) in value_142.entries
                                    if value_145:
                                        def value_146():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_147 = state.global_t2p_rt_core_ts_nativeAllocators_83418____57a834d471.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = local_t2p_l719_923b901014_0.get()
                                                    _stmt_stack[-1].append(value_148)
                                                    if value_148.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_149 = value_148._read(0)
                                                    _stmt_stack[-1].append(value_149)
                                                    def value_150():
                                                        def invoke(argument0, argument1):
                                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__7c65dd66bc(state, _Cell(argument0), _Cell(argument1))
                                                        def clone():
                                                            return value_150()
                                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__7c65dd66bc, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nativeAllocationBoundary__7c65dd66bc), (state, ))
                                                    value_151 = _roots.keep(value_150())
                                                    if not isinstance(value_147, _WeakMap):
                                                        raise PortableFault(1, "t2p: invalid weak-table handle")
                                                    value_147.check(state._heap, value_149, 1, "t2p: invalid weak-table handle")
                                                    value_152 = _roots.keep(value_147.entries.get(id(value_149)))
                                                    if value_152 is None:
                                                        value_153 = value_151
                                                    else:
                                                        value_153 = value_152[1]
                                                    value_154 = _roots.keep(value_153)
                                                    local_t2p_l726_e7c44aaf9c_154 = value_154
                                                    _roots.scopes[-1].append(local_t2p_l726_e7c44aaf9c_154)
                                                with _roots.heap.statement_context:
                                                    value_156 = local_t2p_l726_e7c44aaf9c_154
                                                    value_157 = local_t2p_l721_7cc20d5e03_2.get()
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = local_t2p_l720_5eb1284116_1.get()
                                                    _stmt_stack[-1].append(value_158)
                                                    if value_156 is None:
                                                        raise PortableFault(1, None)
                                                    value_159 = value_156.invoke(value_157, value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    raise _Return(value_159)
                                        value_146()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_160 = local_t2p_l719_923b901014_0.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = state.global_t2p_rt_core_ts_objectGlobalCache_14834___89f0078b22.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_161, value_163)
                                    value_165 = value_164
                                    if value_164:
                                        value_166 = local_t2p_l721_7cc20d5e03_2.get()
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = local_t2p_l719_923b901014_0.get()
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_167, value_169)
                                        value_165 = value_170
                                    if value_165:
                                        def value_171():
                                            _stmt_stack.append([])
                                            try:
                                                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_172)
                                                state._heap.poll()
                                                value_173 = _Cell(value_172)
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = local_t2p_l720_5eb1284116_1.get()
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_173, value_175)
                                                _stmt_stack[-1].append(value_176)
                                                raise _Return(value_176)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_171()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_177 = local_t2p_l721_7cc20d5e03_2.get()
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = local_t2p_l720_5eb1284116_1.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l722_eadf510c11_36.get()
                                    _stmt_stack[-1].append(value_181)
                                    if value_181.tag != 10:
                                        raise PortableFault(1, None)
                                    value_182 = value_181.cells[2].get()
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l719_923b901014_0.get()
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_nativeConstructPrototype__717eb855b5(state, value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_constructWith_96497____76d4c534de(state, value_178, value_180, value_183, value_187)
                                    _stmt_stack[-1].append(value_188)
                                    raise _Return(value_188)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_189 = local_t2p_l722_eadf510c11_36.get()
                            _stmt_stack[-1].append(value_189)
                            value_190 = _storage._read_tag_1ace6f09ebc9cd(value_189, _roots.operands[-1])
                            value_191 = value_190 == 11
                            if value_191:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_192 = local_t2p_l719_923b901014_0.get()
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5(state, value_193)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_195 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8599_6415206a74.get()
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = local_t2p_l719_923b901014_0.get()
                                        _stmt_stack[-1].append(value_196)
                                        if value_196.tag != 7:
                                            raise PortableFault(1, None)
                                        value_197 = value_196._read(0)
                                        _stmt_stack[-1].append(value_197)
                                        if not isinstance(value_195, _WeakMap):
                                            raise PortableFault(1, "t2p: invalid weak-table handle")
                                        value_195.check(state._heap, value_197, 1, "t2p: invalid weak-table handle")
                                        value_198 = id(value_197) in value_195.entries
                                        if value_198:
                                            def value_199():
                                                _stmt_stack.append([])
                                                try:
                                                    value_200 = local_t2p_l721_7cc20d5e03_2.get()
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = _Cell(value_200)
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_requireDerivedPrototype_8_f8eb38c4da(state, value_201)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_199()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_203 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                                        value_204 = value_203
                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_204,))
                                        local_t2p_l727_e2574c6b2b_205 = _roots.bind(_Cell(value_205))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_207 = local_t2p_l719_923b901014_0.get()
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _storage._equal_e18b50ad06c684(value_207, value_208)
                                        value_210 = value_209
                                        if not value_209:
                                            value_211 = local_t2p_l719_923b901014_0.get()
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = state.global_t2p_rt_core_ts_typeErrorClassCache_14440_0a83c92411.get()
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _storage._equal_e18b50ad06c684(value_211, value_212)
                                            value_210 = value_213
                                        value_214 = value_210
                                        if not value_210:
                                            value_215 = local_t2p_l719_923b901014_0.get()
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5.get()
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _storage._equal_e18b50ad06c684(value_215, value_216)
                                            value_214 = value_217
                                        value_218 = value_214
                                        if not value_214:
                                            value_219 = local_t2p_l719_923b901014_0.get()
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_145_a626c02747.get()
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _storage._equal_e18b50ad06c684(value_219, value_220)
                                            value_218 = value_221
                                        value_222 = value_218
                                        if not value_218:
                                            value_223 = local_t2p_l719_923b901014_0.get()
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = state.global_t2p_rt_core_ts_referenceErrorClassCache__64e0de78be.get()
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _storage._equal_e18b50ad06c684(value_223, value_224)
                                            value_222 = value_225
                                        value_226 = value_222
                                        if not value_222:
                                            value_227 = local_t2p_l719_923b901014_0.get()
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = state.global_t2p_rt_core_ts_mapClassCache_14732____3abbbecb2f.get()
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = _storage._equal_e18b50ad06c684(value_227, value_228)
                                            value_226 = value_229
                                        value_230 = value_226
                                        if not value_226:
                                            value_231 = local_t2p_l719_923b901014_0.get()
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d.get()
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = _storage._equal_e18b50ad06c684(value_231, value_232)
                                            value_230 = value_233
                                        if value_230:
                                            def value_234():
                                                _stmt_stack.append([])
                                                try:
                                                    value_235 = local_t2p_l719_923b901014_0.get()
                                                    _stmt_stack[-1].append(value_235)
                                                    value_236 = _Cell(value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = _Cell("prototype")
                                                    _stmt_stack[-1].append(value_237)
                                                    value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_236, value_237)
                                                    _stmt_stack[-1].append(value_238)
                                                    local_t2p_l727_e2574c6b2b_205.value = value_238
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_234()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_239 = local_t2p_l721_7cc20d5e03_2.get()
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = local_t2p_l727_e2574c6b2b_205.get()
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_constructReceiver_96259___06d1a19c3d(state, value_240, value_242)
                                        _stmt_stack[-1].append(value_243)
                                        local_t2p_l728_caa1846780_243 = value_243
                                        _roots.scopes[-1].append(local_t2p_l728_caa1846780_243)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_245 = local_t2p_l722_eadf510c11_36.get()
                                        _stmt_stack[-1].append(value_245)
                                        if value_245.tag != 11:
                                            raise PortableFault(1, None)
                                        value_246 = value_245.cells[1].get()
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = local_t2p_l728_caa1846780_243
                                        value_248 = local_t2p_l720_5eb1284116_1.get()
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = local_t2p_l721_7cc20d5e03_2.get()
                                        _stmt_stack[-1].append(value_249)
                                        if value_246 is None:
                                            raise PortableFault(1, None)
                                        value_250 = value_246.invoke(value_247, value_248, value_249)
                                        _stmt_stack[-1].append(value_250)
                                        local_t2p_l729_b24802e782_250 = value_250
                                        _roots.scopes[-1].append(local_t2p_l729_b24802e782_250)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_252 = local_t2p_l729_b24802e782_250
                                        value_253 = value_252.tag
                                        value_254 = value_253 == 7
                                        if value_254:
                                            value_256 = local_t2p_l729_b24802e782_250
                                            value_255 = value_256
                                        else:
                                            value_257 = local_t2p_l728_caa1846780_243
                                            value_255 = value_257
                                        raise _Return(value_255)
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_258 = _Cell("t2p: missing constructor implementation")
                _stmt_stack[-1].append(value_258)
                value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_258)
                _stmt_stack[-1].append(value_259)
                raise _Return(value_259)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsSuperConstructValue_980_1d25e8eb9b = False
def fn_t2p_rt_core_ts_jsSuperConstructValue_980_1d25e8eb9b(state, local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3):
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstructValue_980_1d25e8eb9b"
    global _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_980_1d25e8eb9b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_980_1d25e8eb9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsSuperConstructValue_980_1d25e8eb9b = True
    with state._heap.frame(state, (local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l751_0ff01b33b6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l752_f592c34038_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l753_373fe7cb50_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l754_13cbea76dc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l754_13cbea76dc_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_superConstructValue_98394_21612b6eb2(state, value_6, value_8, value_10, value_12, value_14, value_15)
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

_linked_fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24 = False
def fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24(state, local_t2p_l833_1647a4a6e9_0, local_t2p_l834_20f6b72b5c_1):
    "Generated function: fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24"
    global _linked_fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_captureStackTrace_108335__ad82a85c24 = True
    with state._heap.frame(state, (local_t2p_l833_1647a4a6e9_0, local_t2p_l834_20f6b72b5c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_errorClassCache_14387____b8a2385e1d.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l834_20f6b72b5c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsCaptureStackTrace_10854_65a0015403(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90 = False
def fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90(state, local_t2p_l844_629c53ca5e_0):
    "Generated function: fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90"
    global _linked_fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90 = True
    with state._heap.frame(state, (local_t2p_l844_629c53ca5e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l844_629c53ca5e_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c(state, value_3, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l845_203952d32f_9 = value_9
                _roots.scopes[-1].append(local_t2p_l845_203952d32f_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l845_203952d32f_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("prototype")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l846_4f06959680_14 = value_14
                _roots.scopes[-1].append(local_t2p_l846_4f06959680_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l846_4f06959680_14
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l846_4f06959680_14
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("name")
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l844_629c53ca5e_0.get()
                        value_24 = value_23
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_21, value_22, value_26, value_27, value_28, value_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l846_4f06959680_14
                        if value_31.tag != 7:
                            raise PortableFault(1, None)
                        value_32 = value_31._read(0)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("message")
                        _stmt_stack[-1].append(value_34)
                        value_35 = ""
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_33, value_34, value_37, value_38, value_39, value_40)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l845_203952d32f_9
                value_43 = value_42.tag
                value_44 = value_43 == 7
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l845_203952d32f_9
                        if value_45.tag != 7:
                            raise PortableFault(1, None)
                        value_46 = value_45._read(0)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l844_629c53ca5e_0.get()
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_47, value_49)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l845_203952d32f_9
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

_linked_fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0 = False
def fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, local_t2p_l875_a1e9e482e6_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0"
    global _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0 = True
    with state._heap.frame(state, (local_t2p_l875_a1e9e482e6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l875_a1e9e482e6_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 6
                if value_4:
                    value_6 = local_t2p_l875_a1e9e482e6_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87(state, value_8)
                    value_5 = value_9
                else:
                    value_10 = local_t2p_l875_a1e9e482e6_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_11)
                    value_5 = value_12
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

_linked_fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe = False
def fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe(state, local_t2p_l1022_a0269abee9_0, local_t2p_l1023_c295018892_1):
    "Generated function: fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe"
    global _linked_fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_booleanValueOf_135160____ad348818fe = True
    with state._heap.frame(state, (local_t2p_l1022_a0269abee9_0, local_t2p_l1023_c295018892_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1022_a0269abee9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("valueOf")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69 = False
def fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69(state, local_t2p_l1365_b7974e2deb_0, local_t2p_l1366_2ccc6e7158_1, local_t2p_l1367_ce48224e42_2, local_t2p_l1368_9f37d3b063_3):
    "Generated function: fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69"
    global _linked_fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69, unit_73e301235121, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_trimUnits_169633____e0af86cd69 = True
    with state._heap.frame(state, (local_t2p_l1365_b7974e2deb_0, local_t2p_l1366_2ccc6e7158_1, local_t2p_l1367_ce48224e42_2, local_t2p_l1368_9f37d3b063_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1365_b7974e2deb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1366_2ccc6e7158_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1369_e6ab000651_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1369_e6ab000651_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1370_e51ccdc48c_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l1369_e6ab000651_9
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                local_t2p_l1371_3aa010e72e_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1367_ce48224e42_2.get()
                if value_18:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l1370_e51ccdc48c_10
                                value_20 = local_t2p_l1371_3aa010e72e_16
                                value_21 = value_19 < value_20
                                value_22 = value_21
                                if value_21:
                                    value_23 = local_t2p_l1369_e6ab000651_9
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l1370_e51ccdc48c_10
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
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_29)
                                    value_22 = value_30
                                value_31 = value_22
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_31:
                                break
                            try:
                                try:
                                    value_32 = local_t2p_l1370_e51ccdc48c_10
                                    value_33 = value_32 + 1.0
                                    local_t2p_l1370_e51ccdc48c_10 = value_33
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l1368_9f37d3b063_3.get()
                if value_34:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l1371_3aa010e72e_16
                                value_36 = local_t2p_l1370_e51ccdc48c_10
                                value_37 = value_35 > value_36
                                value_38 = value_37
                                if value_37:
                                    value_39 = local_t2p_l1369_e6ab000651_9
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l1371_3aa010e72e_16
                                    value_42 = value_41 - 1.0
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_40.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_40.cells[value_44].get()
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_46)
                                    value_38 = value_47
                                value_48 = value_38
                            except (_Return, _Thrown) as _stmt_error:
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
                                try:
                                    value_49 = local_t2p_l1371_3aa010e72e_16
                                    value_50 = value_49 - 1.0
                                    local_t2p_l1371_3aa010e72e_16 = value_50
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1369_e6ab000651_9
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1370_e51ccdc48c_10
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1371_3aa010e72e_16
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_52, value_54, value_56)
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

_linked_fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf = False
def fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf(state, local_t2p_l1500_256fbf4309_0, local_t2p_l1501_29f929da22_1):
    "Generated function: fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf"
    global _linked_fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf = True
    with state._heap.frame(state, (local_t2p_l1500_256fbf4309_0, local_t2p_l1501_29f929da22_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1500_256fbf4309_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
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
                value_6 = local_t2p_l1501_29f929da22_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1502_4282b984c5_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1502_4282b984c5_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1502_4282b984c5_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("search")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1503_c15165fe78_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1503_c15165fe78_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1503_c15165fe78_14
                value_17 = value_16.tag
                value_18 = value_17 != 0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1503_c15165fe78_14
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1502_4282b984c5_9
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l1500_256fbf4309_0.get()
                                value_24 = _Cell(value_23)
                                value_25 = _Vector([value_24], 1)
                                local_t2p_l1504_5bcf5dec1c_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l1504_5bcf5dec1c_25)
                            value_28 = value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_20, value_22, value_29)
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
                value_31 = local_t2p_l1500_256fbf4309_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                _stmt_stack[-1].append(value_35)
                state._heap.poll()
                local_t2p_l1505_d5ef840ef8_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1505_d5ef840ef8_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_40)
                state._heap.poll()
                with _roots.heap.scope_context:
                    try:
                        value_41 = local_t2p_l1502_4282b984c5_9
                        value_42 = _Cell(value_41)
                        value_43 = _Vector([value_42], 1)
                        local_t2p_l1506_64be332e84_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1506_64be332e84_43)
                    value_46 = value_45
                if value_39 is None:
                    raise PortableFault(1, None)
                value_47 = value_39.invoke(value_40, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1507_9728d5a870_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1507_9728d5a870_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1507_9728d5a870_47
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("search")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1507_9728d5a870_47
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l1505_d5ef840ef8_35
                        value_59 = _Cell(value_58)
                        value_60 = _Vector([value_59], 1)
                        local_t2p_l1508_b6b480bde9_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l1508_b6b480bde9_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_55, value_57, value_64)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4 = False
def fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4(state, local_t2p_l1921_250bb7ad7b_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4"
    global _linked_fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_sortHalf_214579____a7025aecf4 = True
    with state._heap.frame(state, (local_t2p_l1921_250bb7ad7b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1921_250bb7ad7b_0.get()
                if 2.0 == 0.0:
                    value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 2.0))
                else:
                    value_3 = value_2 / 2.0
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_374827____53837ef41e(state, value_4)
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

_linked_fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9 = False
def fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9(state, local_t2p_l2100_975617c521_0, local_t2p_l2101_1e0f983156_1):
    "Generated function: fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9"
    global _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectToStringBuiltin_230_31ee5b93c9 = True
    with state._heap.frame(state, (local_t2p_l2100_975617c521_0, local_t2p_l2101_1e0f983156_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = "[object Undefined]"
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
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
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 1
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = "[object Null]"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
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
            try:
                local_t2p_l2102_2598e014ed_12 = "Object"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14.tag
                value_16 = value_15 == 4
                if value_16:
                    try:
                        local_t2p_l2102_2598e014ed_12 = "String"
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
                value_17 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17.tag
                value_19 = value_18 == 3
                if value_19:
                    try:
                        local_t2p_l2102_2598e014ed_12 = "Number"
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
                value_20 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = value_20.tag
                value_22 = value_21 == 2
                if value_22:
                    try:
                        local_t2p_l2102_2598e014ed_12 = "Boolean"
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
                value_23 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_24)
                if value_25:
                    try:
                        local_t2p_l2102_2598e014ed_12 = "Array"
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
                value_26 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 == 7
                if value_28:
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l2100_975617c521_0.get()
                            if value_29.tag != 7:
                                raise PortableFault(1, None)
                            value_30 = value_29._read(0)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
                            value_33 = _storage._copy_1ace6f09ebc9cd(value_32, False)
                            local_t2p_l2103_5cfb7cc800_33 = value_33
                            _roots.scopes[-1].append(local_t2p_l2103_5cfb7cc800_33)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l2100_975617c521_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_36)
                            if value_37:
                                try:
                                    local_t2p_l2102_2598e014ed_12 = "Function"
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
                            value_38 = local_t2p_l2103_5cfb7cc800_33
                            value_39 = _storage._read_tag_1ace6f09ebc9cd(value_38, _roots.operands[-1])
                            value_40 = value_39 == 22
                            if value_40:
                                try:
                                    local_t2p_l2102_2598e014ed_12 = "RegExp"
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
                            value_41 = local_t2p_l2103_5cfb7cc800_33
                            value_42 = _storage._read_tag_1ace6f09ebc9cd(value_41, _roots.operands[-1])
                            value_43 = value_42 == 2
                            if value_43:
                                try:
                                    local_t2p_l2102_2598e014ed_12 = "Date"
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
                            value_44 = local_t2p_l2103_5cfb7cc800_33
                            value_45 = _storage._read_tag_1ace6f09ebc9cd(value_44, _roots.operands[-1])
                            value_46 = value_45 == 12
                            value_47 = value_46
                            if not value_46:
                                value_48 = local_t2p_l2103_5cfb7cc800_33
                                value_49 = _storage._read_tag_1ace6f09ebc9cd(value_48, _roots.operands[-1])
                                value_50 = value_49 == 32
                                value_51 = value_50
                                if value_50:
                                    value_52 = local_t2p_l2100_975617c521_0.get()
                                    _stmt_stack[-1].append(value_52)
                                    if value_52.tag != 7:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._read(0)
                                    _stmt_stack[-1].append(value_53)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = (value_54._fields[7].get() if value_54._addressed & (1 << 7) else value_54._fields[7])
                                    value_56 = value_55 == "Error"
                                    value_51 = value_56
                                value_47 = value_51
                            if value_47:
                                try:
                                    local_t2p_l2102_2598e014ed_12 = "Error"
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
                            value_57 = local_t2p_l2103_5cfb7cc800_33
                            value_58 = _storage._read_tag_1ace6f09ebc9cd(value_57, _roots.operands[-1])
                            value_59 = value_58 == 31
                            if value_59:
                                try:
                                    local_t2p_l2102_2598e014ed_12 = "Arguments"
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
                            value_60 = local_t2p_l2103_5cfb7cc800_33
                            value_61 = _storage._read_tag_1ace6f09ebc9cd(value_60, _roots.operands[-1])
                            value_62 = value_61 == 21
                            if value_62:
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l2103_5cfb7cc800_33
                                    if value_63.tag != 21:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.cells[0].get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = value_64.tag
                                    value_66 = value_65 == 4
                                    if value_66:
                                        def value_67():
                                            nonlocal local_t2p_l2102_2598e014ed_12
                                            try:
                                                local_t2p_l2102_2598e014ed_12 = "String"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_67()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l2103_5cfb7cc800_33
                                    if value_68.tag != 21:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.cells[0].get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = value_69.tag
                                    value_71 = value_70 == 3
                                    if value_71:
                                        def value_72():
                                            nonlocal local_t2p_l2102_2598e014ed_12
                                            try:
                                                local_t2p_l2102_2598e014ed_12 = "Number"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_72()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l2103_5cfb7cc800_33
                                    if value_73.tag != 21:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.cells[0].get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = value_74.tag
                                    value_76 = value_75 == 2
                                    if value_76:
                                        def value_77():
                                            nonlocal local_t2p_l2102_2598e014ed_12
                                            try:
                                                local_t2p_l2102_2598e014ed_12 = "Boolean"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_77()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("toStringTag")
                _stmt_stack[-1].append(value_80)
                value_81 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_82)
                _stmt_stack[-1].append(value_83)
                local_t2p_l2104_b1b175acc2_83 = value_83
                _roots.scopes[-1].append(local_t2p_l2104_b1b175acc2_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l2104_b1b175acc2_83
                value_86 = value_85.tag
                value_87 = value_86 == 4
                if value_87:
                    try:
                        value_88 = local_t2p_l2104_b1b175acc2_83
                        if value_88.tag != 4:
                            raise PortableFault(1, None)
                        value_89 = value_88._read(0)
                        local_t2p_l2102_2598e014ed_12 = value_89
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
                value_90 = local_t2p_l2102_2598e014ed_12
                value_91 = "[object " + value_90
                value_92 = value_91 + "]"
                value_93 = value_92
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                _stmt_stack[-1].append(value_94)
                state._heap.poll()
                _roots.operands[0].append(value_94)
                return value_94
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520 = False
def fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, local_t2p_l2161_f4c16a19cc_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520"
    global _linked_fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520 = True
    with state._heap.frame(state, (local_t2p_l2161_f4c16a19cc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2161_f4c16a19cc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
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
                value_5 = local_t2p_l2161_f4c16a19cc_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_1ace6f09ebc9cd(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                if value_10:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2161_f4c16a19cc_0.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("isExtensible")
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_12, value_13)
                            _stmt_stack[-1].append(value_14)
                            local_t2p_l2162_9f7c4d84a0_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l2162_9f7c4d84a0_14)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_16 = local_t2p_l2162_9f7c4d84a0_14
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            local_t2p_l2163_6d3055cabd_18 = value_18
                            _roots.scopes[-1].append(local_t2p_l2163_6d3055cabd_18)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_20 = local_t2p_l2162_9f7c4d84a0_14
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                            local_t2p_l2164_d42d538b08_22 = value_22
                            _roots.scopes[-1].append(local_t2p_l2164_d42d538b08_22)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l2164_d42d538b08_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("isExtensible")
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            local_t2p_l2165_2db45e4e8b_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l2165_2db45e4e8b_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l2165_2db45e4e8b_27
                            value_30 = value_29.tag
                            value_31 = value_30 == 0
                            if value_31:
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l2163_6d3055cabd_18
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_33)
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l2165_2db45e4e8b_27
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l2164_d42d538b08_22
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                try:
                                    value_39 = local_t2p_l2163_6d3055cabd_18
                                    value_40 = _Cell(value_39)
                                    value_41 = _Vector([value_40], 1)
                                    local_t2p_l2166_d0676de4a1_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l2166_d0676de4a1_41)
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_36, value_38, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                            local_t2p_l2167_87c3888e67_48 = value_48
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l2163_6d3055cabd_18
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_51)
                            local_t2p_l2168_ed4a0afd03_52 = value_52
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l2167_87c3888e67_48
                            value_55 = local_t2p_l2168_ed4a0afd03_52
                            value_56 = value_54 != value_55
                            if value_56:
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l2168_ed4a0afd03_52
                                    if value_57:
                                        value_58 = "true"
                                    else:
                                        value_58 = "false"
                                    value_59 = "'isExtensible' on proxy: trap result does not reflect extensibility of proxy target (which is '" + value_58
                                    value_60 = value_59 + "')"
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_61)
                                    _stmt_stack[-1].append(value_62)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_63 = local_t2p_l2167_87c3888e67_48
                            return value_63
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
                value_64 = local_t2p_l2161_f4c16a19cc_0.get()
                if value_64.tag != 7:
                    raise PortableFault(1, None)
                value_65 = value_64._read(0)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                value_67 = (value_66._fields[8].get() if value_66._addressed & (1 << 8) else value_66._fields[8])
                return value_67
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

_linked_fn_t2p_rt_core_ts_reflectSet_243123____fea5980629 = False
def fn_t2p_rt_core_ts_reflectSet_243123____fea5980629(state, local_t2p_l2198_0cc618c779_0, local_t2p_l2199_cf8cf7ed6a_1):
    "Generated function: fn_t2p_rt_core_ts_reflectSet_243123____fea5980629"
    global _linked_fn_t2p_rt_core_ts_reflectSet_243123____fea5980629, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_reflectSet_243123____fea5980629:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_reflectSet_243123____fea5980629 = True
    with state._heap.frame(state, (local_t2p_l2198_0cc618c779_0, local_t2p_l2199_cf8cf7ed6a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2199_cf8cf7ed6a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2200_6ccf5f0f22_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2200_6ccf5f0f22_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2200_6ccf5f0f22_6
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.set called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                value_13 = local_t2p_l2199_cf8cf7ed6a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2201_f1a41e2beb_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2201_f1a41e2beb_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2200_6ccf5f0f22_6
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2201_f1a41e2beb_18
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2199_cf8cf7ed6a_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2199_cf8cf7ed6a_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_33 < 4.0
                if value_34:
                    value_36 = local_t2p_l2200_6ccf5f0f22_6
                    value_35 = value_36
                else:
                    value_37 = local_t2p_l2199_cf8cf7ed6a_1.get()
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(3.0)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_38, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_35 = value_40
                value_41 = _Cell(value_35)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setWithReceiver_241023____4736c19113(state, value_21, value_23, value_28, value_41)
                value_43 = value_42
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                _stmt_stack[-1].append(value_44)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac = False
def fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac(state, local_t2p_l2312_39f143f72d_0, local_t2p_l2313_f76e56e56b_1, local_t2p_l2314_7dab02c903_2, local_t2p_l2315_05af16211f_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac"
    global _linked_fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyDefineMode_254398____02bbb78fac = True
    with state._heap.frame(state, (local_t2p_l2312_39f143f72d_0, local_t2p_l2313_f76e56e56b_1, local_t2p_l2314_7dab02c903_2, local_t2p_l2315_05af16211f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2312_39f143f72d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2316_c84f0e425d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2316_c84f0e425d_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l2316_c84f0e425d_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                local_t2p_l2317_ae34ba79f8_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2317_ae34ba79f8_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = local_t2p_l2316_c84f0e425d_8
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                local_t2p_l2318_98d28950ba_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2318_98d28950ba_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2318_98d28950ba_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l2319_1924a1e5c4_21 = value_21
                _roots.scopes[-1].append(local_t2p_l2319_1924a1e5c4_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2319_1924a1e5c4_21
                value_24 = value_23.tag
                value_25 = value_24 == 0
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l2315_05af16211f_3.get()
                        value_27 = not (value_26)
                        if value_27:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l2317_ae34ba79f8_12
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l2313_f76e56e56b_1.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l2314_7dab02c903_2.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_internalDefine_240441____18800007b4(state, value_29, value_31, value_33)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2317_ae34ba79f8_12
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l2313_f76e56e56b_1.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l2314_7dab02c903_2.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineNormalizedProperty__c644b570b9(state, value_36, value_38, value_40)
                        _stmt_stack[-1].append(value_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_42)
                local_t2p_l2320_6cf7db83e5_42 = value_42
                _roots.scopes[-1].append(local_t2p_l2320_6cf7db83e5_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = [_Cell(item) for item in ("value", "writable", "get", "set", "enumerable", "configurable",)]
                        value_45 = _Vector(value_44, 6)
                        local_t2p_l2321_3677a5889c_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l2321_3677a5889c_45)
                    value_48 = value_47
                local_t2p_l2322_7ee6a8643f_48 = value_48
                _roots.scopes[-1].append(local_t2p_l2322_7ee6a8643f_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2323_73a0d0e405_49 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_51 = local_t2p_l2323_73a0d0e405_49
                            value_52 = local_t2p_l2322_7ee6a8643f_48
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            value_54 = len(value_53.cells)
                            value_55 = int(value_54) & ((1 << 64) - 1)
                            value_56 = float(value_55)
                            value_57 = value_51 < value_56
                            value_58 = value_57
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_58:
                            break
                        try:
                            try:
                                value_59 = local_t2p_l2322_7ee6a8643f_48
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                value_61 = local_t2p_l2323_73a0d0e405_49
                                value_62 = value_61
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_60.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_60.cells[value_63].get()
                                local_t2p_l2324_3ca9a449fc_64 = value_64
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_66 = local_t2p_l2314_7dab02c903_2.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l2324_3ca9a449fc_64
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_67, value_69)
                                if value_70:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l2320_6cf7db83e5_42
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l2324_3ca9a449fc_64
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l2314_7dab02c903_2.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l2324_3ca9a449fc_64
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_72, value_74, value_80)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_82 = local_t2p_l2323_73a0d0e405_49
                                value_83 = value_82 + 1.0
                                local_t2p_l2323_73a0d0e405_49 = value_83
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
                value_84 = local_t2p_l2313_f76e56e56b_1.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_85)
                value_87 = "'" + value_86
                value_88 = value_87 + "'"
                local_t2p_l2325_789cbcde28_88 = value_88
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2326_9b686c294e_89 = "'defineProperty' on proxy: trap returned "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l2319_1924a1e5c4_21
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l2318_98d28950ba_16
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                with _roots.heap.scope_context:
                    try:
                        value_95 = local_t2p_l2317_ae34ba79f8_12
                        value_96 = _Cell(value_95)
                        value_97 = local_t2p_l2313_f76e56e56b_1.get()
                        value_98 = _Cell(value_97)
                        value_99 = local_t2p_l2320_6cf7db83e5_42
                        value_100 = _Cell(value_99)
                        value_101 = _Vector([value_96, value_98, value_100], 3)
                        local_t2p_l2327_98267f3242_101 = _roots.bind(_Cell(value_101))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = _roots.keep(local_t2p_l2327_98267f3242_101)
                    value_104 = value_103
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_92, value_94, value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_107)
                value_109 = not (value_108)
                if value_109:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l2315_05af16211f_3.get()
                        if value_110:
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l2326_9b686c294e_89
                                value_112 = value_111 + "falsish for property "
                                value_113 = local_t2p_l2325_789cbcde28_88
                                value_114 = value_112 + value_113
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_115)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_117)
                state._heap.poll()
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                with _roots.heap.scope_context:
                    try:
                        value_119 = local_t2p_l2317_ae34ba79f8_12
                        value_120 = _Cell(value_119)
                        value_121 = local_t2p_l2313_f76e56e56b_1.get()
                        value_122 = _Cell(value_121)
                        value_123 = _Vector([value_120, value_122], 2)
                        local_t2p_l2328_da0195a850_123 = _roots.bind(_Cell(value_123))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = _roots.keep(local_t2p_l2328_da0195a850_123)
                    value_126 = value_125
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_118, value_127)
                _stmt_stack[-1].append(value_128)
                local_t2p_l2329_8e6d2ee034_128 = value_128
                _roots.scopes[-1].append(local_t2p_l2329_8e6d2ee034_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l2317_ae34ba79f8_12
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_131)
                local_t2p_l2330_255b5c6196_132 = value_132
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l2314_7dab02c903_2.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("configurable")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_135, value_136)
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l2314_7dab02c903_2.get()
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = _Cell("configurable")
                    _stmt_stack[-1].append(value_141)
                    value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_143)
                    value_145 = not (value_144)
                    value_138 = value_145
                local_t2p_l2331_76127f7e43_145 = value_138
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_147 = local_t2p_l2329_8e6d2ee034_128
                value_148 = value_147.tag
                value_149 = value_148 == 0
                value_150 = value_149
                if value_149:
                    value_151 = local_t2p_l2330_255b5c6196_132
                    value_152 = not (value_151)
                    value_150 = value_152
                if value_150:
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l2326_9b686c294e_89
                        value_154 = value_153 + "truish for adding property "
                        value_155 = local_t2p_l2325_789cbcde28_88
                        value_156 = value_154 + value_155
                        value_157 = value_156 + "  to the non-extensible proxy target"
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_158)
                        _stmt_stack[-1].append(value_159)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_160 = local_t2p_l2329_8e6d2ee034_128
                value_161 = value_160.tag
                value_162 = value_161 != 0
                value_163 = value_162
                if value_162:
                    value_164 = local_t2p_l2329_8e6d2ee034_128
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l2314_7dab02c903_2.get()
                    _stmt_stack[-1].append(value_166)
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l2330_255b5c6196_132
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_compatibleDescriptor_2391_28158e43d7(state, value_165, value_167, value_169)
                    value_171 = not (value_170)
                    value_163 = value_171
                if value_163:
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l2326_9b686c294e_89
                        value_173 = value_172 + "truish for adding property "
                        value_174 = local_t2p_l2325_789cbcde28_88
                        value_175 = value_173 + value_174
                        value_176 = value_175 + "  that is incompatible with the existing property in the proxy target"
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_177)
                        _stmt_stack[-1].append(value_178)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_179 = local_t2p_l2331_76127f7e43_145
                value_180 = value_179
                if value_179:
                    value_181 = local_t2p_l2329_8e6d2ee034_128
                    value_182 = value_181.tag
                    value_183 = value_182 == 0
                    value_184 = value_183
                    if not value_183:
                        value_185 = local_t2p_l2329_8e6d2ee034_128
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("configurable")
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_186, value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_189)
                        value_184 = value_190
                    value_180 = value_184
                if value_180:
                    _stmt_stack.append([])
                    try:
                        value_191 = local_t2p_l2326_9b686c294e_89
                        value_192 = value_191 + "truish for defining non-configurable property "
                        value_193 = local_t2p_l2325_789cbcde28_88
                        value_194 = value_192 + value_193
                        value_195 = value_194 + " which is either non-existent or configurable in the proxy target"
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_196)
                        _stmt_stack[-1].append(value_197)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_198 = local_t2p_l2329_8e6d2ee034_128
                value_199 = value_198.tag
                value_200 = value_199 != 0
                value_201 = value_200
                if value_200:
                    value_202 = local_t2p_l2329_8e6d2ee034_128
                    value_203 = _Cell(value_202)
                    _stmt_stack[-1].append(value_203)
                    value_204 = _Cell("configurable")
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_203, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = _Cell(value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_206)
                    value_208 = not (value_207)
                    value_201 = value_208
                value_209 = value_201
                if value_201:
                    value_210 = local_t2p_l2329_8e6d2ee034_128
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    value_212 = _Cell("writable")
                    _stmt_stack[-1].append(value_212)
                    value_213 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_211, value_212)
                    value_209 = value_213
                value_214 = value_209
                if value_209:
                    value_215 = local_t2p_l2329_8e6d2ee034_128
                    value_216 = _Cell(value_215)
                    _stmt_stack[-1].append(value_216)
                    value_217 = _Cell("writable")
                    _stmt_stack[-1].append(value_217)
                    value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_219)
                    value_214 = value_220
                value_221 = value_214
                if value_214:
                    value_222 = local_t2p_l2314_7dab02c903_2.get()
                    _stmt_stack[-1].append(value_222)
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = _Cell("writable")
                    _stmt_stack[-1].append(value_224)
                    value_225 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_223, value_224)
                    value_221 = value_225
                value_226 = value_221
                if value_221:
                    value_227 = local_t2p_l2314_7dab02c903_2.get()
                    _stmt_stack[-1].append(value_227)
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    value_229 = _Cell("writable")
                    _stmt_stack[-1].append(value_229)
                    value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                    _stmt_stack[-1].append(value_230)
                    value_231 = _Cell(value_230)
                    _stmt_stack[-1].append(value_231)
                    value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_231)
                    value_233 = not (value_232)
                    value_226 = value_233
                if value_226:
                    _stmt_stack.append([])
                    try:
                        value_234 = local_t2p_l2326_9b686c294e_89
                        value_235 = value_234 + "truish for defining non-configurable property "
                        value_236 = local_t2p_l2325_789cbcde28_88
                        value_237 = value_235 + value_236
                        value_238 = value_237 + " which cannot be non-writable, unless there exists a corresponding non-configurable, non-writable own property of the target object."
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_239)
                        _stmt_stack[-1].append(value_240)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec = False
def fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_270137____1fdb4aeaec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("name")
                _stmt_stack[-1].append(value_3)
                value_4 = ""
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967 = False
def fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967 = True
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
                value_3 = _Cell("join")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayJoin_196688____781d3b9aef), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea = False
def fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271802____de74ecd2ea = True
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
                value_3 = _Cell("findLastIndex")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFindLastIndex_204736_16af8a1108), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd = False
def fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd = True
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
                value_3 = _Cell("charAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringCharAt_165064____bf773a02aa), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf = False
def fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272692____08a631edcf = True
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
                value_3 = _Cell("at")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273362____655596a9df = False
def fn_t2p_rt_core_ts_t2p_top_273362____655596a9df(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273362____655596a9df"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273362____655596a9df, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273362____655596a9df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273362____655596a9df = True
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
                value_3 = _Cell("trimRight")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringTrimEnd_170215____ef0cadad10), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4 = False
def fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273870____1275aa22d4 = True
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
                value_3 = _Cell("search")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringSearch_177814____ee1c0f5fdf), (state, ))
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

_linked_fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70 = False
def fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, local_t2p_l2498_a9388efdb3_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70"
    global _linked_fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70, unit_232313f05355, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70 = True
    with state._heap.frame(state, (local_t2p_l2498_a9388efdb3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2498_a9388efdb3_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2498_a9388efdb3_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l2499_5ceae92f47_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2499_5ceae92f47_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l2499_5ceae92f47_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 26
                            value_14 = value_13
                            if value_13:
                                value_15 = local_t2p_l2499_5ceae92f47_9
                                if value_15.tag != 26:
                                    raise PortableFault(1, None)
                                value_16 = value_15.cells[0].get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                                value_19 = not (value_18)
                                value_14 = value_19
                            if value_14:
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = local_t2p_l2499_5ceae92f47_9
                                        if value_20.tag != 26:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.cells[0].get()
                                        local_t2p_l2500_fc8fcd43c5_21 = value_21
                                        _roots.scopes[-1].append(local_t2p_l2500_fc8fcd43c5_21)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_23 = None
                                        try:
                                            value_25 = local_t2p_l2500_fc8fcd43c5_21
                                            if value_25 is None:
                                                raise PortableFault(1, None)
                                            value_26 = value_25.get()
                                            value_24 = value_26
                                        except PortableFault as value_27:
                                            value_23 = value_27
                                            value_24 = None
                                        if value_23 is not None:
                                            raise value_23
                                        value_24._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_28 = local_t2p_l2500_fc8fcd43c5_21
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell("return")
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        local_t2p_l2501_fd99b11bf2_33 = value_33
                                        _roots.scopes[-1].append(local_t2p_l2501_fd99b11bf2_33)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_35 = local_t2p_l2501_fd99b11bf2_33
                                        value_36 = value_35.tag
                                        value_37 = value_36 == 0
                                        value_38 = value_37
                                        if not value_37:
                                            value_39 = local_t2p_l2501_fd99b11bf2_33
                                            value_40 = value_39.tag
                                            value_41 = value_40 == 1
                                            value_38 = value_41
                                        if value_38:
                                            def value_42():
                                                with _roots.heap.statement_context:
                                                    raise _Return(None)
                                            value_42()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = local_t2p_l2501_fd99b11bf2_33
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l2500_fc8fcd43c5_21
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        def value_49():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_50 = _Vector([], 0)
                                                    local_t2p_l2502_fdcfea9e7c_50 = _roots.bind(_Cell(value_50))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_52 = _roots.keep(local_t2p_l2502_fdcfea9e7c_50)
                                                value_53 = value_52
                                            return value_53
                                        value_54 = _roots.keep(value_49())
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_44, value_48, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l2503_c261f21df5_56 = _roots.bind(_Cell(value_56))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = local_t2p_l2503_c261f21df5_56.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = value_58.tag
                                        value_60 = value_59 != 7
                                        if value_60:
                                            def value_61():
                                                with _roots.heap.statement_context:
                                                    value_62 = local_t2p_l2503_c261f21df5_56.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_63)
                                                    value_65 = value_64 + " is not an object"
                                                    value_66 = "Iterator result " + value_65
                                                    value_67 = _Cell(value_66)
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_67)
                                                    _stmt_stack[-1].append(value_68)
                                            value_61()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb = False
def fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb(state, local_t2p_l2533_5b7605ef2d_0, local_t2p_l2534_59802df045_1, local_t2p_l2535_f6d4c1648e_2):
    "Generated function: fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb"
    global _linked_fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb, unit_232313f05355, unit_3d0c4d3b503e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakStorage_291272____8229f94dbb = True
    with state._heap.frame(state, (local_t2p_l2533_5b7605ef2d_0, local_t2p_l2534_59802df045_1, local_t2p_l2535_f6d4c1648e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2533_5b7605ef2d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l2533_5b7605ef2d_0.get()
                            if value_7.tag != 7:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                            value_11 = _storage._copy_1ace6f09ebc9cd(value_10, False)
                            local_t2p_l2536_8bc1e3e160_11 = value_11
                            _roots.scopes[-1].append(local_t2p_l2536_8bc1e3e160_11)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l2534_59802df045_1.get()
                            value_14 = value_13 == "WeakMap"
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l2536_8bc1e3e160_11
                                value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                                value_18 = value_17 == 19
                                value_15 = value_18
                            if value_15:
                                try:
                                    value_19 = local_t2p_l2536_8bc1e3e160_11
                                    if value_19.tag != 19:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.cells[0].get()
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
                            value_21 = local_t2p_l2534_59802df045_1.get()
                            value_22 = value_21 == "WeakSet"
                            value_23 = value_22
                            if value_22:
                                value_24 = local_t2p_l2536_8bc1e3e160_11
                                value_25 = _storage._read_tag_1ace6f09ebc9cd(value_24, _roots.operands[-1])
                                value_26 = value_25 == 20
                                value_23 = value_26
                            if value_23:
                                try:
                                    value_27 = local_t2p_l2536_8bc1e3e160_11
                                    if value_27.tag != 20:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.cells[0].get()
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l2534_59802df045_1.get()
                value_30 = value_29 + ".prototype."
                value_31 = "Method " + value_30
                value_32 = local_t2p_l2535_f6d4c1648e_2.get()
                value_33 = value_32 + " called on incompatible receiver "
                value_34 = local_t2p_l2533_5b7605ef2d_0.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_35)
                value_37 = value_36 + ""
                value_38 = value_33 + value_37
                value_39 = value_31 + value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_40)
                _stmt_stack[-1].append(value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d(state)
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

_linked_fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871 = False
def fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871"
    global _linked_fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakMapClass_301861____85b4186871 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_weakMapClassCache_289419__6095bcc584.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakClass_300455____4c04bac0c7(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        state.global_t2p_rt_core_ts_weakMapClassCache_289419__6095bcc584.value = value_5
                    except (_Return, _Thrown) as _stmt_error:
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
                value_6 = state.global_t2p_rt_core_ts_weakMapClassCache_289419__6095bcc584.get()
                _roots.operands[0].append(value_6)
                return value_6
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

_linked_fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc = False
def fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, local_t2p_l2722_c8511b3ffc_0):
    "Generated function: fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc"
    global _linked_fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc = True
    with state._heap.frame(state, (local_t2p_l2722_c8511b3ffc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l2723_335b374f26_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l2723_335b374f26_2)
                    value_5 = value_4
                local_t2p_l2724_7a41f7a24a_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l2725_184d5c3999_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2725_184d5c3999_7)
                    value_10 = value_9
                local_t2p_l2726_5408b73ac5_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l2722_c8511b3ffc_0.get()
                local_t2p_l2727_3707101972_12 = _roots.bind(_Cell(value_12))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2722_c8511b3ffc_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = value_14.tag
                value_16 = value_15 == 3
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = value_17
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = value_23
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2727_3707101972_12.value = value_25
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l2722_c8511b3ffc_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 == 2
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_b9282d0b23.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = value_29
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = value_35
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l2727_3707101972_12.value = value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l2727_3707101972_12.get()
                local_t2p_l2728_20eb83c28a_38 = _roots.bind(_Cell(value_38))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_40 = local_t2p_l2728_20eb83c28a_38.get()
                        value_41 = value_40.tag
                        value_42 = value_41 == 7
                        value_43 = value_42
                        if not value_42:
                            value_44 = local_t2p_l2728_20eb83c28a_38.get()
                            value_45 = value_44.tag
                            value_46 = value_45 == 4
                            value_43 = value_46
                        value_47 = value_43
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_47:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l2728_20eb83c28a_38.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = value_48.tag
                                value_50 = value_49 == 7
                                value_51 = value_50
                                if value_50:
                                    value_52 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_52)
                                    if value_52.tag != 7:
                                        raise PortableFault(1, None)
                                    value_53 = value_52._read(0)
                                    _stmt_stack[-1].append(value_53)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = (value_54._fields[5].get() if value_54._addressed & (1 << 5) else value_54._fields[5])
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _storage._read_tag_1ace6f09ebc9cd(value_55, _roots.operands[-1])
                                    value_57 = value_56 == 1
                                    value_51 = value_57
                                if value_51:
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = _Cell("t2p: Proxy for-in enumeration needs its native enumeration profile")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_58)
                                        _stmt_stack[-1].append(value_59)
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
                            with _roots.heap.statement_context:
                                value_60 = local_t2p_l2728_20eb83c28a_38.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60.tag
                                value_62 = value_61 == 7
                                value_63 = value_62
                                if value_62:
                                    value_64 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_64)
                                    if value_64.tag != 7:
                                        raise PortableFault(1, None)
                                    value_65 = value_64._read(0)
                                    _stmt_stack[-1].append(value_65)
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = (value_66._fields[5].get() if value_66._addressed & (1 << 5) else value_66._fields[5])
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _storage._read_tag_1ace6f09ebc9cd(value_67, _roots.operands[-1])
                                    value_69 = value_68 == 0
                                    value_63 = value_69
                                value_70 = value_63
                                if value_63:
                                    value_71 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_71)
                                    if value_71.tag != 7:
                                        raise PortableFault(1, None)
                                    value_72 = value_71._read(0)
                                    _stmt_stack[-1].append(value_72)
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = (value_73._fields[10].get() if value_73._addressed & (1 << 10) else value_73._fields[10])
                                    value_75 = value_74 == ""
                                    value_70 = value_75
                                value_76 = value_70
                                if value_70:
                                    value_77 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_77)
                                    if value_77.tag != 7:
                                        raise PortableFault(1, None)
                                    value_78 = value_77._read(0)
                                    _stmt_stack[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                                    value_81 = value_80 == ""
                                    value_76 = value_81
                                value_82 = value_76
                                if value_76:
                                    value_83 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_83)
                                    if value_83.tag != 7:
                                        raise PortableFault(1, None)
                                    value_84 = value_83._read(0)
                                    _stmt_stack[-1].append(value_84)
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = value_86.tag
                                    value_88 = value_87 == 1
                                    value_82 = value_88
                                if value_82:
                                    try:
                                        local_t2p_l2729_4acbf1fbfd_88 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_90():
                                            nonlocal local_t2p_l2729_4acbf1fbfd_88
                                            try:
                                                local_t2p_l2730_ab07790db6_90 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_92 = local_t2p_l2730_ab07790db6_90
                                                        value_93 = local_t2p_l2728_20eb83c28a_38.get()
                                                        if value_93.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_93._read(0)
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        value_96 = (value_95._fields[3].get() if value_95._addressed & (1 << 3) else value_95._fields[3])
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        value_98 = len(value_97.cells)
                                                        value_99 = int(value_98) & ((1 << 64) - 1)
                                                        value_100 = float(value_99)
                                                        value_101 = value_92 < value_100
                                                        value_102 = value_101
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_102:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_103 = local_t2p_l2728_20eb83c28a_38.get()
                                                                if value_103.tag != 7:
                                                                    raise PortableFault(1, None)
                                                                value_104 = value_103._read(0)
                                                                if value_104 is None:
                                                                    raise PortableFault(1, None)
                                                                value_105 = value_104.get()
                                                                value_106 = (value_105._fields[3].get() if value_105._addressed & (1 << 3) else value_105._fields[3])
                                                                if value_106 is None:
                                                                    raise PortableFault(1, None)
                                                                value_107 = value_106.get()
                                                                value_108 = local_t2p_l2730_ab07790db6_90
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
                                                                local_t2p_l2731_31cfe86c7f_111 = value_111
                                                                _roots.scopes[-1].append(local_t2p_l2731_31cfe86c7f_111)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_113 = local_t2p_l2731_31cfe86c7f_111
                                                                if value_113 is None:
                                                                    raise PortableFault(1, None)
                                                                value_114 = value_113.get()
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = (value_114._fields[5].get() if value_114._addressed & (1 << 5) else value_114._fields[5])
                                                                value_116 = value_115
                                                                if value_115:
                                                                    value_117 = local_t2p_l2731_31cfe86c7f_111
                                                                    if value_117 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_118 = value_117.get()
                                                                    _stmt_stack[-1].append(value_118)
                                                                    value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = value_119.tag
                                                                    value_121 = value_120 == 4
                                                                    value_116 = value_121
                                                                if value_116:
                                                                    try:
                                                                        local_t2p_l2729_4acbf1fbfd_88 = True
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
                                                            value_122 = local_t2p_l2730_ab07790db6_90
                                                            value_123 = value_122 + 1.0
                                                            local_t2p_l2730_ab07790db6_90 = value_123
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_90()
                                    _stmt_stack.append([])
                                    try:
                                        value_124 = local_t2p_l2729_4acbf1fbfd_88
                                        value_125 = not (value_124)
                                        if value_125:
                                            def value_126():
                                                nonlocal local_t2p_l2729_4acbf1fbfd_88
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
                                            value_126()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_127 = local_t2p_l2728_20eb83c28a_38.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = value_127.tag
                                value_129 = value_128 == 7
                                value_130 = value_129
                                if value_129:
                                    value_131 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_131)
                                    if value_131.tag != 7:
                                        raise PortableFault(1, None)
                                    value_132 = value_131._read(0)
                                    _stmt_stack[-1].append(value_132)
                                    if value_132 is None:
                                        raise PortableFault(1, None)
                                    value_133 = value_132.get()
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = (value_133._fields[5].get() if value_133._addressed & (1 << 5) else value_133._fields[5])
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _storage._read_tag_1ace6f09ebc9cd(value_134, _roots.operands[-1])
                                    value_136 = value_135 == 0
                                    value_130 = value_136
                                value_137 = value_130
                                if value_130:
                                    value_138 = local_t2p_l2728_20eb83c28a_38.get()
                                    _stmt_stack[-1].append(value_138)
                                    if value_138.tag != 7:
                                        raise PortableFault(1, None)
                                    value_139 = value_138._read(0)
                                    _stmt_stack[-1].append(value_139)
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = (value_140._fields[10].get() if value_140._addressed & (1 << 10) else value_140._fields[10])
                                    value_142 = value_141 == ""
                                    value_137 = value_142
                                if value_137:
                                    _stmt_stack.append([])
                                    try:
                                        value_143 = local_t2p_l2728_20eb83c28a_38.get()
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = local_t2p_l2726_5408b73ac5_10.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = local_t2p_l2724_7a41f7a24a_5.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa(state, value_144, value_146, value_148)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_150 = local_t2p_l2728_20eb83c28a_38.get()
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc(state, value_151)
                                        _stmt_stack[-1].append(value_152)
                                        local_t2p_l2728_20eb83c28a_38.value = value_152
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_153 = local_t2p_l2728_20eb83c28a_38.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(False)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, value_154, value_155)
                                _stmt_stack[-1].append(value_156)
                                local_t2p_l2732_79cec42f0e_156 = _roots.bind(_Cell(value_156))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l2733_78d7a10d67_157 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_159 = local_t2p_l2733_78d7a10d67_157
                                            value_160 = local_t2p_l2732_79cec42f0e_156.get()
                                            if value_160 is None:
                                                raise PortableFault(1, None)
                                            value_161 = value_160.get()
                                            value_162 = len(value_161.cells)
                                            value_163 = int(value_162) & ((1 << 64) - 1)
                                            value_164 = float(value_163)
                                            value_165 = value_159 < value_164
                                            value_166 = value_165
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_166:
                                            break
                                        try:
                                            def value_167():
                                                nonlocal local_t2p_l2733_78d7a10d67_157
                                                try:
                                                    value_168 = local_t2p_l2732_79cec42f0e_156.get()
                                                    if value_168 is None:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168.get()
                                                    value_170 = local_t2p_l2733_78d7a10d67_157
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
                                                    local_t2p_l2734_635ad4ada6_173 = value_173
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_175 = local_t2p_l2726_5408b73ac5_10.get()
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = local_t2p_l2734_635ad4ada6_173
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationSeen_315114____877cdf5c09(state, value_176, value_178)
                                                    value_180 = not (value_179)
                                                    if value_180:
                                                        with _roots.heap.statement_context:
                                                            value_181 = local_t2p_l2726_5408b73ac5_10.get()
                                                            _stmt_stack[-1].append(value_181)
                                                            if value_181 is None:
                                                                raise PortableFault(1, None)
                                                            value_182 = value_181.get()
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = local_t2p_l2734_635ad4ada6_173
                                                            value_184 = value_182.capacity
                                                            try:
                                                                value_182.cells.append(_Cell(value_183))
                                                                value_185 = len(value_182.cells)
                                                                value_182.capacity = value_184 if value_185 <= value_184 else max(value_185, max(1, value_184 * 2))
                                                                if value_182.capacity != value_184:
                                                                    value_182.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_186 = local_t2p_l2728_20eb83c28a_38.get()
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = _Cell(value_186)
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = local_t2p_l2734_635ad4ada6_173
                                                            value_189 = _Cell(value_188)
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = _Cell(True)
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259(state, value_187, value_189, value_190)
                                                            if value_191:
                                                                with _roots.heap.statement_context:
                                                                    value_192 = local_t2p_l2724_7a41f7a24a_5.get()
                                                                    _stmt_stack[-1].append(value_192)
                                                                    if value_192 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_193 = value_192.get()
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = local_t2p_l2734_635ad4ada6_173
                                                                    value_195 = value_193.capacity
                                                                    try:
                                                                        value_193.cells.append(_Cell(value_194))
                                                                        value_196 = len(value_193.cells)
                                                                        value_193.capacity = value_195 if value_196 <= value_195 else max(value_196, max(1, value_195 * 2))
                                                                        if value_193.capacity != value_195:
                                                                            value_193.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                pass
                                                    else:
                                                        pass
                                            value_167()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_197():
                                                nonlocal local_t2p_l2733_78d7a10d67_157
                                                try:
                                                    value_198 = local_t2p_l2733_78d7a10d67_157
                                                    value_199 = value_198 + 1.0
                                                    local_t2p_l2733_78d7a10d67_157 = value_199
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_197()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l2728_20eb83c28a_38.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationPrototype_3152_ccac087bcc(state, value_201)
                                _stmt_stack[-1].append(value_202)
                                local_t2p_l2728_20eb83c28a_38.value = value_202
                            except (_Return, _Thrown) as _stmt_error:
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
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l2727_3707101972_12.get()
                        _stmt_stack[-1].append(value_205)
                        value_206 = local_t2p_l2724_7a41f7a24a_5.get()
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_207)
                        state._heap.poll()
                        value_208 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10607____bd8a332d70(value_205, value_206, 0.0, value_207))
                        local_t2p_l2735_c034ba3038_208 = _roots.bind(_Cell(value_208))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_210 = _roots.keep(local_t2p_l2735_c034ba3038_208)
                    value_211 = value_210
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(28, [value_212])
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_204, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = value_215
                _stmt_stack[-1].append(value_216)
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_216,))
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

_linked_fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3 = False
def fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, local_t2p_l2821_4a8e970189_0, local_t2p_l2822_87e959a3f5_1, local_t2p_l2823_0fa3890b04_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3"
    global _linked_fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3 = True
    with state._heap.frame(state, (local_t2p_l2821_4a8e970189_0, local_t2p_l2822_87e959a3f5_1, local_t2p_l2823_0fa3890b04_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2821_4a8e970189_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 4
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2822_87e959a3f5_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = value_7.tag
                        value_9 = value_8 == 4
                        if value_9:
                            value_11 = local_t2p_l2822_87e959a3f5_1.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11.tag != 4:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_13)
                            value_10 = value_14
                        else:
                            value_15 = -(1.0)
                            value_10 = value_15
                        local_t2p_l2824_d54d396d1b_15 = value_10
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l2824_d54d396d1b_15
                        value_18 = value_17 >= 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l2824_d54d396d1b_15
                            value_21 = local_t2p_l2821_4a8e970189_0.get()
                            if value_21.tag != 4:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            value_23 = len(value_22.encode('utf-16-le')) // 2
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_19 = value_26
                        return value_19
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
                value_27 = local_t2p_l2821_4a8e970189_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = value_27.tag
                value_29 = value_28 != 7
                if value_29:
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
            try:
                value_30 = local_t2p_l2821_4a8e970189_0.get()
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[5].get() if value_32._addressed & (1 << 5) else value_32._fields[5])
                value_34 = _storage._copy_1ace6f09ebc9cd(value_33, False)
                local_t2p_l2825_7f01bf7a72_34 = value_34
                _roots.scopes[-1].append(local_t2p_l2825_7f01bf7a72_34)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l2825_7f01bf7a72_34
                value_37 = _storage._read_tag_1ace6f09ebc9cd(value_36, _roots.operands[-1])
                value_38 = value_37 == 1
                if value_38:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l2821_4a8e970189_0.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l2822_87e959a3f5_1.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_73e301235121.fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1(state, value_40, value_42)
                            _stmt_stack[-1].append(value_43)
                            local_t2p_l2826_4d5ee6d41e_43 = value_43
                            _roots.scopes[-1].append(local_t2p_l2826_4d5ee6d41e_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l2826_4d5ee6d41e_43
                            value_46 = value_45.tag
                            value_47 = value_46 != 0
                            value_48 = value_47
                            if value_47:
                                value_49 = local_t2p_l2826_4d5ee6d41e_43
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("enumerable")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                                value_48 = value_54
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
                value_55 = local_t2p_l2825_7f01bf7a72_34
                value_56 = _storage._read_tag_1ace6f09ebc9cd(value_55, _roots.operands[-1])
                value_57 = value_56 == 30
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l2822_87e959a3f5_1.get()
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59.tag
                    value_61 = value_60 == 4
                    value_58 = value_61
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l2825_7f01bf7a72_34
                        if value_62.tag != 30:
                            raise PortableFault(1, None)
                        value_63 = value_62.cells[1].get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l2822_87e959a3f5_1.get()
                        _stmt_stack[-1].append(value_65)
                        if value_65.tag != 4:
                            raise PortableFault(1, None)
                        value_66 = value_65._read(0)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_64, value_67)
                        local_t2p_l2827_437ffdb266_68 = value_68
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l2827_437ffdb266_68
                        value_71 = value_70 < 0.0
                        if value_71:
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
                        value_72 = local_t2p_l2825_7f01bf7a72_34
                        if value_72.tag != 30:
                            raise PortableFault(1, None)
                        value_73 = value_72.cells[0].get()
                        _stmt_stack[-1].append(value_73)
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l2827_437ffdb266_68
                        value_76 = value_75
                        if math.isnan(value_76):
                            value_76 = 0
                        elif math.isinf(value_76):
                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                        else:
                            value_76 = int(value_76)
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        if value_77 < 0 or value_77 >= len(value_74.cells):
                            raise PortableFault(1, None)
                        value_78 = value_74.cells[value_77].get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l2823_0fa3890b04_2.get()
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_79, value_81)
                        _stmt_stack[-1].append(value_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l2825_7f01bf7a72_34
                value_84 = _storage._read_tag_1ace6f09ebc9cd(value_83, _roots.operands[-1])
                value_85 = value_84 == 3
                if value_85:
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l2822_87e959a3f5_1.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("length")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsKeyIs_115779____d9cb53019d(state, value_87, value_88)
                        if value_89:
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
                        value_90 = local_t2p_l2822_87e959a3f5_1.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = value_90.tag
                        value_92 = value_91 == 4
                        if value_92:
                            value_94 = local_t2p_l2822_87e959a3f5_1.get()
                            _stmt_stack[-1].append(value_94)
                            if value_94.tag != 4:
                                raise PortableFault(1, None)
                            value_95 = value_94._read(0)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_96)
                            value_93 = value_97
                        else:
                            value_98 = -(1.0)
                            value_93 = value_98
                        local_t2p_l2828_43e9d7cc39_98 = value_93
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l2828_43e9d7cc39_98
                        value_101 = value_100 >= 0.0
                        value_102 = value_101
                        if value_101:
                            value_103 = local_t2p_l2828_43e9d7cc39_98
                            value_104 = local_t2p_l2825_7f01bf7a72_34
                            if value_104.tag != 3:
                                raise PortableFault(1, None)
                            value_105 = value_104.cells[0].get()
                            _stmt_stack[-1].append(value_105)
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105.get()
                            _stmt_stack[-1].append(value_106)
                            value_107 = len(value_106.cells)
                            value_108 = int(value_107) & ((1 << 64) - 1)
                            value_109 = float(value_108)
                            value_110 = value_103 < value_109
                            value_102 = value_110
                        value_111 = value_102
                        if value_102:
                            value_112 = local_t2p_l2825_7f01bf7a72_34
                            if value_112.tag != 3:
                                raise PortableFault(1, None)
                            value_113 = value_112.cells[1].get()
                            _stmt_stack[-1].append(value_113)
                            if value_113 is None:
                                raise PortableFault(1, None)
                            value_114 = value_113.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l2828_43e9d7cc39_98
                            value_116 = value_115
                            if math.isnan(value_116):
                                value_116 = 0
                            elif math.isinf(value_116):
                                value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                            else:
                                value_116 = int(value_116)
                            value_117 = int(value_116) & ((1 << 64) - 1)
                            if value_117 < 0 or value_117 >= len(value_114.cells):
                                raise PortableFault(1, None)
                            value_118 = value_114.cells[value_117].get()
                            value_111 = value_118
                        if value_111:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l2825_7f01bf7a72_34
                value_120 = _storage._read_tag_1ace6f09ebc9cd(value_119, _roots.operands[-1])
                value_121 = value_120 == 33
                value_122 = value_121
                if value_121:
                    value_123 = local_t2p_l2825_7f01bf7a72_34
                    if value_123.tag != 33:
                        raise PortableFault(1, None)
                    value_124 = value_123.cells[0].get()
                    _stmt_stack[-1].append(value_124)
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l2822_87e959a3f5_1.get()
                    _stmt_stack[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewIndex_51747____1edf4f43ff(state, value_125, value_127)
                    value_129 = -(2.0)
                    value_130 = value_128 != value_129
                    value_122 = value_130
                if value_122:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l2821_4a8e970189_0.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l2822_87e959a3f5_1.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(False)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_viewHas_322219____087b30733b(state, value_132, value_134, value_135)
                        return value_136
                    except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l2821_4a8e970189_0.get()
                _stmt_stack[-1].append(value_137)
                if value_137.tag != 7:
                    raise PortableFault(1, None)
                value_138 = value_137._read(0)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l2822_87e959a3f5_1.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_139, value_141)
                local_t2p_l2829_46c3f3d9ea_142 = value_142
            except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l2829_46c3f3d9ea_142
                value_145 = value_144 >= 0.0
                value_146 = value_145
                if value_145:
                    value_147 = local_t2p_l2821_4a8e970189_0.get()
                    if value_147.tag != 7:
                        raise PortableFault(1, None)
                    value_148 = value_147._read(0)
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148.get()
                    value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150.get()
                    value_152 = local_t2p_l2829_46c3f3d9ea_142
                    value_153 = value_152
                    if math.isnan(value_153):
                        value_153 = 0
                    elif math.isinf(value_153):
                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                    else:
                        value_153 = int(value_153)
                    value_154 = int(value_153) & ((1 << 64) - 1)
                    if value_154 < 0 or value_154 >= len(value_151.cells):
                        raise PortableFault(1, None)
                    value_155 = value_151.cells[value_154].get()
                    if value_155 is None:
                        raise PortableFault(1, None)
                    value_156 = value_155.get()
                    value_157 = (value_156._fields[5].get() if value_156._addressed & (1 << 5) else value_156._fields[5])
                    value_146 = value_157
                return value_146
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

_linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0 = False
def fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0(state, local_t2p_l2877_b1b7ff14a7_0, local_t2p_l2878_02cfe5e390_1):
    "Generated function: fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0"
    global _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectGetPrototypeOf_3259_ae62598df0 = True
    with state._heap.frame(state, (local_t2p_l2877_b1b7ff14a7_0, local_t2p_l2878_02cfe5e390_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2878_02cfe5e390_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2879_a3a324f11c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2879_a3a324f11c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2879_a3a324f11c_8
                value_11 = value_10.tag
                value_12 = value_11 == 7
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2879_a3a324f11c_8
                        if value_13.tag != 7:
                            raise PortableFault(1, None)
                        value_14 = value_13._read(0)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_15)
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
                value_17 = local_t2p_l2879_a3a324f11c_8
                value_18 = value_17.tag
                value_19 = value_18 == 4
                if value_19:
                    try:
                        value_20 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_21,))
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
                value_23 = local_t2p_l2879_a3a324f11c_8
                value_24 = value_23.tag
                value_25 = value_24 == 6
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = state.global_t2p_rt_core_ts_symbolPrototype_115615____237257dfc9.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_27)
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
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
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

_linked_fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab = False
def fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab(state, local_t2p_l2997_9edd02748a_0, local_t2p_l2998_84fcc5a97f_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab"
    global _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_testObjectIntegrity_34505_f2108a34ab = True
    with state._heap.frame(state, (local_t2p_l2997_9edd02748a_0, local_t2p_l2998_84fcc5a97f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2997_9edd02748a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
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
            with _roots.heap.statement_context:
                value_6 = local_t2p_l2997_9edd02748a_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6.tag != 7:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                value_11 = value_10 == 1
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2997_9edd02748a_0.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = fn_t2p_rt_core_ts_internalExtensible_238410_6fbb8a1520(state, value_13)
                            if value_14:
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
                            value_15 = local_t2p_l2997_9edd02748a_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c(state, value_16)
                            _stmt_stack[-1].append(value_17)
                            local_t2p_l2999_1add79faf1_17 = _roots.bind(_Cell(value_17))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3000_0369104f6f_18 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_20 = local_t2p_l3000_0369104f6f_18
                                        value_21 = local_t2p_l2999_1add79faf1_17.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = len(value_22.cells)
                                        value_24 = int(value_23) & ((1 << 64) - 1)
                                        value_25 = float(value_24)
                                        value_26 = value_20 < value_25
                                        value_27 = value_26
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_27:
                                        break
                                    try:
                                        def value_28():
                                            nonlocal local_t2p_l3000_0369104f6f_18
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_29 = local_t2p_l2997_9edd02748a_0.get()
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = _Cell(value_29)
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = local_t2p_l2999_1add79faf1_17.get()
                                                    _stmt_stack[-1].append(value_31)
                                                    if value_31 is None:
                                                        raise PortableFault(1, None)
                                                    value_32 = value_31.get()
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = local_t2p_l3000_0369104f6f_18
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
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = _Cell(value_36)
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_proxyDescriptor_251549____0e90a327d1(state, value_30, value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    local_t2p_l3001_4271ffbde1_38 = value_38
                                                    _roots.scopes[-1].append(local_t2p_l3001_4271ffbde1_38)
                                                with _roots.heap.statement_context:
                                                    value_40 = local_t2p_l3001_4271ffbde1_38
                                                    value_41 = value_40.tag
                                                    value_42 = value_41 == 0
                                                    if value_42:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_43 = local_t2p_l3001_4271ffbde1_38
                                                    value_44 = _Cell(value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell("configurable")
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                                                    if value_48:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l2998_84fcc5a97f_1.get()
                                                    value_50 = value_49
                                                    if value_49:
                                                        value_51 = local_t2p_l3001_4271ffbde1_38
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell("writable")
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_52, value_53)
                                                        value_50 = value_54
                                                    value_55 = value_50
                                                    if value_50:
                                                        value_56 = local_t2p_l3001_4271ffbde1_38
                                                        value_57 = _Cell(value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell("writable")
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell(value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                                                        value_55 = value_61
                                                    if value_55:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                        value_28()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_62():
                                            nonlocal local_t2p_l3000_0369104f6f_18
                                            try:
                                                value_63 = local_t2p_l3000_0369104f6f_18
                                                value_64 = value_63 + 1.0
                                                local_t2p_l3000_0369104f6f_18 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_62()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            return True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l2997_9edd02748a_0.get()
                _stmt_stack[-1].append(value_65)
                if value_65.tag != 7:
                    raise PortableFault(1, None)
                value_66 = value_65._read(0)
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[8].get() if value_67._addressed & (1 << 8) else value_67._fields[8])
                if value_68:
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
                value_69 = local_t2p_l2997_9edd02748a_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l3002_91894a82a2_71 = value_71
                _roots.scopes[-1].append(local_t2p_l3002_91894a82a2_71)
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l2997_9edd02748a_0.get()
                if value_73.tag != 7:
                    raise PortableFault(1, None)
                value_74 = value_73._read(0)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                value_77 = _storage._copy_1ace6f09ebc9cd(value_76, False)
                local_t2p_l3003_bab5fb34ad_77 = _roots.bind(_Cell(value_77))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_79 = local_t2p_l3003_bab5fb34ad_77.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _storage._read_tag_1ace6f09ebc9cd(value_79, _roots.operands[-1])
                value_81 = value_80 == 3
                if value_81:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l3004_fceeff3972_81 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_83 = local_t2p_l3004_fceeff3972_81
                                    value_84 = local_t2p_l3003_bab5fb34ad_77.get()
                                    if value_84.tag != 3:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.cells[1].get()
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85.get()
                                    value_87 = len(value_86.cells)
                                    value_88 = int(value_87) & ((1 << 64) - 1)
                                    value_89 = float(value_88)
                                    value_90 = value_83 < value_89
                                    value_91 = value_90
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_91:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_92 = local_t2p_l3003_bab5fb34ad_77.get()
                                        _stmt_stack[-1].append(value_92)
                                        if value_92.tag != 3:
                                            raise PortableFault(1, None)
                                        value_93 = value_92.cells[1].get()
                                        _stmt_stack[-1].append(value_93)
                                        if value_93 is None:
                                            raise PortableFault(1, None)
                                        value_94 = value_93.get()
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l3004_fceeff3972_81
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
                                        value_99 = value_98
                                        if value_98:
                                            value_100 = local_t2p_l3003_bab5fb34ad_77.get()
                                            _stmt_stack[-1].append(value_100)
                                            if value_100.tag != 3:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.cells[2].get()
                                            _stmt_stack[-1].append(value_101)
                                            if value_101 is None:
                                                raise PortableFault(1, None)
                                            value_102 = value_101.get()
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = (value_102._fields[3].get() if value_102._addressed & (1 << 3) else value_102._fields[3])
                                            value_104 = not (value_103)
                                            value_105 = value_104
                                            if not value_104:
                                                value_106 = local_t2p_l2998_84fcc5a97f_1.get()
                                                value_107 = value_106
                                                if value_106:
                                                    value_108 = local_t2p_l3003_bab5fb34ad_77.get()
                                                    _stmt_stack[-1].append(value_108)
                                                    if value_108.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_109 = value_108.cells[2].get()
                                                    _stmt_stack[-1].append(value_109)
                                                    if value_109 is None:
                                                        raise PortableFault(1, None)
                                                    value_110 = value_109.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = (value_110._fields[2].get() if value_110._addressed & (1 << 2) else value_110._fields[2])
                                                    value_112 = not (value_111)
                                                    value_107 = value_112
                                                value_105 = value_107
                                            value_99 = value_105
                                        if value_99:
                                            def value_113():
                                                nonlocal local_t2p_l3004_fceeff3972_81
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(False)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_113()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_114 = local_t2p_l3004_fceeff3972_81
                                        value_115 = value_114 + 1.0
                                        local_t2p_l3004_fceeff3972_81 = value_115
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3005_9c00d9758b_115 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_117 = local_t2p_l3005_9c00d9758b_115
                            value_118 = local_t2p_l3002_91894a82a2_71
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            value_120 = len(value_119.cells)
                            value_121 = int(value_120) & ((1 << 64) - 1)
                            value_122 = float(value_121)
                            value_123 = value_117 < value_122
                            value_124 = value_123
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_124:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_125 = local_t2p_l3002_91894a82a2_71
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    value_127 = local_t2p_l3005_9c00d9758b_115
                                    value_128 = value_127
                                    if math.isnan(value_128):
                                        value_128 = 0
                                    elif math.isinf(value_128):
                                        value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                    else:
                                        value_128 = int(value_128)
                                    value_129 = int(value_128) & ((1 << 64) - 1)
                                    if value_129 < 0 or value_129 >= len(value_126.cells):
                                        raise PortableFault(1, None)
                                    value_130 = value_126.cells[value_129].get()
                                    local_t2p_l3006_1fb9c51a75_130 = _roots.bind(_Cell(value_130))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_132 = local_t2p_l3003_bab5fb34ad_77.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _storage._read_tag_1ace6f09ebc9cd(value_132, _roots.operands[-1])
                                    value_134 = value_133 == 30
                                    value_135 = value_134
                                    if value_134:
                                        value_136 = local_t2p_l3006_1fb9c51a75_130.get()
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = value_136.tag
                                        value_138 = value_137 == 4
                                        value_135 = value_138
                                    if value_135:
                                        def value_139():
                                            nonlocal local_t2p_l3005_9c00d9758b_115
                                            _stmt_stack.append([])
                                            try:
                                                value_140 = local_t2p_l3003_bab5fb34ad_77.get()
                                                _stmt_stack[-1].append(value_140)
                                                if value_140.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_141 = value_140.cells[1].get()
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = local_t2p_l3006_1fb9c51a75_130.get()
                                                _stmt_stack[-1].append(value_143)
                                                if value_143.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_144 = value_143._read(0)
                                                value_145 = _Cell(value_144)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_142, value_145)
                                                local_t2p_l3007_ea8d16d77c_146 = value_146
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_148 = local_t2p_l3007_ea8d16d77c_146
                                                value_149 = value_148 >= 0.0
                                                if value_149:
                                                    with _roots.heap.statement_context:
                                                        value_150 = local_t2p_l3003_bab5fb34ad_77.get()
                                                        _stmt_stack[-1].append(value_150)
                                                        if value_150.tag != 30:
                                                            raise PortableFault(1, None)
                                                        value_151 = value_150.cells[0].get()
                                                        _stmt_stack[-1].append(value_151)
                                                        if value_151 is None:
                                                            raise PortableFault(1, None)
                                                        value_152 = value_151.get()
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l3007_ea8d16d77c_146
                                                        value_154 = value_153
                                                        if math.isnan(value_154):
                                                            value_154 = 0
                                                        elif math.isinf(value_154):
                                                            value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                                                        else:
                                                            value_154 = int(value_154)
                                                        value_155 = int(value_154) & ((1 << 64) - 1)
                                                        if value_155 < 0 or value_155 >= len(value_152.cells):
                                                            raise PortableFault(1, None)
                                                        value_156 = value_152.cells[value_155].get()
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _Cell(value_156)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(True)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_namespaceValue_20542____3b7d0849ac(state, value_157, value_158)
                                                        _stmt_stack[-1].append(value_159)
                                                    with _roots.heap.statement_context:
                                                        value_160 = local_t2p_l2998_84fcc5a97f_1.get()
                                                        if value_160:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(False)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                else:
                                                    pass
                                        value_139()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_161 = local_t2p_l2997_9edd02748a_0.get()
                                    _stmt_stack[-1].append(value_161)
                                    if value_161.tag != 7:
                                        raise PortableFault(1, None)
                                    value_162 = value_161._read(0)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = local_t2p_l3006_1fb9c51a75_130.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_findOwnKey_28151____8facbf2aaf(state, value_163, value_165)
                                    local_t2p_l3008_50fe057c14_166 = value_166
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_168 = local_t2p_l3008_50fe057c14_166
                                    value_169 = value_168 >= 0.0
                                    if value_169:
                                        def value_170():
                                            nonlocal local_t2p_l3005_9c00d9758b_115, local_t2p_l3008_50fe057c14_166
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_171 = local_t2p_l2997_9edd02748a_0.get()
                                                    if value_171.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_172 = value_171._read(0)
                                                    if value_172 is None:
                                                        raise PortableFault(1, None)
                                                    value_173 = value_172.get()
                                                    value_174 = (value_173._fields[3].get() if value_173._addressed & (1 << 3) else value_173._fields[3])
                                                    if value_174 is None:
                                                        raise PortableFault(1, None)
                                                    value_175 = value_174.get()
                                                    value_176 = local_t2p_l3008_50fe057c14_166
                                                    value_177 = value_176
                                                    if math.isnan(value_177):
                                                        value_177 = 0
                                                    elif math.isinf(value_177):
                                                        value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                                                    else:
                                                        value_177 = int(value_177)
                                                    value_178 = int(value_177) & ((1 << 64) - 1)
                                                    if value_178 < 0 or value_178 >= len(value_175.cells):
                                                        raise PortableFault(1, None)
                                                    value_179 = value_175.cells[value_178].get()
                                                    local_t2p_l3009_cb549b8a5f_179 = value_179
                                                    _roots.scopes[-1].append(local_t2p_l3009_cb549b8a5f_179)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_181 = local_t2p_l3009_cb549b8a5f_179
                                                    if value_181 is None:
                                                        raise PortableFault(1, None)
                                                    value_182 = value_181.get()
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = (value_182._fields[7].get() if value_182._addressed & (1 << 7) else value_182._fields[7])
                                                    value_184 = value_183
                                                    if not value_183:
                                                        value_185 = local_t2p_l2998_84fcc5a97f_1.get()
                                                        value_186 = value_185
                                                        if value_185:
                                                            value_187 = local_t2p_l3009_cb549b8a5f_179
                                                            if value_187 is None:
                                                                raise PortableFault(1, None)
                                                            value_188 = value_187.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            value_189 = (value_188._fields[4].get() if value_188._addressed & (1 << 4) else value_188._fields[4])
                                                            value_190 = not (value_189)
                                                            value_186 = value_190
                                                        value_191 = value_186
                                                        if value_186:
                                                            value_192 = local_t2p_l3009_cb549b8a5f_179
                                                            if value_192 is None:
                                                                raise PortableFault(1, None)
                                                            value_193 = value_192.get()
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = (value_193._fields[6].get() if value_193._addressed & (1 << 6) else value_193._fields[6])
                                                            value_191 = value_194
                                                        value_184 = value_191
                                                    if value_184:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                        value_170()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_195 = local_t2p_l3005_9c00d9758b_115
                                value_196 = value_195 + 1.0
                                local_t2p_l3005_9c00d9758b_115 = value_196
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

_linked_fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6 = False
def fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6(state, local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1):
    "Generated function: fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6"
    global _linked_fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayCall_362777____c385518cb6 = True
    with state._heap.frame(state, (local_t2p_l3165_b1fa7984a6_0, local_t2p_l3166_51f7872747_1,)) as _roots:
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
                value_5 = local_t2p_l3166_51f7872747_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_arrayConstruct_362317____caca4f88aa(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87 = False
def fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87(state, local_t2p_l3168_2214c4ec3c_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87"
    global _linked_fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsLogString_363687____4b20fa9c87 = True
    with state._heap.frame(state, (local_t2p_l3168_2214c4ec3c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l3168_2214c4ec3c_0.get()
                    value_3 = value_2.tag
                    local_t2p_l3169_a3689205f2_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l3169_a3689205f2_3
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
                            value_7 = local_t2p_l3169_a3689205f2_3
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
                                    value_9 = local_t2p_l3169_a3689205f2_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l3169_a3689205f2_3
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l3168_2214c4ec3c_0.get()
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
                                            nonlocal local_t2p_l3169_a3689205f2_3
                                            with _roots.heap.statement_context:
                                                value_16 = local_t2p_l3169_a3689205f2_3
                                                value_17 = value_16 == 3
                                                if value_17:
                                                    with _roots.heap.statement_context:
                                                        value_18 = local_t2p_l3168_2214c4ec3c_0.get()
                                                        _stmt_stack[-1].append(value_18)
                                                        if value_18.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_19 = value_18._read(0)
                                                        value_20 = value_19 == 0.0
                                                        value_21 = value_20
                                                        if value_20:
                                                            value_22 = local_t2p_l3168_2214c4ec3c_0.get()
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
                                                                value_26 = local_t2p_l3168_2214c4ec3c_0.get()
                                                                if value_26.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_27 = value_26._read(0)
                                                                local_t2p_l3170_ad4b4d301a_27 = value_27
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_29 = local_t2p_l3170_ad4b4d301a_27
                                                            value_30 = value_29 == 0.0
                                                            if value_30:
                                                                value_31 = "0"
                                                            else:
                                                                value_32 = local_t2p_l3170_ad4b4d301a_27
                                                                value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                                                                value_31 = value_33
                                                            value_34 = _roots.keep(value_31)
                                                        value_35 = value_34 + ""
                                                        value_36 = "" + value_35
                                                        raise _Return(value_36)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_37 = local_t2p_l3169_a3689205f2_3
                                                        value_38 = value_37 == 5
                                                        if value_38:
                                                            with _roots.heap.statement_context:
                                                                value_39 = local_t2p_l3168_2214c4ec3c_0.get()
                                                                _stmt_stack[-1].append(value_39)
                                                                if value_39.tag != 5:
                                                                    raise PortableFault(1, None)
                                                                value_40 = value_39._read(0)
                                                                value_41 = _Cell(value_40)
                                                                _stmt_stack[-1].append(value_41)
                                                                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, value_41)
                                                                _stmt_stack[-1].append(value_42)
                                                                value_43 = _Cell(value_42)
                                                                _stmt_stack[-1].append(value_43)
                                                                value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_wellFormedText_159591____6f8127d136(state, value_43)
                                                                raise _Return(value_44)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_45 = local_t2p_l3169_a3689205f2_3
                                                                value_46 = value_45 == 4
                                                                if value_46:
                                                                    with _roots.heap.statement_context:
                                                                        value_47 = local_t2p_l3168_2214c4ec3c_0.get()
                                                                        _stmt_stack[-1].append(value_47)
                                                                        if value_47.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_48 = value_47._read(0)
                                                                        raise _Return(value_48)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_49 = local_t2p_l3169_a3689205f2_3
                                                                        value_50 = value_49 == 6
                                                                        if value_50:
                                                                            with _roots.heap.statement_context:
                                                                                value_51 = local_t2p_l3168_2214c4ec3c_0.get()
                                                                                _stmt_stack[-1].append(value_51)
                                                                                if value_51.tag != 6:
                                                                                    raise PortableFault(1, None)
                                                                                value_52 = value_51._read(0)
                                                                                _stmt_stack[-1].append(value_52)
                                                                                value_53 = _Cell(value_52)
                                                                                _stmt_stack[-1].append(value_53)
                                                                                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87(state, value_53)
                                                                                raise _Return(value_54)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_55 = local_t2p_l3169_a3689205f2_3
                                                                                value_56 = value_55 == 8
                                                                                if value_56:
                                                                                    def value_57():
                                                                                        nonlocal local_t2p_l3169_a3689205f2_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_58 = local_t2p_l3168_2214c4ec3c_0.get()
                                                                                            _stmt_stack[-1].append(value_58)
                                                                                            if value_58.tag != 8:
                                                                                                raise PortableFault(1, None)
                                                                                            value_59 = value_58._read(0)
                                                                                            value_60 = value_59 + "n"
                                                                                            raise _Return(value_60)
                                                                                    value_57()
                                                                                else:
                                                                                    def value_61():
                                                                                        nonlocal local_t2p_l3169_a3689205f2_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_62 = local_t2p_l3169_a3689205f2_3
                                                                                            value_63 = value_62 == 7
                                                                                            if value_63:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_64 = _Cell("t2p: console.log of an object (util.inspect) is not translated yet")
                                                                                                    _stmt_stack[-1].append(value_64)
                                                                                                    value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_64)
                                                                                                    _stmt_stack[-1].append(value_65)
                                                                                                with _roots.heap.statement_context:
                                                                                                    raise _Return("")
                                                                                            else:
                                                                                                pass
                                                                                    value_61()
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

_linked_fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc = False
def fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc(state, local_t2p_l3264_8a226ad5bb_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc"
    global _linked_fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc = True
    with state._heap.frame(state, (local_t2p_l3264_8a226ad5bb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3264_8a226ad5bb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_3)
                local_t2p_l3265_9f7e57829d_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3265_9f7e57829d_4
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 == value_7
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l3265_9f7e57829d_4
                    value_11 = -(1.0)
                    if 0.0 == 0.0:
                        value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                    else:
                        value_12 = value_11 / 0.0
                    value_13 = value_10 == value_12
                    value_9 = value_13
                if value_9:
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
                value_14 = local_t2p_l3265_9f7e57829d_4
                if 4294967296.0 == 0.0:
                    value_15 = float('nan')
                else:
                    try:
                        value_15 = math.fmod(value_14, 4294967296.0)
                    except ValueError:
                        value_15 = float('nan')
                local_t2p_l3266_a268427019_15 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3266_a268427019_15
                value_18 = value_17 == 0.0
                if value_18:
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
                value_19 = local_t2p_l3266_a268427019_15
                value_20 = value_19 < 0.0
                if value_20:
                    try:
                        value_21 = local_t2p_l3266_a268427019_15
                        value_22 = value_21 + 4294967296.0
                        local_t2p_l3266_a268427019_15 = value_22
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
                value_23 = local_t2p_l3266_a268427019_15
                value_24 = value_23 >= 2147483648.0
                if value_24:
                    value_26 = local_t2p_l3266_a268427019_15
                    value_27 = value_26 - 4294967296.0
                    value_25 = value_27
                else:
                    value_28 = local_t2p_l3266_a268427019_15
                    value_25 = value_28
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

_linked_fn_t2p_rt_core_ts_ratioParts_379222____ba74170084 = False
def fn_t2p_rt_core_ts_ratioParts_379222____ba74170084(state, local_t2p_l3334_6023e9d619_0, local_t2p_l3335_fc2ee58157_1):
    "Generated function: fn_t2p_rt_core_ts_ratioParts_379222____ba74170084"
    global _linked_fn_t2p_rt_core_ts_ratioParts_379222____ba74170084, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_ratioParts_379222____ba74170084:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_ratioParts_379222____ba74170084 = True
    with state._heap.frame(state, (local_t2p_l3334_6023e9d619_0, local_t2p_l3335_fc2ee58157_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3334_6023e9d619_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = local_t2p_l3335_fc2ee58157_1.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8 == 0.0:
                    value_9 = float('nan') if value_5 == 0.0 or math.isnan(value_5) else math.copysign(float('inf'), value_5 * math.copysign(1.0, value_8))
                else:
                    value_9 = value_5 / value_8
                local_t2p_l3336_39d487ea1c_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3334_6023e9d619_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3336_39d487ea1c_9
                value_14 = -(value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3335_fc2ee58157_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead(state, value_12, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3337_33c6651242_22 = value_22
                _roots.scopes[-1].append(local_t2p_l3337_33c6651242_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3336_39d487ea1c_9
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3337_33c6651242_22
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = local_t2p_l3335_fc2ee58157_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                if value_31 == 0.0:
                    value_32 = float('nan') if value_28 == 0.0 or math.isnan(value_28) else math.copysign(float('inf'), value_28 * math.copysign(1.0, value_31))
                else:
                    value_32 = value_28 / value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_twoSum_378541____b7cf429410(state, value_25, value_33)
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

_linked_fn_t2p_rt_core_ts_positivePower_380687____dba622bc98 = False
def fn_t2p_rt_core_ts_positivePower_380687____dba622bc98(state, local_t2p_l3355_5d9054c667_0, local_t2p_l3356_34d34071fc_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_positivePower_380687____dba622bc98"
    global _linked_fn_t2p_rt_core_ts_positivePower_380687____dba622bc98, unit_192377749bcf, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_positivePower_380687____dba622bc98:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_positivePower_380687____dba622bc98 = True
    with state._heap.frame(state, (local_t2p_l3355_5d9054c667_0, local_t2p_l3356_34d34071fc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3356_34d34071fc_1.get()
                value_4 = value_3 == 0.5
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3355_5d9054c667_0.get()
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_positiveRoot_380261____1abefdc3c1(state, value_6)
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
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3356_34d34071fc_1.get()
                value_9 = value_8 == 1.0
                if value_9:
                    try:
                        value_10 = local_t2p_l3355_5d9054c667_0.get()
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
                value_11 = local_t2p_l3356_34d34071fc_1.get()
                value_12 = value_11 == 2.0
                if value_12:
                    try:
                        value_13 = local_t2p_l3355_5d9054c667_0.get()
                        value_14 = local_t2p_l3355_5d9054c667_0.get()
                        value_15 = value_13 * value_14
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
                value_16 = local_t2p_l3355_5d9054c667_0.get()
                if 1.0 == 0.0:
                    value_17 = float('nan')
                else:
                    try:
                        value_17 = math.fmod(value_16, 1.0)
                    except ValueError:
                        value_17 = float('nan')
                value_18 = value_17 == 0.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l3356_34d34071fc_1.get()
                    value_21 = value_20 > 0.0
                    value_19 = value_21
                value_22 = value_19
                if value_19:
                    value_23 = local_t2p_l3356_34d34071fc_1.get()
                    value_24 = value_23 <= 53.0
                    value_22 = value_24
                value_25 = value_22
                if value_22:
                    value_26 = local_t2p_l3356_34d34071fc_1.get()
                    if 1.0 == 0.0:
                        value_27 = float('nan')
                    else:
                        try:
                            value_27 = math.fmod(value_26, 1.0)
                        except ValueError:
                            value_27 = float('nan')
                    value_28 = value_27 == 0.0
                    value_25 = value_28
                if value_25:
                    try:
                        local_t2p_l3357_685f156751_28 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l3358_55690b623f_29 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_31 = local_t2p_l3358_55690b623f_29
                                    value_32 = local_t2p_l3356_34d34071fc_1.get()
                                    value_33 = value_31 < value_32
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l3357_685f156751_28
                                        value_36 = value_35 < 9007199254740992.0
                                        value_34 = value_36
                                    value_37 = value_34
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_37:
                                    break
                                try:
                                    try:
                                        value_38 = local_t2p_l3357_685f156751_28
                                        value_39 = local_t2p_l3355_5d9054c667_0.get()
                                        value_40 = value_38 * value_39
                                        local_t2p_l3357_685f156751_28 = value_40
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
                                        value_41 = local_t2p_l3358_55690b623f_29
                                        value_42 = value_41 + 1.0
                                        local_t2p_l3358_55690b623f_29 = value_42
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
                        value_43 = local_t2p_l3357_685f156751_28
                        value_44 = value_43 < 9007199254740992.0
                        if value_44:
                            try:
                                value_45 = local_t2p_l3357_685f156751_28
                                return value_45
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
                value_46 = local_t2p_l3356_34d34071fc_1.get()
                value_47 = value_46 > 1e20
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l3356_34d34071fc_1.get()
                    value_50 = -(1e20)
                    value_51 = value_49 < value_50
                    value_48 = value_51
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l3355_5d9054c667_0.get()
                        value_53 = value_52 > 1.0
                        value_54 = local_t2p_l3356_34d34071fc_1.get()
                        value_55 = value_54 > 0.0
                        value_56 = value_53 == value_55
                        if value_56:
                            if 0.0 == 0.0:
                                value_58 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                            else:
                                value_58 = 1.0 / 0.0
                            value_57 = value_58
                        else:
                            value_57 = 0.0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l3356_34d34071fc_1.get()
                value_60 = -(1e-22)
                value_61 = value_59 > value_60
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l3356_34d34071fc_1.get()
                    value_64 = value_63 < 1e-22
                    value_62 = value_64
                if value_62:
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
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l3355_5d9054c667_0.get()
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_73e301235121.fn_t2p_rt_core_ts_positiveLog_379510____e1dd4651a1(state, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3356_34d34071fc_1.get()
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_68, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l3359_d84bfcad38_73 = value_73
                _roots.scopes[-1].append(local_t2p_l3359_d84bfcad38_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l3359_d84bfcad38_73
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                value_78 = value_77 > 710.0
                if value_78:
                    try:
                        if 0.0 == 0.0:
                            value_79 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_79 = 1.0 / 0.0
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
                value_80 = local_t2p_l3359_d84bfcad38_73
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                value_83 = -(746.0)
                value_84 = value_82 < value_83
                if value_84:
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
                value_85 = local_t2p_l3359_d84bfcad38_73
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_lnTwo_379416____c4537927de(state)
                _stmt_stack[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _stmt_stack[-1].append(value_89)
                value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                if value_90 == 0.0:
                    value_91 = float('nan') if value_87 == 0.0 or math.isnan(value_87) else math.copysign(float('inf'), value_87 * math.copysign(1.0, value_90))
                else:
                    value_91 = value_87 / value_90
                value_92 = local_t2p_l3359_d84bfcad38_73
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                value_95 = value_94 < 0.0
                if value_95:
                    value_97 = -(0.5)
                    value_96 = value_97
                else:
                    value_96 = 0.5
                value_98 = value_91 + value_96
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_99)
                local_t2p_l3360_c1c6c3d2ea_100 = value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l3359_d84bfcad38_73
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l3360_c1c6c3d2ea_100
                value_105 = -(value_104)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_lnTwo_379416____c4537927de(state)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_108, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_73e301235121.fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead(state, value_103, value_112)
                _stmt_stack[-1].append(value_113)
                local_t2p_l3361_8882c635ea_113 = value_113
                _roots.scopes[-1].append(local_t2p_l3361_8882c635ea_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = _Cell(1.0)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_115)
                _stmt_stack[-1].append(value_116)
                local_t2p_l3362_08d795fbff_116 = _roots.bind(_Cell(value_116))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3363_e13e180e3d_117 = 24.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_119 = local_t2p_l3363_e13e180e3d_117
                            value_120 = value_119 >= 1.0
                            value_121 = value_120
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_121:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_122 = _Cell(1.0)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l3361_8882c635ea_113
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l3362_08d795fbff_116.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_126, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l3363_e13e180e3d_117
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = fn_t2p_rt_core_ts_ratioParts_379222____ba74170084(state, value_130, value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_73e301235121.fn_t2p_rt_core_ts_sumParts_378681____3e6b657ead(state, value_124, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l3362_08d795fbff_116.value = value_137
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_138 = local_t2p_l3363_e13e180e3d_117
                                value_139 = value_138 - 1.0
                                local_t2p_l3363_e13e180e3d_117 = value_139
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
                value_140 = local_t2p_l3360_c1c6c3d2ea_100
                value_141 = value_140 > 1023.0
                if value_141:
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l3362_08d795fbff_116.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                        value_145 = value_144 * 2.0
                        value_146 = _Cell(1023.0)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81(state, value_146)
                        value_148 = value_145 * value_147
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
                value_149 = local_t2p_l3360_c1c6c3d2ea_100
                value_150 = -(1022.0)
                value_151 = value_149 >= value_150
                if value_151:
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l3362_08d795fbff_116.get()
                        _stmt_stack[-1].append(value_152)
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = (value_153._fields[0].get() if value_153._addressed & (1 << 0) else value_153._fields[0])
                        value_155 = local_t2p_l3360_c1c6c3d2ea_100
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81(state, value_156)
                        value_158 = value_154 * value_157
                        return value_158
                    except (_Return, _Thrown) as _stmt_error:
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
                value_159 = local_t2p_l3362_08d795fbff_116.get()
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l3360_c1c6c3d2ea_100
                value_162 = value_161 + 1074.0
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_powerOfTwo_53527____bc586f3d81(state, value_163)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_precise_378474____9a65f15daa(state, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_productParts_378847____a6ae59004e(state, value_160, value_167)
                _stmt_stack[-1].append(value_168)
                local_t2p_l3364_5f23bf9acb_168 = value_168
                _roots.scopes[-1].append(local_t2p_l3364_5f23bf9acb_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l3364_5f23bf9acb_168
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_173)
                local_t2p_l3365_7063b1b2c3_174 = value_174
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l3364_5f23bf9acb_168
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                value_179 = local_t2p_l3365_7063b1b2c3_174
                value_180 = value_178 - value_179
                local_t2p_l3366_581440afe5_180 = value_180
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_182 = local_t2p_l3366_581440afe5_180
                value_183 = value_182 > 0.5
                value_184 = value_183
                if not value_183:
                    value_185 = local_t2p_l3366_581440afe5_180
                    value_186 = value_185 == 0.5
                    value_187 = value_186
                    if value_186:
                        value_188 = local_t2p_l3364_5f23bf9acb_168
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188.get()
                        value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
                        value_191 = value_190 > 0.0
                        value_192 = value_191
                        if not value_191:
                            value_193 = local_t2p_l3364_5f23bf9acb_168
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                            value_196 = value_195 == 0.0
                            value_197 = value_196
                            if value_196:
                                value_198 = local_t2p_l3365_7063b1b2c3_174
                                if 2.0 == 0.0:
                                    value_199 = float('nan')
                                else:
                                    try:
                                        value_199 = math.fmod(value_198, 2.0)
                                    except ValueError:
                                        value_199 = float('nan')
                                value_200 = value_199 == 1.0
                                value_197 = value_200
                            value_192 = value_197
                        value_187 = value_192
                    value_184 = value_187
                local_t2p_l3367_be212fd8c5_200 = value_184
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_202 = local_t2p_l3367_be212fd8c5_200
                if value_202:
                    value_204 = local_t2p_l3365_7063b1b2c3_174
                    value_205 = value_204 + 1.0
                    value_203 = value_205
                else:
                    value_206 = local_t2p_l3365_7063b1b2c3_174
                    value_203 = value_206
                value_207 = value_203 * 5e-324
                return value_207
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405 = False
def fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405(state, local_t2p_l3395_8038c18e66_0, local_t2p_l3396_14d7c2dad8_1):
    "Generated function: fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405"
    global _linked_fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberValueOf_385909____b40e6e0405 = True
    with state._heap.frame(state, (local_t2p_l3395_8038c18e66_0, local_t2p_l3396_14d7c2dad8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3395_8038c18e66_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("valueOf")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_numberReceiver_385520____4cf8d56611(state, value_4, value_5)
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39 = False
def fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39(state, local_t2p_l3434_2dadb68442_0, local_t2p_l3435_16ace346fe_1):
    "Generated function: fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39"
    global _linked_fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isFiniteCall_389319____bcba13ca39 = True
    with state._heap.frame(state, (local_t2p_l3434_2dadb68442_0, local_t2p_l3435_16ace346fe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3435_16ace346fe_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_7)
                local_t2p_l3436_7659c0dd3a_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3436_7659c0dd3a_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_isFiniteNumber_374579____86c17119bc(state, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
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

_linked_fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790 = False
def fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790(state, local_t2p_l3463_1e9ec76b6c_0, local_t2p_l3464_8349e618b6_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790"
    global _linked_fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsStringCompare_395862____f2b4e73790 = True
    with state._heap.frame(state, (local_t2p_l3463_1e9ec76b6c_0, local_t2p_l3464_8349e618b6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3463_1e9ec76b6c_0.get()
                value_4 = local_t2p_l3464_8349e618b6_1.get()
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
                        value_6 = local_t2p_l3463_1e9ec76b6c_0.get()
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l3465_85793c6c64_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l3465_85793c6c64_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l3464_8349e618b6_1.get()
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = value_16(value_15)
                        local_t2p_l3466_787f682176_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l3466_787f682176_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_compareUnits_396016____a2bfbbf074(state, value_13, value_21)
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

_linked_fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3 = False
def fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3(state, local_t2p_l3509_788933d7f7_0, local_t2p_l3510_586e24daff_1, local_t2p_l3511_9738c226ab_2, local_t2p_l3512_a2e7c0e192_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3"
    global _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3, unit_3d0c4d3b503e, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_copyOwnEnumerable_400295__93d22a5ab3 = True
    with state._heap.frame(state, (local_t2p_l3509_788933d7f7_0, local_t2p_l3510_586e24daff_1, local_t2p_l3511_9738c226ab_2, local_t2p_l3512_a2e7c0e192_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3510_586e24daff_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3513_0910ba6052_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3514_2caed95f5c_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l3514_2caed95f5c_8
                            value_11 = local_t2p_l3513_0910ba6052_7.get()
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
                            try:
                                local_t2p_l3515_b4677c6b58_17 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l3516_e07b388e01_18 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_20 = local_t2p_l3516_e07b388e01_18
                                            value_21 = local_t2p_l3511_9738c226ab_2.get()
                                            if value_21 is None:
                                                raise PortableFault(1, None)
                                            value_22 = value_21.get()
                                            value_23 = len(value_22.cells)
                                            value_24 = int(value_23) & ((1 << 64) - 1)
                                            value_25 = float(value_24)
                                            value_26 = value_20 < value_25
                                            value_27 = value_26
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_27:
                                            break
                                        try:
                                            def value_28():
                                                nonlocal local_t2p_l3514_2caed95f5c_8, local_t2p_l3515_b4677c6b58_17, local_t2p_l3516_e07b388e01_18
                                                with _roots.heap.statement_context:
                                                    value_29 = local_t2p_l3511_9738c226ab_2.get()
                                                    _stmt_stack[-1].append(value_29)
                                                    if value_29 is None:
                                                        raise PortableFault(1, None)
                                                    value_30 = value_29.get()
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = local_t2p_l3516_e07b388e01_18
                                                    value_32 = value_31
                                                    if math.isnan(value_32):
                                                        value_32 = 0
                                                    elif math.isinf(value_32):
                                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                                    else:
                                                        value_32 = int(value_32)
                                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                                    if value_33 < 0 or value_33 >= len(value_30.cells):
                                                        raise PortableFault(1, None)
                                                    value_34 = value_30.cells[value_33].get()
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = _Cell(value_34)
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = local_t2p_l3513_0910ba6052_7.get()
                                                    _stmt_stack[-1].append(value_36)
                                                    if value_36 is None:
                                                        raise PortableFault(1, None)
                                                    value_37 = value_36.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = local_t2p_l3514_2caed95f5c_8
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
                                                    value_42 = _Cell(value_41)
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_35, value_42)
                                                    if value_43:
                                                        try:
                                                            local_t2p_l3515_b4677c6b58_17 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_28()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_44():
                                                nonlocal local_t2p_l3514_2caed95f5c_8, local_t2p_l3515_b4677c6b58_17, local_t2p_l3516_e07b388e01_18
                                                try:
                                                    value_45 = local_t2p_l3516_e07b388e01_18
                                                    value_46 = value_45 + 1.0
                                                    local_t2p_l3516_e07b388e01_18 = value_46
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_44()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_47 = local_t2p_l3515_b4677c6b58_17
                                value_48 = not (value_47)
                                value_49 = value_48
                                if value_48:
                                    value_50 = local_t2p_l3510_586e24daff_1.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l3513_0910ba6052_7.get()
                                    _stmt_stack[-1].append(value_52)
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l3514_2caed95f5c_8
                                    value_55 = value_54
                                    if math.isnan(value_55):
                                        value_55 = 0
                                    elif math.isinf(value_55):
                                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                    else:
                                        value_55 = int(value_55)
                                    value_56 = int(value_55) & ((1 << 64) - 1)
                                    if value_56 < 0 or value_56 >= len(value_53.cells):
                                        raise PortableFault(1, None)
                                    value_57 = value_53.cells[value_56].get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(True)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, value_51, value_58, value_59)
                                    value_49 = value_60
                                if value_49:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_61 = local_t2p_l3510_586e24daff_1.get()
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = local_t2p_l3513_0910ba6052_7.get()
                                            _stmt_stack[-1].append(value_63)
                                            if value_63 is None:
                                                raise PortableFault(1, None)
                                            value_64 = value_63.get()
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = local_t2p_l3514_2caed95f5c_8
                                            value_66 = value_65
                                            if math.isnan(value_66):
                                                value_66 = 0
                                            elif math.isinf(value_66):
                                                value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                            else:
                                                value_66 = int(value_66)
                                            value_67 = int(value_66) & ((1 << 64) - 1)
                                            if value_67 < 0 or value_67 >= len(value_64.cells):
                                                raise PortableFault(1, None)
                                            value_68 = value_64.cells[value_67].get()
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_69)
                                            _stmt_stack[-1].append(value_70)
                                            local_t2p_l3517_1f7079b303_70 = _roots.bind(_Cell(value_70))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_72 = local_t2p_l3512_a2e7c0e192_3.get()
                                            if value_72:
                                                def value_73():
                                                    nonlocal local_t2p_l3514_2caed95f5c_8, local_t2p_l3515_b4677c6b58_17
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l3509_788933d7f7_0.get()
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = local_t2p_l3513_0910ba6052_7.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        if value_76 is None:
                                                            raise PortableFault(1, None)
                                                        value_77 = value_76.get()
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l3514_2caed95f5c_8
                                                        value_79 = value_78
                                                        if math.isnan(value_79):
                                                            value_79 = 0
                                                        elif math.isinf(value_79):
                                                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                                        else:
                                                            value_79 = int(value_79)
                                                        value_80 = int(value_79) & ((1 << 64) - 1)
                                                        if value_80 < 0 or value_80 >= len(value_77.cells):
                                                            raise PortableFault(1, None)
                                                        value_81 = value_77.cells[value_80].get()
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = local_t2p_l3517_1f7079b303_70.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_75, value_82, value_84)
                                                value_73()
                                            else:
                                                def value_86():
                                                    nonlocal local_t2p_l3514_2caed95f5c_8, local_t2p_l3515_b4677c6b58_17
                                                    with _roots.heap.statement_context:
                                                        value_87 = local_t2p_l3509_788933d7f7_0.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = local_t2p_l3513_0910ba6052_7.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = local_t2p_l3514_2caed95f5c_8
                                                        value_92 = value_91
                                                        if math.isnan(value_92):
                                                            value_92 = 0
                                                        elif math.isinf(value_92):
                                                            value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                                        else:
                                                            value_92 = int(value_92)
                                                        value_93 = int(value_92) & ((1 << 64) - 1)
                                                        if value_93 < 0 or value_93 >= len(value_90.cells):
                                                            raise PortableFault(1, None)
                                                        value_94 = value_90.cells[value_93].get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l3517_1f7079b303_70.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(True)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = fn_t2p_rt_core_ts_jsSetPropertyMode_44796___02608ca6f5(state, value_88, value_95, value_97, value_98)
                                                value_86()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_100 = local_t2p_l3514_2caed95f5c_8
                                value_101 = value_100 + 1.0
                                local_t2p_l3514_2caed95f5c_8 = value_101
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallHostSession_4028_19a711fcbf = False
def fn_t2p_rt_core_ts_jsInstallHostSession_4028_19a711fcbf(state, local_t2p_l3526_27624fa03f_0, local_t2p_l3527_7d4eef1602_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallHostSession_4028_19a711fcbf"
    global _linked_fn_t2p_rt_core_ts_jsInstallHostSession_4028_19a711fcbf, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallHostSession_4028_19a711fcbf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallHostSession_4028_19a711fcbf = True
    with state._heap.frame(state, (local_t2p_l3526_27624fa03f_0, local_t2p_l3527_7d4eef1602_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("t2p: a source host session is already installed")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_4)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l3526_27624fa03f_0.get()
                state.global_t2p_rt_core_ts_realmHostRun_401617____298aeb80c8.value = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l3527_7d4eef1602_1.get()
                state.global_t2p_rt_core_ts_realmHostRelease_401693___6c0ebb75db.value = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                state.global_t2p_rt_core_ts_realmHostInstalled_401737_c97eef706e.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_405838____973ebae0f3 = False
def fn_t2p_rt_core_ts_t2p_top_405838____973ebae0f3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405838____973ebae0f3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405838____973ebae0f3, unit_232313f05355, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405838____973ebae0f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_405838____973ebae0f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_9184c0ceed.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Number.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_typeErrorClassCache_14440_d2c17c2399 = False
def fn_t2p_rt_core_ts_typeErrorClassCache_14440_d2c17c2399(state):
    "Generated function: fn_t2p_rt_core_ts_typeErrorClassCache_14440_d2c17c2399"
    global _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14440_d2c17c2399, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14440_d2c17c2399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_typeErrorClassCache_14440_d2c17c2399 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_compiledFunctionBodies_74_de78ed113d(state):
    "Generated function: fn_t2p_rt_core_ts_compiledFunctionBodies_74_de78ed113d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l10_bfb1783f2d_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l10_bfb1783f2d_1)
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

_linked_fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9 = False
def fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9(state):
    "Generated function: fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9"
    global _linked_fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringPrototype_157935____fbfb5165b9 = True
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
                value_5 = ""
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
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

_linked_fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2 = False
def fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_270419_done___ini_96fbff32c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_270419____8717f585ce(state)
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

def fn_t2p_rt_core_ts_t2p_top_271244_done___ini_8753339449(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271244_done___ini_8753339449"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_271244____8a4525a967(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0 = False
def fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_271920_done___ini_a169c839c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb(state)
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

def fn_t2p_rt_core_ts_t2p_top_272527_done___ini_c6b60817fe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272527_done___ini_c6b60817fe"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_272527____1638299cfd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d = False
def fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_272953_done___ini_b229b4c31d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_272953____d3a8947f4f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5 = False
def fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273006_done___ini_88bf3d9cf5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_273006____316673b71d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf = False
def fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273053_done___ini_100bb08aaf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b = False
def fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273108_done___ini_ac691cd16b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0 = False
def fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_273770_done___ini_cef28719b0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8 = False
def fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_274277_done___ini_7265eac2c8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_274277____06b85ca08e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11 = False
def fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274419_done___ini_dea45e5b11 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e(state)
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

_linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f = False
def fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f(state):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f"
    global _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f, unit_232313f05355, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_2920e0c03f = True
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

def fn_t2p_rt_core_ts_realmEntryChecks_401489___9716448e06(state):
    "Generated function: fn_t2p_rt_core_ts_realmEntryChecks_401489___9716448e06"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l25_e68f9c066f_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l25_e68f9c066f_1)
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

def fn_t2p_rt_core_ts_realmExitInstalled_401586_a8500795b8(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmExitInstalled_401586_a8500795b8"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_realmHostInstalled_401737_e88180fe24(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_realmHostInstalled_401737_e88180fe24"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1 = False
def fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_405657_done___ini_8d25f42fe1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_405657____b92c8dd54c(state)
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
