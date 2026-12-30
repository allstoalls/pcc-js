# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161 = False
def fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state):
    "Generated function: fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161"
    global _linked_fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_defineData_32015____f53db493eb = False
def fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3, local_t2p_l223_5ab93ccfa9_4, local_t2p_l224_cf6aece5de_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineData_32015____f53db493eb"
    global _linked_fn_t2p_rt_core_ts_defineData_32015____f53db493eb, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineData_32015____f53db493eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineData_32015____f53db493eb = True
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3, local_t2p_l223_5ab93ccfa9_4, local_t2p_l224_cf6aece5de_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l220_e44eb8cb0e_1.get()
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                state._heap.poll()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l221_d6c300ab65_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l222_6f0d581dde_3.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l223_5ab93ccfa9_4.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l224_cf6aece5de_5.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_8, value_12, value_14, value_16, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_isIntegral_51546____332b4b8dbb(state, local_t2p_l346_6915abd1f2_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isIntegral_51546____332b4b8dbb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l346_6915abd1f2_0.get()
            if 1.0 == 0.0:
                value_3 = float('nan')
            else:
                try:
                    value_3 = math.fmod(value_2, 1.0)
                except ValueError:
                    value_3 = float('nan')
            value_4 = value_3 == 0.0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l346_6915abd1f2_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2 = False
def fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2(state, local_t2p_l396_9ca710b6bd_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2"
    global _linked_fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsToUint8_55438____2a0e4737b2 = True
    with state._heap.frame(state, (local_t2p_l396_9ca710b6bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l396_9ca710b6bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_3)
                local_t2p_l397_42544d1d8d_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l397_42544d1d8d_4
                value_7 = local_t2p_l397_42544d1d8d_4
                value_8 = value_6 != value_7
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l397_42544d1d8d_4
                    if 0.0 == 0.0:
                        value_11 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_11 = 1.0 / 0.0
                    value_12 = value_10 == value_11
                    value_9 = value_12
                value_13 = value_9
                if not value_9:
                    value_14 = local_t2p_l397_42544d1d8d_4
                    value_15 = -(1.0)
                    if 0.0 == 0.0:
                        value_16 = float('nan') if value_15 == 0.0 or math.isnan(value_15) else math.copysign(float('inf'), value_15 * math.copysign(1.0, 0.0))
                    else:
                        value_16 = value_15 / 0.0
                    value_17 = value_14 == value_16
                    value_13 = value_17
                if value_13:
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
                value_18 = local_t2p_l397_42544d1d8d_4
                value_19 = local_t2p_l397_42544d1d8d_4
                if 1.0 == 0.0:
                    value_20 = float('nan')
                else:
                    try:
                        value_20 = math.fmod(value_19, 1.0)
                    except ValueError:
                        value_20 = float('nan')
                value_21 = value_18 - value_20
                if 256.0 == 0.0:
                    value_22 = float('nan')
                else:
                    try:
                        value_22 = math.fmod(value_21, 256.0)
                    except ValueError:
                        value_22 = float('nan')
                local_t2p_l398_6356d2a8f4_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l398_6356d2a8f4_22
                value_25 = value_24 < 0.0
                if value_25:
                    value_27 = local_t2p_l398_6356d2a8f4_22
                    value_28 = value_27 + 256.0
                    value_26 = value_28
                else:
                    value_29 = local_t2p_l398_6356d2a8f4_22
                    value_30 = value_29 == 0.0
                    if value_30:
                        value_31 = 0.0
                    else:
                        value_32 = local_t2p_l398_6356d2a8f4_22
                        value_31 = value_32
                    value_26 = value_31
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

_linked_fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd = False
def fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd(state, local_t2p_l502_99e128b1e4_0, local_t2p_l503_ed16e6bea3_1):
    "Generated function: fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd"
    global _linked_fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionPrototypeCall_682_d8934440cd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l502_99e128b1e4_0, local_t2p_l503_ed16e6bea3_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7 = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7(state, local_t2p_l621_978a7447ec_0, local_t2p_l622_45ac3b43a3_1, local_t2p_l623_9ee99d117b_2, local_t2p_l624_a8286437f2_3):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7"
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithPr_342a45aff7 = True
    with state._heap.frame(state, (local_t2p_l621_978a7447ec_0, local_t2p_l622_45ac3b43a3_1, local_t2p_l623_9ee99d117b_2, local_t2p_l624_a8286437f2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l621_978a7447ec_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l622_45ac3b43a3_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l623_9ee99d117b_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l624_a8286437f2_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_2608144cdd(state, value_6, value_7, value_9, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5 = False
def fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5(state, local_t2p_l670_82db0306ec_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5"
    global _linked_fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_requireDerivedParent_8697_107429ccc5 = True
    with state._heap.frame(state, (local_t2p_l670_82db0306ec_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l670_82db0306ec_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                value_5 = value_4
                if not value_4:
                    value_6 = state.global_t2p_rt_core_ts_sourceDerivedClasses_8599_6415206a74.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = local_t2p_l670_82db0306ec_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if not isinstance(value_6, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_6.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
                    value_9 = id(value_8) in value_6.entries
                    value_10 = not (value_9)
                    value_5 = value_10
                if value_5:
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
                value_11 = local_t2p_l670_82db0306ec_0.get()
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = _storage._copy_1ace6f09ebc9cd(value_14, False)
                local_t2p_l671_de96e09137_15 = value_15
                _roots.scopes[-1].append(local_t2p_l671_de96e09137_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l671_de96e09137_15
                value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                value_19 = value_18 == 11
                if value_19:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l671_de96e09137_15
                            if value_20.tag != 11:
                                raise PortableFault(1, None)
                            value_21 = value_20.cells[2].get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = value_21.tag
                            value_23 = value_22 == 7
                            if value_23:
                                value_25 = local_t2p_l671_de96e09137_15
                                if value_25.tag != 11:
                                    raise PortableFault(1, None)
                                value_26 = value_25.cells[2].get()
                                _stmt_stack[-1].append(value_26)
                                value_24 = value_26
                            else:
                                value_27 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_24 = value_29
                            local_t2p_l672_cebd02ed0f_29 = value_24
                            _roots.scopes[-1].append(local_t2p_l672_cebd02ed0f_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l670_82db0306ec_0.get()
                            _stmt_stack[-1].append(value_31)
                            if value_31.tag != 7:
                                raise PortableFault(1, None)
                            value_32 = value_31._read(0)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l672_cebd02ed0f_29
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_35, value_37)
                            value_39 = not (value_38)
                            if value_39:
                                _stmt_stack.append([])
                                try:
                                    value_40 = _Cell("t2p: changed source superclass needs its dynamic constructor selection protocol")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_40)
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
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b = False
def fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b(state, local_t2p_l830_503ec3ddf1_0, local_t2p_l831_ccd751c3fb_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b"
    global _linked_fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_installErrorStack_108211__18ea4e537b = True
    with state._heap.frame(state, (local_t2p_l830_503ec3ddf1_0, local_t2p_l831_ccd751c3fb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l830_503ec3ddf1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l831_ccd751c3fb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l832_11000a4a39_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l832_11000a4a39_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_installStackSlot_107596___011bd00b4e(state, value_4, value_5, value_7, value_9, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107 = False
def fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107(state, local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1):
    "Generated function: fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107"
    global _linked_fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_constructSuppressedError__c61fadb107 = True
    with state._heap.frame(state, (local_t2p_l847_6e7a22aa7c_0, local_t2p_l848_a567c30fd7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l847_6e7a22aa7c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l848_a567c30fd7_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(2.0)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l849_f06c4e3c00_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l849_f06c4e3c00_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_errorConstruct_104423____d2b92e82e6(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l847_6e7a22aa7c_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = value_16.tag
                value_18 = value_17 == 7
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l847_6e7a22aa7c_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("error")
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l848_a567c30fd7_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(True)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(True)
                        _stmt_stack[-1].append(value_30)
                        value_31 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_21, value_22, value_27, value_28, value_29, value_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l847_6e7a22aa7c_0.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32.tag != 7:
                            raise PortableFault(1, None)
                        value_33 = value_32._read(0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("suppressed")
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l848_a567c30fd7_1.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(1.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(True)
                        _stmt_stack[-1].append(value_43)
                        value_44 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_34, value_35, value_40, value_41, value_42, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540 = False
def fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540(state, local_t2p_l852_424eb2d74c_0, local_t2p_l853_a16b08583d_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540"
    global _linked_fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsErrorToString_113573____d002627540 = True
    with state._heap.frame(state, (local_t2p_l852_424eb2d74c_0, local_t2p_l853_a16b08583d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l852_424eb2d74c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l853_a16b08583d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_errorToString_113678____676516945f(state, value_4, value_6)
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

_linked_fn_t2p_rt_core_ts_symbolCreate_118699____761284696e = False
def fn_t2p_rt_core_ts_symbolCreate_118699____761284696e(state, local_t2p_l882_9d551eadc5_0, local_t2p_l883_04753322ef_1, local_t2p_l884_c044311f5f_2):
    "Generated function: fn_t2p_rt_core_ts_symbolCreate_118699____761284696e"
    global _linked_fn_t2p_rt_core_ts_symbolCreate_118699____761284696e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolCreate_118699____761284696e:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolCreate_118699____761284696e = True
    with state._heap.frame(state, (local_t2p_l882_9d551eadc5_0, local_t2p_l883_04753322ef_1, local_t2p_l884_c044311f5f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = state.global_t2p_rt_core_ts_nextSymbolHash_16208____c69aeb4573.get()
                value_5 = value_4 + 1.0
                if 4294967296.0 == 0.0:
                    value_6 = float('nan')
                else:
                    try:
                        value_6 = math.fmod(value_5, 4294967296.0)
                    except ValueError:
                        value_6 = float('nan')
                state.global_t2p_rt_core_ts_nextSymbolHash_16208____c69aeb4573.value = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l882_9d551eadc5_0.get()
                        value_8 = local_t2p_l883_04753322ef_1.get()
                        value_9 = local_t2p_l884_c044311f5f_2.get()
                        value_10 = state.global_t2p_rt_core_ts_nextSymbolHash_16208____c69aeb4573.get()
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(value_7, value_8, value_10, value_9)
                        local_t2p_l885_4a798794b6_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l885_4a798794b6_11)
                    value_14 = value_13
                value_15 = value_14
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, (value_15,))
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

def fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, local_t2p_l1013_78f7c393d1_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b"
    with state._heap.frame(state, (local_t2p_l1013_78f7c393d1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1013_78f7c393d1_0.get()
                    value_3 = value_2.tag
                    local_t2p_l1014_c613cca9a6_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1014_c613cca9a6_3
                    value_6 = value_5 == 0
                    value_7 = value_6
                    if not value_6:
                        value_8 = local_t2p_l1014_c613cca9a6_3
                        value_9 = value_8 == 1
                        value_7 = value_9
                    if value_7:
                        try:
                            return False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l1014_c613cca9a6_3
                            value_11 = value_10 == 2
                            if value_11:
                                try:
                                    value_12 = local_t2p_l1013_78f7c393d1_0.get()
                                    if value_12.tag != 2:
                                        raise PortableFault(1, None)
                                    value_13 = value_12._read(0)
                                    return value_13
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_14 = local_t2p_l1014_c613cca9a6_3
                                    value_15 = value_14 == 3
                                    if value_15:
                                        def value_16():
                                            nonlocal local_t2p_l1014_c613cca9a6_3
                                            with _roots.heap.statement_context:
                                                value_17 = local_t2p_l1013_78f7c393d1_0.get()
                                                _stmt_stack[-1].append(value_17)
                                                if value_17.tag != 3:
                                                    raise PortableFault(1, None)
                                                value_18 = value_17._read(0)
                                                value_19 = value_18 != 0.0
                                                value_20 = value_19
                                                if value_19:
                                                    value_21 = local_t2p_l1013_78f7c393d1_0.get()
                                                    _stmt_stack[-1].append(value_21)
                                                    if value_21.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_22 = value_21._read(0)
                                                    value_23 = local_t2p_l1013_78f7c393d1_0.get()
                                                    _stmt_stack[-1].append(value_23)
                                                    if value_23.tag != 3:
                                                        raise PortableFault(1, None)
                                                    value_24 = value_23._read(0)
                                                    value_25 = value_22 == value_24
                                                    value_20 = value_25
                                                return (value_20,)
                                        _forwarded = value_16()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_26():
                                            nonlocal local_t2p_l1014_c613cca9a6_3
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l1014_c613cca9a6_3
                                                value_28 = value_27 == 5
                                                if value_28:
                                                    with _roots.heap.statement_context:
                                                        return (True,)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l1014_c613cca9a6_3
                                                        value_30 = value_29 == 4
                                                        if value_30:
                                                            with _roots.heap.statement_context:
                                                                value_31 = local_t2p_l1013_78f7c393d1_0.get()
                                                                _stmt_stack[-1].append(value_31)
                                                                if value_31.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_32 = value_31._read(0)
                                                                value_33 = value_32 != ""
                                                                return (value_33,)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_34 = local_t2p_l1014_c613cca9a6_3
                                                                value_35 = value_34 == 8
                                                                if value_35:
                                                                    with _roots.heap.statement_context:
                                                                        value_36 = local_t2p_l1013_78f7c393d1_0.get()
                                                                        _stmt_stack[-1].append(value_36)
                                                                        if value_36.tag != 8:
                                                                            raise PortableFault(1, None)
                                                                        value_37 = value_36._read(0)
                                                                        value_38 = value_37 != "0"
                                                                        return (value_38,)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_39 = local_t2p_l1014_c613cca9a6_3
                                                                        value_40 = value_39 == 6
                                                                        value_41 = value_40
                                                                        if not value_40:
                                                                            value_42 = local_t2p_l1014_c613cca9a6_3
                                                                            value_43 = value_42 == 7
                                                                            value_41 = value_43
                                                                        if value_41:
                                                                            with _roots.heap.statement_context:
                                                                                return (True,)
                                                                        else:
                                                                            pass
                                        _forwarded = value_26()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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

_linked_fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d = False
def fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d(state, local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1):
    "Generated function: fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d"
    global _linked_fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_booleanValue_134782____6242eeb36d = True
    with state._heap.frame(state, (local_t2p_l1019_ac9ed1027f_0, local_t2p_l1020_1030a3f7bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1019_ac9ed1027f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 2
                if value_5:
                    try:
                        value_6 = local_t2p_l1019_ac9ed1027f_0.get()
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
                value_7 = local_t2p_l1019_ac9ed1027f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    with _roots.heap.scope_context:
                        try:
                            value_10 = local_t2p_l1019_ac9ed1027f_0.get()
                            if value_10.tag != 7:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                            value_14 = _storage._copy_1ace6f09ebc9cd(value_13, False)
                            local_t2p_l1021_4bcb4f8976_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l1021_4bcb4f8976_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l1021_4bcb4f8976_14
                            value_17 = _storage._read_tag_1ace6f09ebc9cd(value_16, _roots.operands[-1])
                            value_18 = value_17 == 21
                            value_19 = value_18
                            if value_18:
                                value_20 = local_t2p_l1021_4bcb4f8976_14
                                if value_20.tag != 21:
                                    raise PortableFault(1, None)
                                value_21 = value_20.cells[0].get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = value_21.tag
                                value_23 = value_22 == 2
                                value_19 = value_23
                            if value_19:
                                try:
                                    value_24 = local_t2p_l1021_4bcb4f8976_14
                                    if value_24.tag != 21:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.cells[0].get()
                                    _roots.operands[0].append(value_25)
                                    return value_25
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
                value_26 = local_t2p_l1020_1030a3f7bd_1.get()
                value_27 = value_26 + " requires that 'this' be a Boolean"
                value_28 = "Boolean.prototype." + value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_29)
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

_linked_fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e = False
def fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e(state, local_t2p_l1145_410750a4d8_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e"
    global _linked_fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e, unit_524762336638
    if not _linked_fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        _linked_fn_t2p_rt_core_ts_digits64_149156____b274ec4f3e = True
    with state._heap.frame(state, (local_t2p_l1145_410750a4d8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1145_410750a4d8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, value_3)
                local_t2p_l1146_cfff42b6f7_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l1146_cfff42b6f7_4
                value_7 = value_6 + 63.0
                value_8 = local_t2p_l1146_cfff42b6f7_4
                value_9 = value_8 + 63.0
                if 64.0 == 0.0:
                    value_10 = float('nan')
                else:
                    try:
                        value_10 = math.fmod(value_9, 64.0)
                    except ValueError:
                        value_10 = float('nan')
                value_11 = value_7 - value_10
                if 64.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 64.0))
                else:
                    value_12 = value_11 / 64.0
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

_linked_fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99 = False
def fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, local_t2p_l1205_51ff5ca962_0):
    "Generated function: fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99"
    global _linked_fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99 = True
    with state._heap.frame(state, (local_t2p_l1205_51ff5ca962_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1205_51ff5ca962_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l1206_497353d60a_4 = value_4
                _roots.scopes[-1].append(local_t2p_l1206_497353d60a_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1206_497353d60a_4
                value_7 = value_6.tag
                value_8 = value_7 == 8
                if value_8:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l1206_497353d60a_4
                            if value_9.tag != 8:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintSigned_148283____0a8fa38aea(state, value_11)
                            _stmt_stack[-1].append(value_12)
                            local_t2p_l1207_58134b0d4f_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1207_58134b0d4f_12
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                            value_17 = not (value_16)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1207_58134b0d4f_12
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_bigintMake_149018____118274a36f(state, value_18, value_22)
                            _stmt_stack[-1].append(value_23)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1206_497353d60a_4
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_25)
                value_27 = -(value_26)
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_28,))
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

_linked_fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396 = False
def fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396(state, local_t2p_l1254_322aa9bc6c_0, local_t2p_l1255_7c2e749da2_1):
    "Generated function: fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396"
    global _linked_fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringIndex_161279____c1873d3396 = True
    with state._heap.frame(state, (local_t2p_l1254_322aa9bc6c_0, local_t2p_l1255_7c2e749da2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l1254_322aa9bc6c_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l1256_db7b8302ba_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l1256_db7b8302ba_6)
                    value_9 = value_8
                local_t2p_l1257_e4bec27cc2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1257_e4bec27cc2_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1255_7c2e749da2_1.get()
                value_12 = value_11 < 0.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l1255_7c2e749da2_1.get()
                    value_15 = local_t2p_l1257_e4bec27cc2_9
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = len(value_16.cells)
                    value_18 = int(value_17) & ((1 << 64) - 1)
                    value_19 = float(value_18)
                    value_20 = value_14 >= value_19
                    value_13 = value_20
                value_21 = value_13
                if not value_13:
                    value_22 = local_t2p_l1255_7c2e749da2_1.get()
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = fn_t2p_rt_core_ts_isIntegral_51546____332b4b8dbb(state, value_23)
                    value_25 = not (value_24)
                    value_21 = value_25
                if value_21:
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
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1257_e4bec27cc2_9
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1255_7c2e749da2_1.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1255_7c2e749da2_1.get()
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

def fn_t2p_rt_core_ts_clamp_163958____500368f993(state, local_t2p_l1282_a3c76ab328_0, local_t2p_l1283_c52587626a_1, local_t2p_l1284_8eb395771a_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_clamp_163958____500368f993"
    with state._heap.frame(state, (local_t2p_l1282_a3c76ab328_0, local_t2p_l1283_c52587626a_1, local_t2p_l1284_8eb395771a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1282_a3c76ab328_0.get()
                value_5 = local_t2p_l1283_c52587626a_1.get()
                value_6 = value_4 < value_5
                if value_6:
                    try:
                        value_7 = local_t2p_l1283_c52587626a_1.get()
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
                value_8 = local_t2p_l1282_a3c76ab328_0.get()
                value_9 = local_t2p_l1284_8eb395771a_2.get()
                value_10 = value_8 > value_9
                if value_10:
                    try:
                        value_11 = local_t2p_l1284_8eb395771a_2.get()
                        return value_11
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
                value_12 = local_t2p_l1282_a3c76ab328_0.get()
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

_linked_fn_t2p_rt_core_ts_unitsLastIndexOf_164501___ea99250b3c = False
def fn_t2p_rt_core_ts_unitsLastIndexOf_164501___ea99250b3c(state, local_t2p_l1293_d1227a5353_0, local_t2p_l1294_54ab7f0ac5_1, local_t2p_l1295_bfe53dcffb_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsLastIndexOf_164501___ea99250b3c"
    global _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_164501___ea99250b3c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_164501___ea99250b3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_164501___ea99250b3c = True
    with state._heap.frame(state, (local_t2p_l1293_d1227a5353_0, local_t2p_l1294_54ab7f0ac5_1, local_t2p_l1295_bfe53dcffb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1293_d1227a5353_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = local_t2p_l1294_54ab7f0ac5_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_8 - value_13
                local_t2p_l1296_9c730cf0af_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1295_bfe53dcffb_2.get()
                value_17 = local_t2p_l1296_9c730cf0af_14
                value_18 = value_16 < value_17
                if value_18:
                    try:
                        value_19 = local_t2p_l1295_bfe53dcffb_2.get()
                        local_t2p_l1296_9c730cf0af_14 = value_19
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l1296_9c730cf0af_14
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
                                value_23 = local_t2p_l1293_d1227a5353_0.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1294_54ab7f0ac5_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1296_9c730cf0af_14
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_unitsMatchAt_164089____4f7625298d(state, value_24, value_26, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l1296_9c730cf0af_14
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_31 = local_t2p_l1296_9c730cf0af_14
                                value_32 = value_31 - 1.0
                                local_t2p_l1296_9c730cf0af_14 = value_32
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
                value_33 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf = False
def fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf(state, local_t2p_l1314_037bf3f312_0, local_t2p_l1315_6d85839cc5_1):
    "Generated function: fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf"
    global _linked_fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringAt_166093____ebf3c89ecf = True
    with state._heap.frame(state, (local_t2p_l1314_037bf3f312_0, local_t2p_l1315_6d85839cc5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1314_037bf3f312_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("at")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1316_94b83c0777_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1316_94b83c0777_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1315_6d85839cc5_1.get()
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
                local_t2p_l1317_65ba9e4b78_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1317_65ba9e4b78_13
                value_16 = value_15 >= 0.0
                if value_16:
                    value_18 = local_t2p_l1317_65ba9e4b78_13
                    value_17 = value_18
                else:
                    value_19 = local_t2p_l1316_94b83c0777_6
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = len(value_20.cells)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = local_t2p_l1317_65ba9e4b78_13
                    value_25 = value_23 + value_24
                    value_17 = value_25
                local_t2p_l1318_7602cd944c_25 = value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1318_7602cd944c_25
                value_28 = value_27 < 0.0
                value_29 = value_28
                if not value_28:
                    value_30 = local_t2p_l1318_7602cd944c_25
                    value_31 = local_t2p_l1316_94b83c0777_6
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = len(value_32.cells)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    value_35 = float(value_34)
                    value_36 = value_30 >= value_35
                    value_29 = value_36
                if value_29:
                    try:
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_37)
                        return value_37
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
                value_38 = local_t2p_l1316_94b83c0777_6
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1318_7602cd944c_25
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1318_7602cd944c_25
                value_43 = value_42 + 1.0
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_39, value_41, value_44)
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

def fn_t2p_rt_core_ts_caseRangeContains_188501__dab2dc4026(state, local_t2p_l1577_59efa7a20f_0, local_t2p_l1578_7ac6d9586f_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseRangeContains_188501__dab2dc4026"
    with state._heap.frame(state, (local_t2p_l1577_59efa7a20f_0, local_t2p_l1578_7ac6d9586f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1579_8206e46504_2 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l1577_59efa7a20f_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                if 2.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                else:
                    value_9 = value_8 / 2.0
                local_t2p_l1580_1909955480_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_11 = local_t2p_l1579_8206e46504_2
                        value_12 = local_t2p_l1580_1909955480_9
                        value_13 = value_11 < value_12
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        try:
                            value_15 = local_t2p_l1579_8206e46504_2
                            value_16 = local_t2p_l1580_1909955480_9
                            value_17 = local_t2p_l1579_8206e46504_2
                            value_18 = value_16 - value_17
                            value_19 = local_t2p_l1580_1909955480_9
                            value_20 = local_t2p_l1579_8206e46504_2
                            value_21 = value_19 - value_20
                            if 2.0 == 0.0:
                                value_22 = float('nan')
                            else:
                                try:
                                    value_22 = math.fmod(value_21, 2.0)
                                except ValueError:
                                    value_22 = float('nan')
                            value_23 = value_18 - value_22
                            if 2.0 == 0.0:
                                value_24 = float('nan') if value_23 == 0.0 or math.isnan(value_23) else math.copysign(float('inf'), value_23 * math.copysign(1.0, 2.0))
                            else:
                                value_24 = value_23 / 2.0
                            value_25 = value_15 + value_24
                            local_t2p_l1581_2d87df055c_25 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l1578_7ac6d9586f_1.get()
                            value_28 = local_t2p_l1577_59efa7a20f_0.get()
                            _stmt_stack[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1581_2d87df055c_25
                            value_31 = value_30 * 2.0
                            value_32 = value_31
                            if math.isnan(value_32):
                                value_32 = 0
                            elif math.isinf(value_32):
                                value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                            else:
                                value_32 = int(value_32)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            if value_33 < 0 or value_33 >= len(value_29.cells):
                                raise PortableFault(1, None)
                            value_34 = value_29.cells[value_33].get()
                            value_35 = value_27 < value_34
                            if value_35:
                                try:
                                    value_36 = local_t2p_l1581_2d87df055c_25
                                    local_t2p_l1580_1909955480_9 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l1578_7ac6d9586f_1.get()
                                    value_38 = local_t2p_l1577_59efa7a20f_0.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l1581_2d87df055c_25
                                    value_41 = value_40 * 2.0
                                    value_42 = value_41 + 1.0
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_39.cells[value_44].get()
                                    value_46 = value_37 > value_45
                                    if value_46:
                                        def value_47():
                                            nonlocal local_t2p_l1579_8206e46504_2, local_t2p_l1580_1909955480_9, local_t2p_l1581_2d87df055c_25
                                            try:
                                                value_48 = local_t2p_l1581_2d87df055c_25
                                                value_49 = value_48 + 1.0
                                                local_t2p_l1579_8206e46504_2 = value_49
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
                                    else:
                                        def value_50():
                                            nonlocal local_t2p_l1579_8206e46504_2, local_t2p_l1580_1909955480_9, local_t2p_l1581_2d87df055c_25
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_50()
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed = False
def fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed(state, local_t2p_l1728_bc9a76fea5_0, local_t2p_l1729_d5fb8267a7_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed"
    global _linked_fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayFlatMap_200206____63a69c47ed = True
    with state._heap.frame(state, (local_t2p_l1728_bc9a76fea5_0, local_t2p_l1729_d5fb8267a7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1728_bc9a76fea5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1730_05bb28ad5a_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1729_d5fb8267a7_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1731_c24e0893ea_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1731_c24e0893ea_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1729_d5fb8267a7_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1732_87c7f8248c_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1728_bc9a76fea5_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_73e301235121.fn_t2p_rt_core_ts_arraySpeciesCreate_197600_10e71a3f36(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l1733_9f592727ef_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1734_7752b93034_24 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1735_548abfbf50_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l1735_548abfbf50_25
                            value_28 = local_t2p_l1730_05bb28ad5a_5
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_31 = local_t2p_l1735_548abfbf50_25
                                            local_t2p_l1736_d5257b47c1_31 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_33 = local_t2p_l1736_d5257b47c1_31
                                        value_34 = value_33 == 0.0
                                        if value_34:
                                            value_35 = "0"
                                        else:
                                            value_36 = local_t2p_l1736_d5257b47c1_31
                                            value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                            value_35 = value_37
                                        value_38 = _roots.keep(value_35)
                                    value_39 = "" + value_38
                                    value_40 = value_39
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                    _stmt_stack[-1].append(value_41)
                                    state._heap.poll()
                                    local_t2p_l1737_c8d83a8490_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l1728_bc9a76fea5_0.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l1737_c8d83a8490_41.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_44, value_46)
                                    if value_47:
                                        def value_48():
                                            nonlocal local_t2p_l1730_05bb28ad5a_5, local_t2p_l1734_7752b93034_24, local_t2p_l1735_548abfbf50_25
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_49 = local_t2p_l1731_c24e0893ea_10.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell(value_49)
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l1732_87c7f8248c_18.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_53 = local_t2p_l1728_bc9a76fea5_0.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = _Cell(value_53)
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = local_t2p_l1737_c8d83a8490_41.get()
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = _Cell(value_55)
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = _Cell(value_57)
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = local_t2p_l1735_548abfbf50_25
                                                            value_60 = value_59
                                                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
                                                            _stmt_stack[-1].append(value_61)
                                                            state._heap.poll()
                                                            value_62 = _Cell(value_61)
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = local_t2p_l1728_bc9a76fea5_0.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = _roots.keep(_Vector([value_58, value_62, value_64], 3))
                                                            local_t2p_l1738_b927b68822_65 = _roots.bind(_Cell(value_65))
                                                        value_67 = _roots.keep(local_t2p_l1738_b927b68822_65)
                                                        value_68 = value_67
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_50, value_52, value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    local_t2p_l1739_18e2cbe73b_70 = _roots.bind(_Cell(value_70))
                                                with _roots.heap.statement_context:
                                                    value_72 = local_t2p_l1739_18e2cbe73b_70.get()
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_73)
                                                    if value_74:
                                                        with _roots.heap.statement_context:
                                                            value_75 = local_t2p_l1739_18e2cbe73b_70.get()
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = _Cell(value_75)
                                                            _stmt_stack[-1].append(value_76)
                                                            value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_76)
                                                            local_t2p_l1740_c799d710c8_77 = value_77
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l1741_52cb2ec999_78 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_80 = local_t2p_l1741_52cb2ec999_78
                                                                        value_81 = local_t2p_l1740_c799d710c8_77
                                                                        value_82 = value_80 < value_81
                                                                        value_83 = value_82
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_83:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_84 = local_t2p_l1741_52cb2ec999_78
                                                                                        local_t2p_l1742_86d2310fff_84 = value_84
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_86 = local_t2p_l1742_86d2310fff_84
                                                                                    value_87 = value_86 == 0.0
                                                                                    if value_87:
                                                                                        value_88 = "0"
                                                                                    else:
                                                                                        value_89 = local_t2p_l1742_86d2310fff_84
                                                                                        value_90 = _roots.keep(_t2p_float_text(value_89, 64, "Decimal"))
                                                                                        value_88 = value_90
                                                                                    value_91 = _roots.keep(value_88)
                                                                                value_92 = "" + value_91
                                                                                value_93 = value_92
                                                                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                                                _stmt_stack[-1].append(value_94)
                                                                                state._heap.poll()
                                                                                local_t2p_l1743_be3afb5a83_94 = _roots.bind(_Cell(value_94))
                                                                            with _roots.heap.statement_context:
                                                                                value_96 = local_t2p_l1739_18e2cbe73b_70.get()
                                                                                _stmt_stack[-1].append(value_96)
                                                                                value_97 = _Cell(value_96)
                                                                                _stmt_stack[-1].append(value_97)
                                                                                value_98 = local_t2p_l1743_be3afb5a83_94.get()
                                                                                _stmt_stack[-1].append(value_98)
                                                                                value_99 = _Cell(value_98)
                                                                                _stmt_stack[-1].append(value_99)
                                                                                value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsHasPropertyKey_130401___0a27f15fa7(state, value_97, value_99)
                                                                                if value_100:
                                                                                    def value_101():
                                                                                        nonlocal local_t2p_l1730_05bb28ad5a_5, local_t2p_l1734_7752b93034_24, local_t2p_l1735_548abfbf50_25, local_t2p_l1740_c799d710c8_77, local_t2p_l1741_52cb2ec999_78
                                                                                        with _roots.heap.statement_context:
                                                                                            value_102 = local_t2p_l1733_9f592727ef_23.get()
                                                                                            _stmt_stack[-1].append(value_102)
                                                                                            value_103 = _Cell(value_102)
                                                                                            _stmt_stack[-1].append(value_103)
                                                                                            value_104 = local_t2p_l1734_7752b93034_24
                                                                                            value_105 = _Cell(value_104)
                                                                                            _stmt_stack[-1].append(value_105)
                                                                                            value_106 = local_t2p_l1739_18e2cbe73b_70.get()
                                                                                            _stmt_stack[-1].append(value_106)
                                                                                            value_107 = _Cell(value_106)
                                                                                            _stmt_stack[-1].append(value_107)
                                                                                            value_108 = local_t2p_l1743_be3afb5a83_94.get()
                                                                                            _stmt_stack[-1].append(value_108)
                                                                                            value_109 = _Cell(value_108)
                                                                                            _stmt_stack[-1].append(value_109)
                                                                                            value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_107, value_109)
                                                                                            _stmt_stack[-1].append(value_110)
                                                                                            value_111 = _Cell(value_110)
                                                                                            _stmt_stack[-1].append(value_111)
                                                                                            value_112 = local_t2p_l1740_c799d710c8_77
                                                                                            value_113 = _Cell(value_112)
                                                                                            _stmt_stack[-1].append(value_113)
                                                                                            value_114 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be(state, value_103, value_105, value_111, value_113)
                                                                                            local_t2p_l1734_7752b93034_24 = value_114
                                                                                    value_101()
                                                                                else:
                                                                                    pass
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_115 = local_t2p_l1741_52cb2ec999_78
                                                                            value_116 = value_115 + 1.0
                                                                            local_t2p_l1741_52cb2ec999_78 = value_116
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
                                                            value_117 = local_t2p_l1733_9f592727ef_23.get()
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _Cell(value_117)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = local_t2p_l1734_7752b93034_24
                                                            value_120 = _Cell(value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = local_t2p_l1739_18e2cbe73b_70.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = _Cell(value_121)
                                                            _stmt_stack[-1].append(value_122)
                                                            value_123 = local_t2p_l1730_05bb28ad5a_5
                                                            value_124 = _Cell(value_123)
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayFlatMapAppend_199840_875dc830be(state, value_118, value_120, value_122, value_124)
                                                            local_t2p_l1734_7752b93034_24 = value_125
                                        value_48()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l1735_548abfbf50_25
                                value_127 = value_126 + 1.0
                                local_t2p_l1735_548abfbf50_25 = value_127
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
                value_128 = local_t2p_l1733_9f592727ef_23.get()
                _roots.operands[0].append(value_128)
                return value_128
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

def fn_t2p_rt_core_ts_boundArguments_232043____438d69743d(state, local_t2p_l2112_efb6af0976_0, local_t2p_l2113_72e716c4eb_1):
    "Generated function: fn_t2p_rt_core_ts_boundArguments_232043____438d69743d"
    with state._heap.frame(state, (local_t2p_l2112_efb6af0976_0, local_t2p_l2113_72e716c4eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2114_3c49b0c4ba_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2114_3c49b0c4ba_3)
                    value_6 = value_5
                local_t2p_l2115_20f3613a15_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2115_20f3613a15_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2116_a66c5806b9_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l2116_a66c5806b9_7
                            value_10 = local_t2p_l2112_efb6af0976_0.get()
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
                                value_17 = local_t2p_l2115_20f3613a15_6
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l2112_efb6af0976_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l2116_a66c5806b9_7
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
                                value_25 = value_18.capacity
                                try:
                                    value_18.cells.append(_Cell(value_24))
                                    value_26 = len(value_18.cells)
                                    value_18.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_18.capacity != value_25:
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
                                value_27 = local_t2p_l2116_a66c5806b9_7
                                value_28 = value_27 + 1.0
                                local_t2p_l2116_a66c5806b9_7 = value_28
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
                    local_t2p_l2117_42f2b061dc_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l2117_42f2b061dc_28
                            value_31 = local_t2p_l2113_72e716c4eb_1.get()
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
                                value_38 = local_t2p_l2115_20f3613a15_6
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l2113_72e716c4eb_1.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l2117_42f2b061dc_28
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
                                _stmt_stack[-1].append(value_45)
                                value_46 = value_39.capacity
                                try:
                                    value_39.cells.append(_Cell(value_45))
                                    value_47 = len(value_39.cells)
                                    value_39.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                                    if value_39.capacity != value_46:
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
                                value_48 = local_t2p_l2117_42f2b061dc_28
                                value_49 = value_48 + 1.0
                                local_t2p_l2117_42f2b061dc_28 = value_49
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
                value_50 = local_t2p_l2115_20f3613a15_6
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

_linked_fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91 = False
def fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91(state, local_t2p_l2134_d72e05915b_0, local_t2p_l2135_a8c0a85d66_1):
    "Generated function: fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91"
    global _linked_fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91, unit_232313f05355, unit_3d0c4d3b503e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91 = True
    with state._heap.frame(state, (local_t2p_l2134_d72e05915b_0, local_t2p_l2135_a8c0a85d66_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2136_a5b7911545_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2136_a5b7911545_3)
                    value_6 = value_5
                local_t2p_l2137_bb41b57ae8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2137_bb41b57ae8_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2134_d72e05915b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("CreateListFromArrayLike called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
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
                        value_13 = local_t2p_l2137_bb41b57ae8_6
                        _roots.operands[0].append(value_13)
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
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2134_d72e05915b_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("length")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_18)
                local_t2p_l2138_70ba8f31e4_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2139_af7692fc3a_20 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2138_70ba8f31e4_19
                value_23 = value_22 > 0.0
                if value_23:
                    try:
                        value_24 = local_t2p_l2138_70ba8f31e4_19
                        value_25 = local_t2p_l2138_70ba8f31e4_19
                        if 1.0 == 0.0:
                            value_26 = float('nan')
                        else:
                            try:
                                value_26 = math.fmod(value_25, 1.0)
                            except ValueError:
                                value_26 = float('nan')
                        value_27 = value_24 - value_26
                        local_t2p_l2139_af7692fc3a_20 = value_27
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
                value_28 = local_t2p_l2138_70ba8f31e4_19
                if 0.0 == 0.0:
                    value_29 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_29 = 1.0 / 0.0
                value_30 = value_28 == value_29
                value_31 = value_30
                if not value_30:
                    value_32 = local_t2p_l2139_af7692fc3a_20
                    value_33 = value_32 > 65536.0
                    value_31 = value_33
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l2135_a8c0a85d66_1.get()
                        value_35 = value_34 + " argument list exceeds the admitted 65536-element resource bound"
                        value_36 = "t2p: " + value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_37)
                        _stmt_stack[-1].append(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l2137_bb41b57ae8_6
                        _roots.operands[0].append(value_39)
                        return value_39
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
                    local_t2p_l2140_a332380b36_39 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_41 = local_t2p_l2140_a332380b36_39
                            value_42 = local_t2p_l2139_af7692fc3a_20
                            value_43 = value_41 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l2137_bb41b57ae8_6
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l2134_d72e05915b_0.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                with _roots.heap.scope_context:
                                    try:
                                        value_49 = local_t2p_l2140_a332380b36_39
                                        local_t2p_l2141_f343ed8047_49 = value_49
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_51 = local_t2p_l2141_f343ed8047_49
                                    value_52 = value_51 == 0.0
                                    if value_52:
                                        value_53 = "0"
                                    else:
                                        value_54 = local_t2p_l2141_f343ed8047_49
                                        value_55 = _roots.keep(_t2p_float_text(value_54, 64, "Decimal"))
                                        value_53 = value_55
                                    value_56 = _roots.keep(value_53)
                                value_57 = value_56 + ""
                                value_58 = "" + value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_46.capacity
                                try:
                                    value_46.cells.append(_Cell(value_60))
                                    value_62 = len(value_46.cells)
                                    value_46.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                                    if value_46.capacity != value_61:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_63 = local_t2p_l2140_a332380b36_39
                                value_64 = value_63 + 1.0
                                local_t2p_l2140_a332380b36_39 = value_64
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
                value_65 = local_t2p_l2137_bb41b57ae8_6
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

_linked_fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8 = False
def fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8(state, local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1, local_t2p_l2186_5ac137252b_2, local_t2p_l2187_98a3ab2c70_3, local_t2p_l2188_503b36c4b5_4) -> bool:
    "Generated function: fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8"
    global _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8, unit_232313f05355, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8 = True
    with state._heap.frame(state, (local_t2p_l2184_9f42a4bd69_0, local_t2p_l2185_58c475bb7c_1, local_t2p_l2186_5ac137252b_2, local_t2p_l2187_98a3ab2c70_3, local_t2p_l2188_503b36c4b5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2184_9f42a4bd69_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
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
                value_9 = local_t2p_l2184_9f42a4bd69_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_1ace6f09ebc9cd(value_12, _roots.operands[-1])
                value_14 = value_13 == 1
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2184_9f42a4bd69_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2185_58c475bb7c_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2186_5ac137252b_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2187_98a3ab2c70_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2188_503b36c4b5_4.get()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_248386____ae0c98acd1(state, value_16, value_18, value_20, value_22, value_24)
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
                value_26 = local_t2p_l2184_9f42a4bd69_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_75f9ded744(state, value_27)
                value_29 = not (value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: Reflect.set on this exotic target needs its native profile")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_30)
                        _stmt_stack[-1].append(value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_32)
                state._heap.poll()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = local_t2p_l2184_9f42a4bd69_0.get()
                        value_35 = _Cell(value_34)
                        value_36 = local_t2p_l2185_58c475bb7c_1.get()
                        value_37 = _Cell(value_36)
                        value_38 = _Vector([value_35, value_37], 2)
                        local_t2p_l2189_c95ce782d4_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l2189_c95ce782d4_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_33, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l2190_68946f6079_43 = value_43
                _roots.scopes[-1].append(local_t2p_l2190_68946f6079_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l2190_68946f6079_43
                value_46 = value_45.tag
                value_47 = value_46 == 0
                if value_47:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l2184_9f42a4bd69_0.get()
                            _stmt_stack[-1].append(value_48)
                            if value_48.tag != 7:
                                raise PortableFault(1, None)
                            value_49 = value_48._read(0)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            local_t2p_l2191_fdd3f9dae6_51 = value_51
                            _roots.scopes[-1].append(local_t2p_l2191_fdd3f9dae6_51)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l2191_fdd3f9dae6_51
                            value_54 = value_53.tag
                            value_55 = value_54 == 7
                            if value_55:
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l2191_fdd3f9dae6_51
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l2185_58c475bb7c_1.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l2186_5ac137252b_2.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l2187_98a3ab2c70_3.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l2188_503b36c4b5_4.get()
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = fn_t2p_rt_core_ts_setWithReceiverMode_24118_96346fe6f8(state, value_57, value_59, value_61, value_63, value_65)
                                    return value_66
                                except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l2190_68946f6079_43
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("set")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_68, value_69)
                        value_71 = value_70
                        if not value_70:
                            value_72 = local_t2p_l2190_68946f6079_43
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("get")
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_73, value_74)
                            value_71 = value_75
                        if value_71:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l2190_68946f6079_43
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("set")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l2192_5d1ef80db9_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l2192_5d1ef80db9_79)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_81 = local_t2p_l2192_5d1ef80db9_79
                                    value_82 = value_81.tag
                                    value_83 = value_82 == 0
                                    if value_83:
                                        def value_84():
                                            with _roots.heap.statement_context:
                                                value_85 = local_t2p_l2188_503b36c4b5_4.get()
                                                if value_85:
                                                    with _roots.heap.statement_context:
                                                        value_86 = local_t2p_l2185_58c475bb7c_1.get()
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = _Cell(value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_87)
                                                        value_89 = "Cannot set property " + value_88
                                                        value_90 = value_89 + " of "
                                                        value_91 = local_t2p_l2187_98a3ab2c70_3.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyReceiverLabel_419_a4fe243084(state, value_92)
                                                        value_94 = value_90 + value_93
                                                        value_95 = value_94 + " which has only a getter"
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                return (False,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_84()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l2192_5d1ef80db9_79
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l2187_98a3ab2c70_3.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_102 = local_t2p_l2186_5ac137252b_2.get()
                                            value_103 = _Cell(value_102)
                                            value_104 = _Vector([value_103], 1)
                                            local_t2p_l2193_ac1846a32d_104 = _roots.bind(_Cell(value_104))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_106 = _roots.keep(local_t2p_l2193_ac1846a32d_104)
                                        value_107 = value_106
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_99, value_101, value_108)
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
                                try:
                                    return True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l2190_68946f6079_43
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell("writable")
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                                value_116 = not (value_115)
                                if value_116:
                                    _stmt_stack.append([])
                                    try:
                                        value_117 = local_t2p_l2188_503b36c4b5_4.get()
                                        if value_117:
                                            def value_118():
                                                _stmt_stack.append([])
                                                try:
                                                    value_119 = local_t2p_l2187_98a3ab2c70_3.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell(value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = local_t2p_l2185_58c475bb7c_1.get()
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_120, value_122)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_118()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_124 = local_t2p_l2187_98a3ab2c70_3.get()
                _stmt_stack[-1].append(value_124)
                value_125 = value_124.tag
                value_126 = value_125 != 7
                if value_126:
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
                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_127)
                state._heap.poll()
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                with _roots.heap.scope_context:
                    try:
                        value_129 = local_t2p_l2187_98a3ab2c70_3.get()
                        value_130 = _Cell(value_129)
                        value_131 = local_t2p_l2185_58c475bb7c_1.get()
                        value_132 = _Cell(value_131)
                        value_133 = _Vector([value_130, value_132], 2)
                        local_t2p_l2194_af407fae4f_133 = _roots.bind(_Cell(value_133))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_135 = _roots.keep(local_t2p_l2194_af407fae4f_133)
                    value_136 = value_135
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_128, value_137)
                _stmt_stack[-1].append(value_138)
                local_t2p_l2195_c3c4fc91dd_138 = value_138
                _roots.scopes[-1].append(local_t2p_l2195_c3c4fc91dd_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_140)
                state._heap.poll()
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_141, value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_145)
                _stmt_stack[-1].append(value_146)
                local_t2p_l2196_3c6419624f_146 = value_146
                _roots.scopes[-1].append(local_t2p_l2196_3c6419624f_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = local_t2p_l2195_c3c4fc91dd_138
                value_149 = value_148.tag
                value_150 = value_149 != 0
                if value_150:
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l2195_c3c4fc91dd_138
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("get")
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_152, value_153)
                        value_155 = value_154
                        if not value_154:
                            value_156 = local_t2p_l2195_c3c4fc91dd_138
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell("set")
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_157, value_158)
                            value_155 = value_159
                        value_160 = value_155
                        if not value_155:
                            value_161 = local_t2p_l2195_c3c4fc91dd_138
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell("writable")
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_165)
                            value_167 = not (value_166)
                            value_160 = value_167
                        if value_160:
                            _stmt_stack.append([])
                            try:
                                value_168 = local_t2p_l2188_503b36c4b5_4.get()
                                if value_168:
                                    with _roots.heap.statement_context:
                                        value_169 = _Cell("t2p: strict Proxy receiver descriptor rejection needs its native diagnostic profile")
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_169)
                                        _stmt_stack[-1].append(value_170)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_171 = local_t2p_l2196_3c6419624f_146
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell("writable")
                        _stmt_stack[-1].append(value_173)
                        value_174 = True
                        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_174,))
                        _stmt_stack[-1].append(value_175)
                        state._heap.poll()
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_172, value_173, value_176)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_178 = local_t2p_l2196_3c6419624f_146
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_180)
                        value_181 = True
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_181,))
                        _stmt_stack[-1].append(value_182)
                        state._heap.poll()
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_179, value_180, value_183)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l2196_3c6419624f_146
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("configurable")
                        _stmt_stack[-1].append(value_187)
                        value_188 = True
                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_188,))
                        _stmt_stack[-1].append(value_189)
                        state._heap.poll()
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_186, value_187, value_190)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_192 = local_t2p_l2196_3c6419624f_146
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("value")
                _stmt_stack[-1].append(value_194)
                value_195 = local_t2p_l2186_5ac137252b_2.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_193, value_194, value_196)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_198 = local_t2p_l2188_503b36c4b5_4.get()
                if value_198:
                    _stmt_stack.append([])
                    try:
                        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_199)
                        state._heap.poll()
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = local_t2p_l2187_98a3ab2c70_3.get()
                                value_202 = _Cell(value_201)
                                value_203 = local_t2p_l2185_58c475bb7c_1.get()
                                value_204 = _Cell(value_203)
                                value_205 = local_t2p_l2196_3c6419624f_146
                                value_206 = _Cell(value_205)
                                value_207 = _Vector([value_202, value_204, value_206], 3)
                                local_t2p_l2197_874d0bf6f4_207 = _roots.bind(_Cell(value_207))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_209 = _roots.keep(local_t2p_l2197_874d0bf6f4_207)
                            value_210 = value_209
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectDefineProperty_3345_b6edbecdc0(state, value_200, value_211)
                        _stmt_stack[-1].append(value_212)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_213 = local_t2p_l2187_98a3ab2c70_3.get()
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = local_t2p_l2185_58c475bb7c_1.get()
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = local_t2p_l2196_3c6419624f_146
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_internalDefine_240441____18800007b4(state, value_214, value_216, value_218)
                return value_219
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda = False
def fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda(state, local_t2p_l2235_c0d4f60c97_0, local_t2p_l2236_4678a28fb0_1, local_t2p_l2237_6750f387a5_2):
    "Generated function: fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda"
    global _linked_fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyGet_246927____69d75b4bda = True
    with state._heap.frame(state, (local_t2p_l2235_c0d4f60c97_0, local_t2p_l2236_4678a28fb0_1, local_t2p_l2237_6750f387a5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2235_c0d4f60c97_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("get")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyState_245526____45aaa0bff3(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2238_9b79c57cb6_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l2238_9b79c57cb6_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l2239_37526dad64_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2239_37526dad64_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l2238_9b79c57cb6_7
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                local_t2p_l2240_ef94eb23d6_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2240_ef94eb23d6_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2240_ef94eb23d6_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("get")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_proxyTrap_246006____b37ba48330(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2241_fc2f39dc5b_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2241_fc2f39dc5b_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2241_fc2f39dc5b_20
                value_23 = value_22.tag
                value_24 = value_23 == 0
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2239_37526dad64_11
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l2236_4678a28fb0_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l2237_6750f387a5_2.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsGetPropertyFrom_37718___9d2c244a26(state, value_26, value_28, value_30)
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
                value_32 = local_t2p_l2241_fc2f39dc5b_20
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2240_ef94eb23d6_15
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l2239_37526dad64_11
                        value_37 = _Cell(value_36)
                        value_38 = local_t2p_l2236_4678a28fb0_1.get()
                        value_39 = _Cell(value_38)
                        value_40 = local_t2p_l2237_6750f387a5_2.get()
                        value_41 = _Cell(value_40)
                        value_42 = _Vector([value_37, value_39, value_41], 3)
                        local_t2p_l2242_5801068fa5_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l2242_5801068fa5_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_33, value_35, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l2243_4c84cda429_47 = value_47
                _roots.scopes[-1].append(local_t2p_l2243_4c84cda429_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_49)
                state._heap.poll()
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = local_t2p_l2239_37526dad64_11
                        value_52 = _Cell(value_51)
                        value_53 = local_t2p_l2236_4678a28fb0_1.get()
                        value_54 = _Cell(value_53)
                        value_55 = _Vector([value_52, value_54], 2)
                        local_t2p_l2244_fba5a58686_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l2244_fba5a58686_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_5f1444f6c5(state, value_50, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l2245_ae922251fc_60 = value_60
                _roots.scopes[-1].append(local_t2p_l2245_ae922251fc_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l2245_ae922251fc_60
                value_63 = value_62.tag
                value_64 = value_63 != 0
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l2245_ae922251fc_60
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = _Cell("configurable")
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                    value_72 = not (value_71)
                    value_65 = value_72
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l2245_ae922251fc_60
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("value")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_74, value_75)
                        value_77 = value_76
                        if value_76:
                            value_78 = local_t2p_l2245_ae922251fc_60
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell("writable")
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                            value_84 = not (value_83)
                            value_77 = value_84
                        value_85 = value_77
                        if value_77:
                            value_86 = local_t2p_l2243_4c84cda429_47
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l2245_ae922251fc_60
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell("value")
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_87, value_92)
                            value_94 = not (value_93)
                            value_85 = value_94
                        if value_85:
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l2236_4678a28fb0_1.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_96)
                                value_98 = "'get' on proxy: property '" + value_97
                                value_99 = value_98 + "' is a read-only and non-configurable data property on the proxy target but the proxy did not return its actual value (expected '"
                                value_100 = local_t2p_l2245_ae922251fc_60
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell("value")
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_104)
                                value_106 = value_99 + value_105
                                value_107 = value_106 + "' but got '"
                                value_108 = local_t2p_l2243_4c84cda429_47
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_109)
                                value_111 = value_107 + value_110
                                value_112 = value_111 + "')"
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_113)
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
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l2245_ae922251fc_60
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("get")
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_116, value_117)
                        value_119 = value_118
                        if value_118:
                            value_120 = local_t2p_l2245_ae922251fc_60
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell("get")
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = value_123.tag
                            value_125 = value_124 == 0
                            value_119 = value_125
                        value_126 = value_119
                        if value_119:
                            value_127 = local_t2p_l2243_4c84cda429_47
                            value_128 = value_127.tag
                            value_129 = value_128 != 0
                            value_126 = value_129
                        if value_126:
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l2236_4678a28fb0_1.get()
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsKeyDisplay_116082____6f167ae5f0(state, value_131)
                                value_133 = "'get' on proxy: property '" + value_132
                                value_134 = value_133 + "' is a non-configurable accessor property on the proxy target and does not have a getter function, but the trap did not return 'undefined' (got '"
                                value_135 = local_t2p_l2243_4c84cda429_47
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_136)
                                value_138 = value_134 + value_137
                                value_139 = value_138 + "')"
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_140)
                                _stmt_stack[-1].append(value_141)
                                _roots.operands[0].append(value_141)
                                return value_141
                            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = local_t2p_l2243_4c84cda429_47
                _roots.operands[0].append(value_142)
                return value_142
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

_linked_fn_t2p_rt_core_ts_t2p_top_270628____61a7784139 = False
def fn_t2p_rt_core_ts_t2p_top_270628____61a7784139(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270628____61a7784139"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270628____61a7784139, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270628____61a7784139:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_270628____61a7784139 = True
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
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toString")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_functionToString_265606___42e6f5c07c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_functionToString_265606___42e6f5c07c, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_functionToString_265606___42e6f5c07c), (state, ))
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
                value_14 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca = False
def fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_272303____fecf5283ca = True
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
                value_3 = _Cell("toReversed")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("toReversed")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_229955____1e7c5d2d29), (state, ))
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
                value_14 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac = False
def fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272733____ca576b15ac = True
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
                value_3 = _Cell("indexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_stringIndexOf_166380____01be270338), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2 = False
def fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273053____7030b23fc2 = True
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
                value_3 = _Cell("substring")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_stringSubstring_168449____e365f6715d), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054 = False
def fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273108____1ce71c9054 = True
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
                value_3 = _Cell("substr")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringSubstr_168859____2bf5f3ea94), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704 = False
def fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273257____6b4269b704 = True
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
                value_3 = _Cell("trimEnd")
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

_linked_fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e = False
def fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274419____a141a9987e = True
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
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringToString_172362____7af6470326(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringToString_172362____7af6470326, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringToString_172362____7af6470326), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1 = False
def fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1, unit_4d89f1d7a209, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274784____9bfaa32fa1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e = False
def fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274942____f146718d8e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsStringGlobal_192863____2ae8d02ebe(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96 = False
def fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96(state, local_t2p_l2434_8b4f865e85_0):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayIteratorSource_27600_9acfc66f96 = True
    with state._heap.frame(state, (local_t2p_l2434_8b4f865e85_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2434_8b4f865e85_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_3)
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
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2434_8b4f865e85_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 7
                if value_7:
                    try:
                        value_8 = local_t2p_l2434_8b4f865e85_0.get()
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
                value_9 = local_t2p_l2434_8b4f865e85_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 == 6
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            try:
                                value_14 = local_t2p_l2434_8b4f865e85_0.get()
                                value_15 = _Cell(value_14)
                                value_16 = _Vector([value_15], 1)
                                local_t2p_l2435_e2d637ac33_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l2435_e2d637ac33_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectCall_358564____5db5fc87aa(state, value_13, value_20)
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
                value_22 = _Cell("t2p: generic array iterator primitive boxing needs its source object protocol")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_22)
                _stmt_stack[-1].append(value_23)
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

_linked_fn_t2p_rt_core_ts_builtinNext_277215____beb146845e = False
def fn_t2p_rt_core_ts_builtinNext_277215____beb146845e(state, local_t2p_l2446_64ab0a8afa_0, local_t2p_l2447_a7ea26a893_1):
    "Generated function: fn_t2p_rt_core_ts_builtinNext_277215____beb146845e"
    global _linked_fn_t2p_rt_core_ts_builtinNext_277215____beb146845e, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_builtinNext_277215____beb146845e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_builtinNext_277215____beb146845e = True
    with state._heap.frame(state, (local_t2p_l2446_64ab0a8afa_0, local_t2p_l2447_a7ea26a893_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2446_64ab0a8afa_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2447_a7ea26a893_1.get()
                        value_7 = value_6 + " Iterator.prototype.next called on incompatible receiver"
                        value_8 = "Method " + value_7
                        value_9 = _Cell(value_8)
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
                value_11 = local_t2p_l2446_64ab0a8afa_0.get()
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = _storage._copy_1ace6f09ebc9cd(value_14, False)
                local_t2p_l2448_150f760444_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2448_150f760444_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2448_150f760444_15
                value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                value_19 = value_18 != 27
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2447_a7ea26a893_1.get()
                        value_21 = value_20 + " Iterator.prototype.next called on incompatible receiver"
                        value_22 = "Method " + value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l2448_150f760444_15
                if value_25.tag != 27:
                    raise PortableFault(1, None)
                value_26 = value_25.cells[0].get()
                local_t2p_l2449_b8a9244297_26 = _roots.bind(_Cell(value_26))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = local_t2p_l2449_b8a9244297_26.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                local_t2p_l2450_94a4688321_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = local_t2p_l2450_94a4688321_30
                value_33 = value_32 == "array-values"
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l2450_94a4688321_30
                    value_36 = value_35 == "array-keys"
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l2450_94a4688321_30
                    value_39 = value_38 == "array-entries"
                    value_37 = value_39
                local_t2p_l2451_e67bed8ef2_39 = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l2450_94a4688321_30
                value_42 = value_41 == "map-values"
                value_43 = value_42
                if not value_42:
                    value_44 = local_t2p_l2450_94a4688321_30
                    value_45 = value_44 == "map-keys"
                    value_43 = value_45
                value_46 = value_43
                if not value_43:
                    value_47 = local_t2p_l2450_94a4688321_30
                    value_48 = value_47 == "map-entries"
                    value_46 = value_48
                local_t2p_l2452_101c308f0b_48 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_50 = local_t2p_l2450_94a4688321_30
                value_51 = value_50 == "set-values"
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l2450_94a4688321_30
                    value_54 = value_53 == "set-entries"
                    value_52 = value_54
                local_t2p_l2453_b3eef3dbe4_54 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l2447_a7ea26a893_1.get()
                value_57 = value_56 == "Array"
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l2451_e67bed8ef2_39
                    value_60 = not (value_59)
                    value_58 = value_60
                value_61 = value_58
                if not value_58:
                    value_62 = local_t2p_l2447_a7ea26a893_1.get()
                    value_63 = value_62 == "Map"
                    value_64 = value_63
                    if value_63:
                        value_65 = local_t2p_l2452_101c308f0b_48
                        value_66 = not (value_65)
                        value_64 = value_66
                    value_61 = value_64
                value_67 = value_61
                if not value_61:
                    value_68 = local_t2p_l2447_a7ea26a893_1.get()
                    value_69 = value_68 == "Set"
                    value_70 = value_69
                    if value_69:
                        value_71 = local_t2p_l2453_b3eef3dbe4_54
                        value_72 = not (value_71)
                        value_70 = value_72
                    value_67 = value_70
                value_73 = value_67
                if not value_67:
                    value_74 = local_t2p_l2447_a7ea26a893_1.get()
                    value_75 = value_74 == "String"
                    value_76 = value_75
                    if value_75:
                        value_77 = local_t2p_l2450_94a4688321_30
                        value_78 = value_77 != "string"
                        value_76 = value_78
                    value_73 = value_76
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l2447_a7ea26a893_1.get()
                        value_80 = value_79 + " Iterator.prototype.next called on incompatible receiver"
                        value_81 = "Method " + value_80
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        _roots.operands[0].append(value_83)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l2449_b8a9244297_26.get()
                _stmt_stack[-1].append(value_84)
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                _stmt_stack[-1].append(value_85)
                value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l2451_e67bed8ef2_39
                    value_89 = not (value_88)
                    value_87 = value_89
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_90)
                        state._heap.poll()
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(True)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_91, value_92)
                        _stmt_stack[-1].append(value_93)
                        _roots.operands[0].append(value_93)
                        return value_93
                    except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l2451_e67bed8ef2_39
                if value_94:
                    try:
                        value_95 = local_t2p_l2449_b8a9244297_26.get()
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        local_t2p_l2454_9eb3b13c12_97 = value_97
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l2449_b8a9244297_26.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("length")
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_105)
                        local_t2p_l2455_fb9c441385_106 = value_106
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l2454_9eb3b13c12_97
                        value_109 = local_t2p_l2455_fb9c441385_106
                        value_110 = value_108 < value_109
                        value_111 = value_110
                        if value_110:
                            value_112 = local_t2p_l2454_9eb3b13c12_97
                            value_113 = value_112 < 9007199254740991.0
                            value_111 = value_113
                        if value_111:
                            with _roots.heap.scope_context:
                                try:
                                    value_114 = None
                                    try:
                                        value_116 = local_t2p_l2449_b8a9244297_26.get()
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.get()
                                        value_115 = value_117
                                    except PortableFault as value_118:
                                        value_114 = value_118
                                        value_115 = None
                                    value_119 = local_t2p_l2454_9eb3b13c12_97
                                    value_120 = value_119 + 1.0
                                    if value_114 is not None:
                                        raise value_114
                                    value_115._cell(1).value = value_120
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_121 = None
                                    try:
                                        value_123 = local_t2p_l2449_b8a9244297_26.get()
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        value_122 = value_124
                                    except PortableFault as value_125:
                                        value_121 = value_125
                                        value_122 = None
                                    if value_121 is not None:
                                        raise value_121
                                    value_122._cell(3).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l2450_94a4688321_30
                                    value_127 = value_126 == "array-keys"
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l2450_94a4688321_30, local_t2p_l2451_e67bed8ef2_39, local_t2p_l2452_101c308f0b_48, local_t2p_l2453_b3eef3dbe4_54, local_t2p_l2454_9eb3b13c12_97, local_t2p_l2455_fb9c441385_106
                                            _stmt_stack.append([])
                                            try:
                                                value_129 = local_t2p_l2454_9eb3b13c12_97
                                                value_130 = value_129
                                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_130,))
                                                _stmt_stack[-1].append(value_131)
                                                state._heap.poll()
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = _Cell(False)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_132, value_133)
                                                _stmt_stack[-1].append(value_134)
                                                _roots.operands[0].append(value_134)
                                                return (value_134,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_128()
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
                                    value_135 = local_t2p_l2449_b8a9244297_26.get()
                                    _stmt_stack[-1].append(value_135)
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_139 = local_t2p_l2454_9eb3b13c12_97
                                            local_t2p_l2456_4cc45a7726_139 = value_139
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_141 = local_t2p_l2456_4cc45a7726_139
                                        value_142 = value_141 == 0.0
                                        if value_142:
                                            value_143 = "0"
                                        else:
                                            value_144 = local_t2p_l2456_4cc45a7726_139
                                            value_145 = _roots.keep(_t2p_float_text(value_144, 64, "Decimal"))
                                            value_143 = value_145
                                        value_146 = _roots.keep(value_143)
                                    value_147 = "" + value_146
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    local_t2p_l2457_9f6f6f6ea3_149 = _roots.bind(_Cell(value_149))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l2450_94a4688321_30
                                    value_152 = value_151 == "array-entries"
                                    if value_152:
                                        def value_154():
                                            nonlocal local_t2p_l2450_94a4688321_30, local_t2p_l2451_e67bed8ef2_39, local_t2p_l2452_101c308f0b_48, local_t2p_l2453_b3eef3dbe4_54, local_t2p_l2454_9eb3b13c12_97, local_t2p_l2455_fb9c441385_106
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_155 = local_t2p_l2454_9eb3b13c12_97
                                                    value_156 = value_155
                                                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
                                                    _stmt_stack[-1].append(value_157)
                                                    state._heap.poll()
                                                    value_158 = _Cell(value_157)
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = local_t2p_l2457_9f6f6f6ea3_149.get()
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = _Cell(value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = _roots.keep(_Vector([value_158, value_160], 2))
                                                    local_t2p_l2458_3038aeeae7_161 = _roots.bind(_Cell(value_161))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_163 = _roots.keep(local_t2p_l2458_3038aeeae7_161)
                                                value_164 = value_163
                                            return value_164
                                        value_165 = _roots.keep(value_154())
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_153 = value_167
                                    else:
                                        value_168 = local_t2p_l2457_9f6f6f6ea3_149.get()
                                        _stmt_stack[-1].append(value_168)
                                        value_153 = value_168
                                    value_169 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(False)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_169, value_170)
                                    _stmt_stack[-1].append(value_171)
                                    _roots.operands[0].append(value_171)
                                    return value_171
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_172 = None
                        try:
                            value_174 = local_t2p_l2449_b8a9244297_26.get()
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174.get()
                            value_173 = value_175
                        except PortableFault as value_176:
                            value_172 = value_176
                            value_173 = None
                        if value_172 is not None:
                            raise value_172
                        value_173._cell(1).value = 9007199254740991.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_177 = local_t2p_l2449_b8a9244297_26.get()
                        _stmt_stack[-1].append(value_177)
                        if value_177 is None:
                            raise PortableFault(1, None)
                        value_178 = value_177.get()
                        _stmt_stack[-1].append(value_178)
                        value_179 = (value_178._fields[0].get() if value_178._addressed & (1 << 0) else value_178._fields[0])
                        _stmt_stack[-1].append(value_179)
                        value_180 = value_179.tag
                        value_181 = value_180 == 5
                        if value_181:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_182 = local_t2p_l2449_b8a9244297_26.get()
                                    _stmt_stack[-1].append(value_182)
                                    if value_182 is None:
                                        raise PortableFault(1, None)
                                    value_183 = value_182.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                                    _stmt_stack[-1].append(value_184)
                                    if value_184.tag != 5:
                                        raise PortableFault(1, None)
                                    value_185 = value_184._read(0)
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_de618a50001c.fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    local_t2p_l2459_fbdadc2596_187 = _roots.bind(_Cell(value_187))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_189 = local_t2p_l2449_b8a9244297_26.get()
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    value_191 = (value_190._fields[1].get() if value_190._addressed & (1 << 1) else value_190._fields[1])
                                    local_t2p_l2460_906edaa89e_191 = value_191
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_193 = local_t2p_l2460_906edaa89e_191
                                    value_194 = local_t2p_l2459_fbdadc2596_187.get()
                                    _stmt_stack[-1].append(value_194)
                                    if value_194 is None:
                                        raise PortableFault(1, None)
                                    value_195 = value_194.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = len(value_195.cells)
                                    value_197 = int(value_196) & ((1 << 64) - 1)
                                    value_198 = float(value_197)
                                    value_199 = value_193 < value_198
                                    if value_199:
                                        def value_200():
                                            nonlocal local_t2p_l2450_94a4688321_30, local_t2p_l2451_e67bed8ef2_39, local_t2p_l2452_101c308f0b_48, local_t2p_l2453_b3eef3dbe4_54, local_t2p_l2460_906edaa89e_191
                                            with _roots.heap.statement_context:
                                                value_201 = local_t2p_l2459_fbdadc2596_187.get()
                                                _stmt_stack[-1].append(value_201)
                                                if value_201 is None:
                                                    raise PortableFault(1, None)
                                                value_202 = value_201.get()
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = local_t2p_l2460_906edaa89e_191
                                                value_204 = value_203
                                                if math.isnan(value_204):
                                                    value_204 = 0
                                                elif math.isinf(value_204):
                                                    value_204 = ((1 << 64) - 1) if value_204 > 0 else 0
                                                else:
                                                    value_204 = int(value_204)
                                                value_205 = int(value_204) & ((1 << 64) - 1)
                                                if value_205 < 0 or value_205 >= len(value_202.cells):
                                                    raise PortableFault(1, None)
                                                value_206 = value_202.cells[value_205].get()
                                                value_207 = value_206 >= 55296.0
                                                value_208 = value_207
                                                if value_207:
                                                    value_209 = local_t2p_l2459_fbdadc2596_187.get()
                                                    _stmt_stack[-1].append(value_209)
                                                    if value_209 is None:
                                                        raise PortableFault(1, None)
                                                    value_210 = value_209.get()
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = local_t2p_l2460_906edaa89e_191
                                                    value_212 = value_211
                                                    if math.isnan(value_212):
                                                        value_212 = 0
                                                    elif math.isinf(value_212):
                                                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                                    else:
                                                        value_212 = int(value_212)
                                                    value_213 = int(value_212) & ((1 << 64) - 1)
                                                    if value_213 < 0 or value_213 >= len(value_210.cells):
                                                        raise PortableFault(1, None)
                                                    value_214 = value_210.cells[value_213].get()
                                                    value_215 = value_214 <= 56319.0
                                                    value_208 = value_215
                                                value_216 = value_208
                                                if value_208:
                                                    value_217 = local_t2p_l2459_fbdadc2596_187.get()
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = local_t2p_l2460_906edaa89e_191
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = local_t2p_l2459_fbdadc2596_187.get()
                                                    _stmt_stack[-1].append(value_221)
                                                    if value_221 is None:
                                                        raise PortableFault(1, None)
                                                    value_222 = value_221.get()
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = len(value_222.cells)
                                                    value_224 = int(value_223) & ((1 << 64) - 1)
                                                    value_225 = float(value_224)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_unpaired_159352____8ecc8bc5c0(state, value_218, value_220, value_226)
                                                    value_228 = not (value_227)
                                                    value_216 = value_228
                                                local_t2p_l2461_abb745b547_228 = value_216
                                            with _roots.heap.statement_context:
                                                value_230 = None
                                                try:
                                                    value_232 = local_t2p_l2449_b8a9244297_26.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    if value_232 is None:
                                                        raise PortableFault(1, None)
                                                    value_233 = value_232.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_231 = value_233
                                                except PortableFault as value_234:
                                                    value_230 = value_234
                                                    value_231 = None
                                                value_235 = local_t2p_l2449_b8a9244297_26.get()
                                                _stmt_stack[-1].append(value_235)
                                                if value_235 is None:
                                                    raise PortableFault(1, None)
                                                value_236 = value_235.get()
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
                                                value_238 = local_t2p_l2461_abb745b547_228
                                                if value_238:
                                                    value_239 = 2.0
                                                else:
                                                    value_239 = 1.0
                                                value_240 = value_237 + value_239
                                                if value_230 is not None:
                                                    raise value_230
                                                value_231._cell(1).value = value_240
                                            _stmt_stack.append([])
                                            try:
                                                value_241 = local_t2p_l2459_fbdadc2596_187.get()
                                                _stmt_stack[-1].append(value_241)
                                                value_242 = _Cell(value_241)
                                                _stmt_stack[-1].append(value_242)
                                                value_243 = local_t2p_l2460_906edaa89e_191
                                                value_244 = _Cell(value_243)
                                                _stmt_stack[-1].append(value_244)
                                                value_245 = local_t2p_l2449_b8a9244297_26.get()
                                                _stmt_stack[-1].append(value_245)
                                                if value_245 is None:
                                                    raise PortableFault(1, None)
                                                value_246 = value_245.get()
                                                _stmt_stack[-1].append(value_246)
                                                value_247 = (value_246._fields[1].get() if value_246._addressed & (1 << 1) else value_246._fields[1])
                                                value_248 = _Cell(value_247)
                                                _stmt_stack[-1].append(value_248)
                                                value_249 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_242, value_244, value_248)
                                                _stmt_stack[-1].append(value_249)
                                                value_250 = _Cell(value_249)
                                                _stmt_stack[-1].append(value_250)
                                                value_251 = _Cell(False)
                                                _stmt_stack[-1].append(value_251)
                                                value_252 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_250, value_251)
                                                _stmt_stack[-1].append(value_252)
                                                _roots.operands[0].append(value_252)
                                                return (value_252,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_200()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        else:
                            with _roots.heap.statement_context:
                                value_253 = local_t2p_l2449_b8a9244297_26.get()
                                _stmt_stack[-1].append(value_253)
                                if value_253 is None:
                                    raise PortableFault(1, None)
                                value_254 = value_253.get()
                                _stmt_stack[-1].append(value_254)
                                value_255 = (value_254._fields[0].get() if value_254._addressed & (1 << 0) else value_254._fields[0])
                                _stmt_stack[-1].append(value_255)
                                value_256 = value_255.tag
                                value_257 = value_256 == 4
                                if value_257:
                                    with _roots.heap.statement_context:
                                        value_258 = local_t2p_l2449_b8a9244297_26.get()
                                        _stmt_stack[-1].append(value_258)
                                        if value_258 is None:
                                            raise PortableFault(1, None)
                                        value_259 = value_258.get()
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = (value_259._fields[1].get() if value_259._addressed & (1 << 1) else value_259._fields[1])
                                        value_261 = local_t2p_l2449_b8a9244297_26.get()
                                        _stmt_stack[-1].append(value_261)
                                        if value_261 is None:
                                            raise PortableFault(1, None)
                                        value_262 = value_261.get()
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = (value_262._fields[0].get() if value_262._addressed & (1 << 0) else value_262._fields[0])
                                        _stmt_stack[-1].append(value_263)
                                        if value_263.tag != 4:
                                            raise PortableFault(1, None)
                                        value_264 = value_263._read(0)
                                        value_265 = len(value_264)
                                        value_266 = int(value_265) & ((1 << 64) - 1)
                                        value_267 = float(value_266)
                                        value_268 = value_260 < value_267
                                        if value_268:
                                            def value_269():
                                                nonlocal local_t2p_l2450_94a4688321_30, local_t2p_l2451_e67bed8ef2_39, local_t2p_l2452_101c308f0b_48, local_t2p_l2453_b3eef3dbe4_54
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_270 = local_t2p_l2449_b8a9244297_26.get()
                                                        _stmt_stack[-1].append(value_270)
                                                        if value_270 is None:
                                                            raise PortableFault(1, None)
                                                        value_271 = value_270.get()
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = (value_271._fields[0].get() if value_271._addressed & (1 << 0) else value_271._fields[0])
                                                        _stmt_stack[-1].append(value_272)
                                                        if value_272.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_273 = value_272._read(0)
                                                        value_274 = local_t2p_l2449_b8a9244297_26.get()
                                                        _stmt_stack[-1].append(value_274)
                                                        if value_274 is None:
                                                            raise PortableFault(1, None)
                                                        value_275 = value_274.get()
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = (value_275._fields[1].get() if value_275._addressed & (1 << 1) else value_275._fields[1])
                                                        value_277 = value_276
                                                        if math.isnan(value_277):
                                                            value_277 = 0
                                                        elif math.isinf(value_277):
                                                            value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                                                        else:
                                                            value_277 = int(value_277)
                                                        value_278 = int(value_277) & ((1 << 64) - 1)
                                                        if value_278 < 0 or value_278 >= len(value_273):
                                                            raise PortableFault(1, None)
                                                        value_279 = _roots.keep(value_273[value_278])
                                                        value_280 = value_279
                                                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                                        _stmt_stack[-1].append(value_281)
                                                        state._heap.poll()
                                                        local_t2p_l2462_b2c53a0912_281 = value_281
                                                        _roots.scopes[-1].append(local_t2p_l2462_b2c53a0912_281)
                                                    try:
                                                        value_283 = None
                                                        try:
                                                            value_285 = local_t2p_l2449_b8a9244297_26.get()
                                                            if value_285 is None:
                                                                raise PortableFault(1, None)
                                                            value_286 = value_285.get()
                                                            value_284 = value_286
                                                        except PortableFault as value_287:
                                                            value_283 = value_287
                                                            value_284 = None
                                                        value_288 = local_t2p_l2449_b8a9244297_26.get()
                                                        if value_288 is None:
                                                            raise PortableFault(1, None)
                                                        value_289 = value_288.get()
                                                        value_290 = (value_289._fields[1].get() if value_289._addressed & (1 << 1) else value_289._fields[1])
                                                        value_291 = value_290 + 1.0
                                                        if value_283 is not None:
                                                            raise value_283
                                                        value_284._cell(1).value = value_291
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_292 = local_t2p_l2462_b2c53a0912_281
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = _Cell(False)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_293, value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        _roots.operands[0].append(value_295)
                                                        return (value_295,)
                                            _forwarded = value_269()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                else:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_296 = local_t2p_l2449_b8a9244297_26.get()
                                            _stmt_stack[-1].append(value_296)
                                            if value_296 is None:
                                                raise PortableFault(1, None)
                                            value_297 = value_296.get()
                                            _stmt_stack[-1].append(value_297)
                                            value_298 = (value_297._fields[0].get() if value_297._addressed & (1 << 0) else value_297._fields[0])
                                            _stmt_stack[-1].append(value_298)
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setData_287068____6088e13b22(state, value_299)
                                            _stmt_stack[-1].append(value_300)
                                            local_t2p_l2463_2848b3f9ca_300 = _roots.bind(_Cell(value_300))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_302 = local_t2p_l2449_b8a9244297_26.get()
                                                    if value_302 is None:
                                                        raise PortableFault(1, None)
                                                    value_303 = value_302.get()
                                                    value_304 = (value_303._fields[1].get() if value_303._addressed & (1 << 1) else value_303._fields[1])
                                                    value_305 = local_t2p_l2463_2848b3f9ca_300.get()
                                                    if value_305 is None:
                                                        raise PortableFault(1, None)
                                                    value_306 = value_305.get()
                                                    value_307 = (value_306._fields[0].get() if value_306._addressed & (1 << 0) else value_306._fields[0])
                                                    if value_307 is None:
                                                        raise PortableFault(1, None)
                                                    value_308 = value_307.get()
                                                    value_309 = len(value_308.cells)
                                                    value_310 = int(value_309) & ((1 << 64) - 1)
                                                    value_311 = float(value_310)
                                                    value_312 = value_304 < value_311
                                                    value_313 = value_312
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_313:
                                                    break
                                                try:
                                                    def value_314():
                                                        nonlocal local_t2p_l2450_94a4688321_30, local_t2p_l2451_e67bed8ef2_39, local_t2p_l2452_101c308f0b_48, local_t2p_l2453_b3eef3dbe4_54
                                                        try:
                                                            value_315 = local_t2p_l2449_b8a9244297_26.get()
                                                            if value_315 is None:
                                                                raise PortableFault(1, None)
                                                            value_316 = value_315.get()
                                                            value_317 = (value_316._fields[1].get() if value_316._addressed & (1 << 1) else value_316._fields[1])
                                                            local_t2p_l2464_84c289acfe_317 = value_317
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_319 = None
                                                            try:
                                                                value_321 = local_t2p_l2449_b8a9244297_26.get()
                                                                if value_321 is None:
                                                                    raise PortableFault(1, None)
                                                                value_322 = value_321.get()
                                                                value_320 = value_322
                                                            except PortableFault as value_323:
                                                                value_319 = value_323
                                                                value_320 = None
                                                            value_324 = local_t2p_l2449_b8a9244297_26.get()
                                                            if value_324 is None:
                                                                raise PortableFault(1, None)
                                                            value_325 = value_324.get()
                                                            value_326 = (value_325._fields[1].get() if value_325._addressed & (1 << 1) else value_325._fields[1])
                                                            value_327 = value_326 + 1.0
                                                            if value_319 is not None:
                                                                raise value_319
                                                            value_320._cell(1).value = value_327
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_328 = local_t2p_l2463_2848b3f9ca_300.get()
                                                            _stmt_stack[-1].append(value_328)
                                                            if value_328 is None:
                                                                raise PortableFault(1, None)
                                                            value_329 = value_328.get()
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = (value_329._fields[2].get() if value_329._addressed & (1 << 2) else value_329._fields[2])
                                                            _stmt_stack[-1].append(value_330)
                                                            if value_330 is None:
                                                                raise PortableFault(1, None)
                                                            value_331 = value_330.get()
                                                            _stmt_stack[-1].append(value_331)
                                                            value_332 = local_t2p_l2464_84c289acfe_317
                                                            value_333 = value_332
                                                            if math.isnan(value_333):
                                                                value_333 = 0
                                                            elif math.isinf(value_333):
                                                                value_333 = ((1 << 64) - 1) if value_333 > 0 else 0
                                                            else:
                                                                value_333 = int(value_333)
                                                            value_334 = int(value_333) & ((1 << 64) - 1)
                                                            if value_334 < 0 or value_334 >= len(value_331.cells):
                                                                raise PortableFault(1, None)
                                                            value_335 = value_331.cells[value_334].get()
                                                            if value_335:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_336 = local_t2p_l2463_2848b3f9ca_300.get()
                                                                        if value_336 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_337 = value_336.get()
                                                                        value_338 = (value_337._fields[0].get() if value_337._addressed & (1 << 0) else value_337._fields[0])
                                                                        if value_338 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_339 = value_338.get()
                                                                        value_340 = local_t2p_l2464_84c289acfe_317
                                                                        value_341 = value_340
                                                                        if math.isnan(value_341):
                                                                            value_341 = 0
                                                                        elif math.isinf(value_341):
                                                                            value_341 = ((1 << 64) - 1) if value_341 > 0 else 0
                                                                        else:
                                                                            value_341 = int(value_341)
                                                                        value_342 = int(value_341) & ((1 << 64) - 1)
                                                                        if value_342 < 0 or value_342 >= len(value_339.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_343 = value_339.cells[value_342].get()
                                                                        local_t2p_l2465_780bb27ad6_343 = value_343
                                                                        _roots.scopes[-1].append(local_t2p_l2465_780bb27ad6_343)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        value_345 = local_t2p_l2463_2848b3f9ca_300.get()
                                                                        if value_345 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_346 = value_345.get()
                                                                        value_347 = (value_346._fields[1].get() if value_346._addressed & (1 << 1) else value_346._fields[1])
                                                                        if value_347 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_348 = value_347.get()
                                                                        value_349 = local_t2p_l2464_84c289acfe_317
                                                                        value_350 = value_349
                                                                        if math.isnan(value_350):
                                                                            value_350 = 0
                                                                        elif math.isinf(value_350):
                                                                            value_350 = ((1 << 64) - 1) if value_350 > 0 else 0
                                                                        else:
                                                                            value_350 = int(value_350)
                                                                        value_351 = int(value_350) & ((1 << 64) - 1)
                                                                        if value_351 < 0 or value_351 >= len(value_348.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_352 = value_348.cells[value_351].get()
                                                                        local_t2p_l2466_3e6af022c2_352 = value_352
                                                                        _roots.scopes[-1].append(local_t2p_l2466_3e6af022c2_352)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_354 = local_t2p_l2450_94a4688321_30
                                                                        value_355 = value_354 == "map-entries"
                                                                        if value_355:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_356 = local_t2p_l2465_780bb27ad6_343
                                                                                        value_357 = _Cell(value_356)
                                                                                        value_358 = local_t2p_l2466_3e6af022c2_352
                                                                                        value_359 = _Cell(value_358)
                                                                                        value_360 = _Vector([value_357, value_359], 2)
                                                                                        local_t2p_l2467_37015ba4b4_360 = _roots.bind(_Cell(value_360))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_362 = _roots.keep(local_t2p_l2467_37015ba4b4_360)
                                                                                    value_363 = value_362
                                                                                value_364 = _Cell(value_363)
                                                                                _stmt_stack[-1].append(value_364)
                                                                                value_365 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_364)
                                                                                _stmt_stack[-1].append(value_365)
                                                                                value_366 = _Cell(value_365)
                                                                                _stmt_stack[-1].append(value_366)
                                                                                value_367 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_367)
                                                                                value_368 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_366, value_367)
                                                                                _stmt_stack[-1].append(value_368)
                                                                                _roots.operands[0].append(value_368)
                                                                                return (value_368,)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_369 = local_t2p_l2450_94a4688321_30
                                                                        value_370 = value_369 == "set-entries"
                                                                        if value_370:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_371 = local_t2p_l2465_780bb27ad6_343
                                                                                        value_372 = _Cell(value_371)
                                                                                        value_373 = local_t2p_l2465_780bb27ad6_343
                                                                                        value_374 = _Cell(value_373)
                                                                                        value_375 = _Vector([value_372, value_374], 2)
                                                                                        local_t2p_l2468_49bea95f7b_375 = _roots.bind(_Cell(value_375))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_377 = _roots.keep(local_t2p_l2468_49bea95f7b_375)
                                                                                    value_378 = value_377
                                                                                value_379 = _Cell(value_378)
                                                                                _stmt_stack[-1].append(value_379)
                                                                                value_380 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_379)
                                                                                _stmt_stack[-1].append(value_380)
                                                                                value_381 = _Cell(value_380)
                                                                                _stmt_stack[-1].append(value_381)
                                                                                value_382 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_382)
                                                                                value_383 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_381, value_382)
                                                                                _stmt_stack[-1].append(value_383)
                                                                                _roots.operands[0].append(value_383)
                                                                                return (value_383,)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_384 = local_t2p_l2450_94a4688321_30
                                                                        value_385 = value_384 == "map-values"
                                                                        if value_385:
                                                                            value_387 = local_t2p_l2466_3e6af022c2_352
                                                                            value_386 = value_387
                                                                        else:
                                                                            value_388 = local_t2p_l2465_780bb27ad6_343
                                                                            value_386 = value_388
                                                                        value_389 = _Cell(value_386)
                                                                        _stmt_stack[-1].append(value_389)
                                                                        value_390 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_390)
                                                                        value_391 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_389, value_390)
                                                                        _stmt_stack[-1].append(value_391)
                                                                        _roots.operands[0].append(value_391)
                                                                        return (value_391,)
                                                            else:
                                                                pass
                                                    _forwarded = value_314()
                                                    if _forwarded is not None:
                                                        return _forwarded[0]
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
            try:
                value_392 = None
                try:
                    value_394 = local_t2p_l2449_b8a9244297_26.get()
                    if value_394 is None:
                        raise PortableFault(1, None)
                    value_395 = value_394.get()
                    value_393 = value_395
                except PortableFault as value_396:
                    value_392 = value_396
                    value_393 = None
                if value_392 is not None:
                    raise value_392
                value_393._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_397)
                state._heap.poll()
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell(True)
                _stmt_stack[-1].append(value_399)
                value_400 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResult_275813____002f85a134(state, value_398, value_399)
                _stmt_stack[-1].append(value_400)
                _roots.operands[0].append(value_400)
                return value_400
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e = False
def fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e"
    global _linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_installSymbolProtocols_28_4fed4a6b0e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("propertyIsEnumerable")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("propertyIsEnumerable")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_objectPropertyIsEnumerabl_1c8caa9b71), (state, ))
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
                value_14 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("values")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_17()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayValues_276308____e270a930ee), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2477_e40d9d8c69_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2477_e40d9d8c69_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("values")
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2477_e40d9d8c69_20
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_23, value_24, value_26, value_27, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("keys")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("keys")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                def value_36():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_36()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_arrayKeys_276466____7fb39811bf), (state, ))
                value_37 = _roots.keep(value_36())
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_34, value_35, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_32, value_33, value_40, value_41, value_42, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("entries")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("entries")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(0.0)
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_50()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayEntries_276620____abde89f43a), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_46, value_47, value_54, value_55, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("iterator")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2477_e40d9d8c69_20
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_60, value_63, value_65, value_66, value_67, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("iterator")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(0.0)
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringIterator_276780____0555043631(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_77()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringIterator_276780____0555043631, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_stringIterator_276780____0555043631), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_71, value_74, value_81, value_82, value_83, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("iterator")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(0.0)
                _stmt_stack[-1].append(value_92)
                def value_93():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_iteratorSelf_275497____fa117605ec(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_93()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_iteratorSelf_275497____fa117605ec, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_iteratorSelf_275497____fa117605ec), (state, ))
                value_94 = _roots.keep(value_93())
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_91, value_92, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(False)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(True)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_87, value_90, value_97, value_98, value_99, value_100)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("hasInstance")
                _stmt_stack[-1].append(value_104)
                value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("[Symbol.hasInstance]")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(1.0)
                _stmt_stack[-1].append(value_108)
                def value_109():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_109()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_functionHasInstance_10096_c7d3031f29), (state, ))
                value_110 = _roots.keep(value_109())
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_107, value_108, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(False)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(False)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(False)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_103, value_106, value_113, value_114, value_115, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("next")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("next")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(0.0)
                _stmt_stack[-1].append(value_122)
                def value_123():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_123()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIteratorNext_280249__b881920b43), (state, ))
                value_124 = _roots.keep(value_123())
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_121, value_122, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(False)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(True)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(True)
                _stmt_stack[-1].append(value_130)
                value_131 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_119, value_120, value_127, value_128, value_129, value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_132 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("next")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("next")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(0.0)
                _stmt_stack[-1].append(value_136)
                def value_137():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_137()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringIteratorNext_280355_6bdd896d4f), (state, ))
                value_138 = _roots.keep(value_137())
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_135, value_136, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(False)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(True)
                _stmt_stack[-1].append(value_144)
                value_145 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_133, value_134, value_141, value_142, value_143, value_144)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("next")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("next")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(0.0)
                _stmt_stack[-1].append(value_150)
                def value_151():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_151()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mapIteratorNext_280463____e23c92788f), (state, ))
                value_152 = _roots.keep(value_151())
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_149, value_150, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(False)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(True)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(True)
                _stmt_stack[-1].append(value_158)
                value_159 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_147, value_148, value_155, value_156, value_157, value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("next")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("next")
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(0.0)
                _stmt_stack[-1].append(value_164)
                def value_165():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_165()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setIteratorNext_280565____50f7eee9d2), (state, ))
                value_166 = _roots.keep(value_165())
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_163, value_164, value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(False)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(True)
                _stmt_stack[-1].append(value_172)
                value_173 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_161, value_162, value_169, value_170, value_171, value_172)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_174 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_9cd92fac71.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("ArrayIterator.prototype")
                _stmt_stack[-1].append(value_176)
                value_177 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_175, value_176)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("StringIterator.prototype")
                _stmt_stack[-1].append(value_180)
                value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_179, value_180)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_182 = state.global_t2p_rt_core_ts_mapIteratorPrototype_2752_7ee16af5d3.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("MapIterator.prototype")
                _stmt_stack[-1].append(value_184)
                value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_183, value_184)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_186 = state.global_t2p_rt_core_ts_setIteratorPrototype_2753_d016cf415f.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell("SetIterator.prototype")
                _stmt_stack[-1].append(value_188)
                value_189 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_187, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = state.global_t2p_rt_core_ts_iteratorPrototype_66758___a5fcd53b4b.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("Iterator.prototype")
                _stmt_stack[-1].append(value_192)
                value_193 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_191, value_192)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_194 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_f51472aedd.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("AsyncFunction.prototype")
                _stmt_stack[-1].append(value_196)
                value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_195, value_196)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d = False
def fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d(state, local_t2p_l2545_8807af011f_0, local_t2p_l2546_dce6c42f17_1):
    "Generated function: fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d"
    global _linked_fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakRefDeref_293005____78ef3c400d = True
    with state._heap.frame(state, (local_t2p_l2545_8807af011f_0, local_t2p_l2546_dce6c42f17_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2545_8807af011f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_core_ts_weakRefTargets_292484____450381fb95.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l2545_8807af011f_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("WeakRef")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("deref")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l2545_8807af011f_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNativeReceiverError_291_6c54f1b772(state, value_12, value_13, value_15)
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
                value_17 = state.global_t2p_rt_core_ts_weakRefTargets_292484____450381fb95.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2545_8807af011f_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                state._heap.poll()
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                value_21 = _roots.keep(value_17.entries.get(id(value_19)))
                if value_21 is None:
                    value_22 = value_20
                else:
                    value_22 = value_21[1]
                value_23 = _roots.keep(value_22)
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

_linked_fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a = False
def fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a(state, local_t2p_l2698_3ee82b5c41_0, local_t2p_l2699_dcd247604c_1):
    "Generated function: fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a"
    global _linked_fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a, unit_3d0c4d3b503e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a = True
    with state._heap.frame(state, (local_t2p_l2698_3ee82b5c41_0, local_t2p_l2699_dcd247604c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2699_dcd247604c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2700_963f2ce52c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2700_963f2ce52c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2698_3ee82b5c41_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("add")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_setOwnData_302958____a1add9953a(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2700_963f2ce52c_6
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2700_963f2ce52c_6
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb(state, value_12, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l2698_3ee82b5c41_0.get()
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

_linked_fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4 = False
def fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4(state):
    "Generated function: fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4"
    global _linked_fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetClass_310480____58cead32d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = _Cell("Set")
                            _stmt_stack[-1].append(value_4)
                            def value_5():
                                def invoke(argument0, argument1):
                                    return unit_eb829ee37b31.fn_t2p_rt_core_ts_setConstruct_305966____3666fa32ee(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_5()
                                return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_setConstruct_305966____3666fa32ee, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_setConstruct_305966____3666fa32ee), (state, ))
                            value_6 = _roots.keep(value_5())
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c(state, value_4, value_7, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l2720_85a5ab0bdf_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2720_85a5ab0bdf_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2720_85a5ab0bdf_10
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("prototype")
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                            _stmt_stack[-1].append(value_15)
                            local_t2p_l2721_d5b2e90a01_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l2721_d5b2e90a01_15)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l2721_d5b2e90a01_15
                            value_18 = value_17.tag
                            value_19 = value_18 == 7
                            if value_19:
                                try:
                                    value_20 = None
                                    try:
                                        value_22 = local_t2p_l2721_d5b2e90a01_15
                                        if value_22.tag != 7:
                                            raise PortableFault(1, None)
                                        value_23 = value_22._read(0)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        value_21 = value_24
                                    except PortableFault as value_25:
                                        value_20 = value_25
                                        value_21 = None
                                    if value_20 is not None:
                                        raise value_20
                                    value_21._cell(7).value = "Set"
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l2721_d5b2e90a01_15
                                    if value_26.tag != 7:
                                        raise PortableFault(1, None)
                                    value_27 = value_26._read(0)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell("add")
                                    _stmt_stack[-1].append(value_29)
                                    def value_30():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_30()
                                        return _Function(fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a, invoke, clone, state._function_code(fn_t2p_rt_core_ts_setAdd_308119____7b2b23846a), (state, ))
                                    value_31 = _roots.keep(value_30())
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_28, value_29, value_32)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l2721_d5b2e90a01_15
                                    if value_34.tag != 7:
                                        raise PortableFault(1, None)
                                    value_35 = value_34._read(0)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("has")
                                    _stmt_stack[-1].append(value_37)
                                    def value_38():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_setHas_308266____bce29d605b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_38()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setHas_308266____bce29d605b, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setHas_308266____bce29d605b), (state, ))
                                    value_39 = _roots.keep(value_38())
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_36, value_37, value_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l2721_d5b2e90a01_15
                                    if value_42.tag != 7:
                                        raise PortableFault(1, None)
                                    value_43 = value_42._read(0)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("delete")
                                    _stmt_stack[-1].append(value_45)
                                    def value_46():
                                        def invoke(argument0, argument1):
                                            return unit_4d89f1d7a209.fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_46()
                                        return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_setDelete_308422____81ceda93c8), (state, ))
                                    value_47 = _roots.keep(value_46())
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_44, value_45, value_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l2721_d5b2e90a01_15
                                    if value_50.tag != 7:
                                        raise PortableFault(1, None)
                                    value_51 = value_50._read(0)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("clear")
                                    _stmt_stack[-1].append(value_53)
                                    def value_54():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_setClear_308582____b04342e858(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_54()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_setClear_308582____b04342e858, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_setClear_308582____b04342e858), (state, ))
                                    value_55 = _roots.keep(value_54())
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_52, value_53, value_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l2721_d5b2e90a01_15
                                    if value_58.tag != 7:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("forEach")
                                    _stmt_stack[-1].append(value_61)
                                    def value_62():
                                        def invoke(argument0, argument1):
                                            return unit_ac2a4879f67a.fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_62()
                                        return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_setForEach_308848____1f71e48bc8), (state, ))
                                    value_63 = _roots.keep(value_62())
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_60, value_61, value_64)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l2721_d5b2e90a01_15
                                    if value_66.tag != 7:
                                        raise PortableFault(1, None)
                                    value_67 = value_66._read(0)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("values")
                                    _stmt_stack[-1].append(value_69)
                                    def value_70():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_setValues_309197____14a77e6efe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_70()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setValues_309197____14a77e6efe, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setValues_309197____14a77e6efe), (state, ))
                                    value_71 = _roots.keep(value_70())
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_68, value_69, value_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l2721_d5b2e90a01_15
                                    if value_74.tag != 7:
                                        raise PortableFault(1, None)
                                    value_75 = value_74._read(0)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("keys")
                                    _stmt_stack[-1].append(value_77)
                                    def value_78():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_setValues_309197____14a77e6efe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_78()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setValues_309197____14a77e6efe, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setValues_309197____14a77e6efe), (state, ))
                                    value_79 = _roots.keep(value_78())
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_76, value_77, value_80)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_82 = local_t2p_l2721_d5b2e90a01_15
                                    if value_82.tag != 7:
                                        raise PortableFault(1, None)
                                    value_83 = value_82._read(0)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("size")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("get size")
                                    _stmt_stack[-1].append(value_86)
                                    def value_87():
                                        def invoke(argument0, argument1):
                                            return unit_a3f5c78ce292.fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_87()
                                        return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_setSize_308719____aa4437bf6e), (state, ))
                                    value_88 = _roots.keep(value_87())
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_86, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(False)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_84, value_85, value_91, value_93, value_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l2721_d5b2e90a01_15
                                    if value_96.tag != 7:
                                        raise PortableFault(1, None)
                                    value_97 = value_96._read(0)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell("entries")
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("entries")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_101)
                                    def value_102():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_102()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_setEntries_277051____7c91f6bcf4), (state, ))
                                    value_103 = _roots.keep(value_102())
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_100, value_101, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(False)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(True)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(True)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_98, value_99, value_106, value_107, value_108, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l2721_d5b2e90a01_15
                                    if value_111.tag != 7:
                                        raise PortableFault(1, None)
                                    value_112 = value_111._read(0)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell("keys")
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l2721_d5b2e90a01_15
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell("values")
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(False)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(True)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(True)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_113, value_114, value_119, value_120, value_121, value_122)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l2721_d5b2e90a01_15
                                    if value_124.tag != 7:
                                        raise PortableFault(1, None)
                                    value_125 = value_124._read(0)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell("iterator")
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l2721_d5b2e90a01_15
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("values")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(False)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(True)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(True)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_126, value_129, value_134, value_135, value_136, value_137)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_139 = local_t2p_l2721_d5b2e90a01_15
                                    if value_139.tag != 7:
                                        raise PortableFault(1, None)
                                    value_140 = value_139._read(0)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell("Set.prototype")
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_141, value_142)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_144 = local_t2p_l2720_85a5ab0bdf_10
                            value_145 = value_144.tag
                            value_146 = value_145 == 7
                            if value_146:
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l2720_85a5ab0bdf_10
                                    if value_147.tag != 7:
                                        raise PortableFault(1, None)
                                    value_148 = value_147._read(0)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell("Set")
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsInstallNativeProperties_edcd1efd9b(state, value_149, value_150)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_152 = local_t2p_l2720_85a5ab0bdf_10
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_de618a50001c.fn_t2p_rt_core_ts_jsInstallSpeciesGetter_67_7e1e57a13f(state, value_153)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_155 = local_t2p_l2720_85a5ab0bdf_10
                            state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d.value = value_155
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
                value_156 = state.global_t2p_rt_core_ts_setClassCache_14783____eb0892889d.get()
                _roots.operands[0].append(value_156)
                return value_156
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

_linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa = False
def fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa(state, local_t2p_l2736_cb9a03fa13_0, local_t2p_l2737_844783ef6a_1, local_t2p_l2738_8852c151a6_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa"
    global _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31409_2a5d0cdaaa = True
    with state._heap.frame(state, (local_t2p_l2736_cb9a03fa13_0, local_t2p_l2737_844783ef6a_1, local_t2p_l2738_8852c151a6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2736_cb9a03fa13_0.get()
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
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l2739_4a749b00f8_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l2739_4a749b00f8_7)
                    value_10 = value_9
                local_t2p_l2740_876a097b68_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = _Vector([], 0)
                        local_t2p_l2741_3ccf936f28_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l2741_3ccf936f28_12)
                    value_15 = value_14
                local_t2p_l2742_38df97f94f_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_17 = _Vector([], 0)
                        local_t2p_l2743_d8c6c99868_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l2743_d8c6c99868_17)
                    value_20 = value_19
                local_t2p_l2744_9172d369a0_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l2736_cb9a03fa13_0.get()
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = value_22._read(0)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                local_t2p_l2745_c3a590ed24_25 = value_25
                _roots.scopes[-1].append(local_t2p_l2745_c3a590ed24_25)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2746_7441c9b066_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_28 = local_t2p_l2746_7441c9b066_26
                            value_29 = local_t2p_l2745_c3a590ed24_25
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
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = local_t2p_l2745_c3a590ed24_25
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = local_t2p_l2746_7441c9b066_26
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
                                    local_t2p_l2747_90802e0a88_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_43 = local_t2p_l2747_90802e0a88_41.get()
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                    local_t2p_l2748_e8f13c4662_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l2748_e8f13c4662_45.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = value_47.tag
                                    value_49 = value_48 != 4
                                    if value_49:
                                        def value_50():
                                            nonlocal local_t2p_l2746_7441c9b066_26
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
                                        value_50()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l2748_e8f13c4662_45.get()
                                    _stmt_stack[-1].append(value_51)
                                    if value_51.tag != 4:
                                        raise PortableFault(1, None)
                                    value_52 = value_51._read(0)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_53)
                                    local_t2p_l2749_60afa86d19_54 = value_54
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_56 = local_t2p_l2749_60afa86d19_54
                                    value_57 = value_56 < 0.0
                                    if value_57:
                                        def value_58():
                                            nonlocal local_t2p_l2746_7441c9b066_26, local_t2p_l2749_60afa86d19_54
                                            with _roots.heap.statement_context:
                                                value_59 = local_t2p_l2744_9172d369a0_20.get()
                                                _stmt_stack[-1].append(value_59)
                                                if value_59 is None:
                                                    raise PortableFault(1, None)
                                                value_60 = value_59.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = local_t2p_l2747_90802e0a88_41.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = value_60.capacity
                                                try:
                                                    value_60.cells.append(_Cell(value_61))
                                                    value_63 = len(value_60.cells)
                                                    value_60.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                                                    if value_60.capacity != value_62:
                                                        value_60.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_58()
                                    else:
                                        def value_64():
                                            nonlocal local_t2p_l2746_7441c9b066_26, local_t2p_l2749_60afa86d19_54
                                            try:
                                                value_65 = local_t2p_l2742_38df97f94f_15.get()
                                                if value_65 is None:
                                                    raise PortableFault(1, None)
                                                value_66 = value_65.get()
                                                value_67 = len(value_66.cells)
                                                value_68 = int(value_67) & ((1 << 64) - 1)
                                                value_69 = float(value_68)
                                                local_t2p_l2750_14e7bdb24f_69 = value_69
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_71 = local_t2p_l2750_14e7bdb24f_69
                                                        value_72 = value_71 > 0.0
                                                        value_73 = value_72
                                                        if value_72:
                                                            value_74 = local_t2p_l2742_38df97f94f_15.get()
                                                            if value_74 is None:
                                                                raise PortableFault(1, None)
                                                            value_75 = value_74.get()
                                                            value_76 = local_t2p_l2750_14e7bdb24f_69
                                                            value_77 = value_76 - 1.0
                                                            value_78 = value_77
                                                            if math.isnan(value_78):
                                                                value_78 = 0
                                                            elif math.isinf(value_78):
                                                                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                                            else:
                                                                value_78 = int(value_78)
                                                            value_79 = int(value_78) & ((1 << 64) - 1)
                                                            if value_79 < 0 or value_79 >= len(value_75.cells):
                                                                raise PortableFault(1, None)
                                                            value_80 = value_75.cells[value_79].get()
                                                            value_81 = local_t2p_l2749_60afa86d19_54
                                                            value_82 = value_80 > value_81
                                                            value_73 = value_82
                                                        value_83 = value_73
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_83:
                                                        break
                                                    try:
                                                        try:
                                                            value_84 = local_t2p_l2750_14e7bdb24f_69
                                                            value_85 = value_84 - 1.0
                                                            local_t2p_l2750_14e7bdb24f_69 = value_85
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
                                            _stmt_stack.append([])
                                            try:
                                                value_86 = local_t2p_l2740_876a097b68_10.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = local_t2p_l2742_38df97f94f_15.get()
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = _Cell(value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = local_t2p_l2750_14e7bdb24f_69
                                                value_91 = _Cell(value_90)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = local_t2p_l2748_e8f13c4662_45.get()
                                                _stmt_stack[-1].append(value_92)
                                                if value_92.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_93 = value_92._read(0)
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = local_t2p_l2749_60afa86d19_54
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_insertAt_325711____12d5132d4a(state, value_87, value_89, value_91, value_94, value_96)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_64()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_98 = local_t2p_l2746_7441c9b066_26
                                value_99 = value_98 + 1.0
                                local_t2p_l2746_7441c9b066_26 = value_99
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
                    local_t2p_l2751_aff6bbbb2e_99 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_101 = local_t2p_l2751_aff6bbbb2e_99
                            value_102 = local_t2p_l2740_876a097b68_10.get()
                            if value_102 is None:
                                raise PortableFault(1, None)
                            value_103 = value_102.get()
                            value_104 = len(value_103.cells)
                            value_105 = int(value_104) & ((1 << 64) - 1)
                            value_106 = float(value_105)
                            value_107 = value_101 < value_106
                            value_108 = value_107
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_108:
                            break
                        try:
                            try:
                                value_109 = local_t2p_l2740_876a097b68_10.get()
                                if value_109 is None:
                                    raise PortableFault(1, None)
                                value_110 = value_109.get()
                                value_111 = local_t2p_l2751_aff6bbbb2e_99
                                value_112 = value_111
                                if math.isnan(value_112):
                                    value_112 = 0
                                elif math.isinf(value_112):
                                    value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                else:
                                    value_112 = int(value_112)
                                value_113 = int(value_112) & ((1 << 64) - 1)
                                if value_113 < 0 or value_113 >= len(value_110.cells):
                                    raise PortableFault(1, None)
                                value_114 = value_110.cells[value_113].get()
                                local_t2p_l2752_685f9fc9f1_114 = value_114
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_116 = local_t2p_l2737_844783ef6a_1.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l2752_685f9fc9f1_114
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationSeen_315114____877cdf5c09(state, value_117, value_119)
                                value_121 = not (value_120)
                                if value_121:
                                    _stmt_stack.append([])
                                    try:
                                        value_122 = local_t2p_l2737_844783ef6a_1.get()
                                        _stmt_stack[-1].append(value_122)
                                        if value_122 is None:
                                            raise PortableFault(1, None)
                                        value_123 = value_122.get()
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l2752_685f9fc9f1_114
                                        value_125 = value_123.capacity
                                        try:
                                            value_123.cells.append(_Cell(value_124))
                                            value_126 = len(value_123.cells)
                                            value_123.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                                            if value_123.capacity != value_125:
                                                value_123.owner = object()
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
                                        value_127 = local_t2p_l2736_cb9a03fa13_0.get()
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = local_t2p_l2752_685f9fc9f1_114
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(True)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259(state, value_128, value_130, value_131)
                                        if value_132:
                                            def value_133():
                                                nonlocal local_t2p_l2751_aff6bbbb2e_99, local_t2p_l2752_685f9fc9f1_114
                                                with _roots.heap.statement_context:
                                                    value_134 = local_t2p_l2738_8852c151a6_2.get()
                                                    _stmt_stack[-1].append(value_134)
                                                    if value_134 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_134.get()
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = local_t2p_l2752_685f9fc9f1_114
                                                    value_137 = value_135.capacity
                                                    try:
                                                        value_135.cells.append(_Cell(value_136))
                                                        value_138 = len(value_135.cells)
                                                        value_135.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                                        if value_135.capacity != value_137:
                                                            value_135.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_133()
                                        else:
                                            pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_139 = local_t2p_l2751_aff6bbbb2e_99
                                value_140 = value_139 + 1.0
                                local_t2p_l2751_aff6bbbb2e_99 = value_140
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
                    local_t2p_l2753_88e58148f8_140 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_142 = local_t2p_l2753_88e58148f8_140
                            value_143 = local_t2p_l2744_9172d369a0_20.get()
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_144 = value_143.get()
                            value_145 = len(value_144.cells)
                            value_146 = int(value_145) & ((1 << 64) - 1)
                            value_147 = float(value_146)
                            value_148 = value_142 < value_147
                            value_149 = value_148
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_149:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_150 = local_t2p_l2744_9172d369a0_20.get()
                                    if value_150 is None:
                                        raise PortableFault(1, None)
                                    value_151 = value_150.get()
                                    value_152 = local_t2p_l2753_88e58148f8_140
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
                                    local_t2p_l2754_1df047e3be_155 = _roots.bind(_Cell(value_155))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_157 = local_t2p_l2754_1df047e3be_155.get()
                                    if value_157 is None:
                                        raise PortableFault(1, None)
                                    value_158 = value_157.get()
                                    value_159 = (value_158._fields[0].get() if value_158._addressed & (1 << 0) else value_158._fields[0])
                                    local_t2p_l2755_79742ea864_159 = _roots.bind(_Cell(value_159))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_161 = local_t2p_l2755_79742ea864_159.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = value_161.tag
                                    value_163 = value_162 == 4
                                    value_164 = value_163
                                    if value_163:
                                        value_165 = local_t2p_l2737_844783ef6a_1.get()
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = local_t2p_l2755_79742ea864_159.get()
                                        _stmt_stack[-1].append(value_167)
                                        if value_167.tag != 4:
                                            raise PortableFault(1, None)
                                        value_168 = value_167._read(0)
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_enumerationSeen_315114____877cdf5c09(state, value_166, value_169)
                                        value_171 = not (value_170)
                                        value_164 = value_171
                                    if value_164:
                                        def value_172():
                                            nonlocal local_t2p_l2753_88e58148f8_140
                                            with _roots.heap.statement_context:
                                                value_173 = local_t2p_l2737_844783ef6a_1.get()
                                                _stmt_stack[-1].append(value_173)
                                                if value_173 is None:
                                                    raise PortableFault(1, None)
                                                value_174 = value_173.get()
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = local_t2p_l2755_79742ea864_159.get()
                                                _stmt_stack[-1].append(value_175)
                                                if value_175.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_176 = value_175._read(0)
                                                value_177 = value_174.capacity
                                                try:
                                                    value_174.cells.append(_Cell(value_176))
                                                    value_178 = len(value_174.cells)
                                                    value_174.capacity = value_177 if value_178 <= value_177 else max(value_178, max(1, value_177 * 2))
                                                    if value_174.capacity != value_177:
                                                        value_174.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            with _roots.heap.statement_context:
                                                value_179 = local_t2p_l2754_1df047e3be_155.get()
                                                _stmt_stack[-1].append(value_179)
                                                if value_179 is None:
                                                    raise PortableFault(1, None)
                                                value_180 = value_179.get()
                                                _stmt_stack[-1].append(value_180)
                                                value_181 = (value_180._fields[5].get() if value_180._addressed & (1 << 5) else value_180._fields[5])
                                                if value_181:
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l2738_8852c151a6_2.get()
                                                        _stmt_stack[-1].append(value_182)
                                                        if value_182 is None:
                                                            raise PortableFault(1, None)
                                                        value_183 = value_182.get()
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = local_t2p_l2755_79742ea864_159.get()
                                                        _stmt_stack[-1].append(value_184)
                                                        if value_184.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_185 = value_184._read(0)
                                                        value_186 = value_183.capacity
                                                        try:
                                                            value_183.cells.append(_Cell(value_185))
                                                            value_187 = len(value_183.cells)
                                                            value_183.capacity = value_186 if value_187 <= value_186 else max(value_187, max(1, value_186 * 2))
                                                            if value_183.capacity != value_186:
                                                                value_183.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_172()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_188 = local_t2p_l2753_88e58148f8_140
                                value_189 = value_188 + 1.0
                                local_t2p_l2753_88e58148f8_140 = value_189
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

_linked_fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c = False
def fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, local_t2p_l2770_a2500dc49a_0, local_t2p_l2771_750fd8f00f_1):
    "Generated function: fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c"
    global _linked_fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c = True
    with state._heap.frame(state, (local_t2p_l2770_a2500dc49a_0, local_t2p_l2771_750fd8f00f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l2772_2f3dbbb2c9_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2772_2f3dbbb2c9_3)
                    value_6 = value_5
                local_t2p_l2773_6a20345c5f_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l2770_a2500dc49a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2770_a2500dc49a_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12.tag != 7:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._read_tag_1ace6f09ebc9cd(value_15, _roots.operands[-1])
                    value_17 = value_16 == 1
                    value_11 = value_17
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l2770_a2500dc49a_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c(state, value_19)
                            _stmt_stack[-1].append(value_20)
                            local_t2p_l2774_9c6f0d3278_20 = _roots.bind(_Cell(value_20))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2775_f58ca8aef3_21 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_23 = local_t2p_l2775_f58ca8aef3_21
                                        value_24 = local_t2p_l2774_9c6f0d3278_20.get()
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
                                        def value_31():
                                            nonlocal local_t2p_l2775_f58ca8aef3_21
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_32 = local_t2p_l2774_9c6f0d3278_20.get()
                                                    if value_32 is None:
                                                        raise PortableFault(1, None)
                                                    value_33 = value_32.get()
                                                    value_34 = local_t2p_l2775_f58ca8aef3_21
                                                    value_35 = value_34
                                                    if math.isnan(value_35):
                                                        value_35 = 0
                                                    elif math.isinf(value_35):
                                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                                    else:
                                                        value_35 = int(value_35)
                                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                                    if value_36 < 0 or value_36 >= len(value_33.cells):
                                                        raise PortableFault(1, None)
                                                    value_37 = value_33.cells[value_36].get()
                                                    local_t2p_l2776_5b73c7619d_37 = value_37
                                                    _roots.scopes[-1].append(local_t2p_l2776_5b73c7619d_37)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_39 = local_t2p_l2776_5b73c7619d_37
                                                    value_40 = value_39.tag
                                                    value_41 = value_40 == 4
                                                    value_42 = value_41
                                                    if value_41:
                                                        value_43 = local_t2p_l2771_750fd8f00f_1.get()
                                                        value_44 = not (value_43)
                                                        value_45 = value_44
                                                        if not value_44:
                                                            value_46 = local_t2p_l2770_a2500dc49a_0.get()
                                                            _stmt_stack[-1].append(value_46)
                                                            value_47 = _Cell(value_46)
                                                            _stmt_stack[-1].append(value_47)
                                                            value_48 = local_t2p_l2776_5b73c7619d_37
                                                            value_49 = _Cell(value_48)
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = _Cell(True)
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, value_47, value_49, value_50)
                                                            value_45 = value_51
                                                        value_42 = value_45
                                                    if value_42:
                                                        with _roots.heap.statement_context:
                                                            value_52 = local_t2p_l2773_6a20345c5f_6.get()
                                                            _stmt_stack[-1].append(value_52)
                                                            if value_52 is None:
                                                                raise PortableFault(1, None)
                                                            value_53 = value_52.get()
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = local_t2p_l2776_5b73c7619d_37
                                                            if value_54.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_55 = value_54._read(0)
                                                            value_56 = value_53.capacity
                                                            try:
                                                                value_53.cells.append(_Cell(value_55))
                                                                value_57 = len(value_53.cells)
                                                                value_53.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                                                                if value_53.capacity != value_56:
                                                                    value_53.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                        value_31()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_58():
                                            nonlocal local_t2p_l2775_f58ca8aef3_21
                                            try:
                                                value_59 = local_t2p_l2775_f58ca8aef3_21
                                                value_60 = value_59 + 1.0
                                                local_t2p_l2775_f58ca8aef3_21 = value_60
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_61 = local_t2p_l2773_6a20345c5f_6.get()
                            _roots.operands[0].append(value_61)
                            return value_61
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l2770_a2500dc49a_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = value_62.tag
                value_64 = value_63 == 4
                if value_64:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2777_fe9804094c_64 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_66 = local_t2p_l2777_fe9804094c_64
                                    value_67 = local_t2p_l2770_a2500dc49a_0.get()
                                    if value_67.tag != 4:
                                        raise PortableFault(1, None)
                                    value_68 = value_67._read(0)
                                    value_69 = len(value_68.encode('utf-16-le')) // 2
                                    value_70 = int(value_69) & ((1 << 64) - 1)
                                    value_71 = float(value_70)
                                    value_72 = value_66 < value_71
                                    value_73 = value_72
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_73:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l2773_6a20345c5f_6.get()
                                        _stmt_stack[-1].append(value_74)
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        def value_76():
                                            nonlocal local_t2p_l2777_fe9804094c_64
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_77 = local_t2p_l2777_fe9804094c_64
                                                    local_t2p_l2778_f72c3ae2ed_77 = value_77
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_79 = local_t2p_l2778_f72c3ae2ed_77
                                                value_80 = value_79 == 0.0
                                                if value_80:
                                                    value_81 = "0"
                                                else:
                                                    value_82 = local_t2p_l2778_f72c3ae2ed_77
                                                    value_83 = _roots.keep(_t2p_float_text(value_82, 64, "Decimal"))
                                                    value_81 = value_83
                                                value_84 = _roots.keep(value_81)
                                            return value_84
                                        value_85 = _roots.keep(value_76())
                                        value_86 = "" + value_85
                                        value_87 = value_75.capacity
                                        try:
                                            value_75.cells.append(_Cell(value_86))
                                            value_88 = len(value_75.cells)
                                            value_75.capacity = value_87 if value_88 <= value_87 else max(value_88, max(1, value_87 * 2))
                                            if value_75.capacity != value_87:
                                                value_75.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_89 = local_t2p_l2777_fe9804094c_64
                                        value_90 = value_89 + 1.0
                                        local_t2p_l2777_fe9804094c_64 = value_90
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
                        value_91 = local_t2p_l2771_750fd8f00f_1.get()
                        value_92 = not (value_91)
                        if value_92:
                            _stmt_stack.append([])
                            try:
                                value_93 = local_t2p_l2773_6a20345c5f_6.get()
                                _stmt_stack[-1].append(value_93)
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = value_94.capacity
                                try:
                                    value_94.cells.append(_Cell("length"))
                                    value_96 = len(value_94.cells)
                                    value_94.capacity = value_95 if value_96 <= value_95 else max(value_96, max(1, value_95 * 2))
                                    if value_94.capacity != value_95:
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_97 = local_t2p_l2773_6a20345c5f_6.get()
                        _roots.operands[0].append(value_97)
                        return value_97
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
                value_98 = local_t2p_l2770_a2500dc49a_0.get()
                _stmt_stack[-1].append(value_98)
                value_99 = value_98.tag
                value_100 = value_99 != 7
                if value_100:
                    try:
                        value_101 = local_t2p_l2773_6a20345c5f_6.get()
                        _roots.operands[0].append(value_101)
                        return value_101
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
                value_102 = local_t2p_l2770_a2500dc49a_0.get()
                if value_102.tag != 7:
                    raise PortableFault(1, None)
                value_103 = value_102._read(0)
                local_t2p_l2779_f1688a00a4_103 = value_103
                _roots.scopes[-1].append(local_t2p_l2779_f1688a00a4_103)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_105 = local_t2p_l2779_f1688a00a4_103
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                value_107 = (value_106._fields[5].get() if value_106._addressed & (1 << 5) else value_106._fields[5])
                value_108 = _storage._copy_1ace6f09ebc9cd(value_107, False)
                local_t2p_l2780_f94fce7664_108 = _roots.bind(_Cell(value_108))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l2779_f1688a00a4_103
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110.get()
                _stmt_stack[-1].append(value_111)
                value_112 = (value_111._fields[10].get() if value_111._addressed & (1 << 10) else value_111._fields[10])
                value_113 = value_112 != ""
                if value_113:
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l2779_f1688a00a4_103
                        if value_114 is None:
                            raise PortableFault(1, None)
                        value_115 = value_114.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = (value_115._fields[10].get() if value_115._addressed & (1 << 10) else value_115._fields[10])
                        value_117 = value_116 + " own-key enumeration is not translated yet"
                        value_118 = "t2p: " + value_117
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_119)
                        _stmt_stack[-1].append(value_120)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_121 = local_t2p_l2773_6a20345c5f_6.get()
                        _roots.operands[0].append(value_121)
                        return value_121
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
                value_122 = local_t2p_l2780_f94fce7664_108.get()
                _stmt_stack[-1].append(value_122)
                value_123 = _storage._read_tag_1ace6f09ebc9cd(value_122, _roots.operands[-1])
                value_124 = value_123 == 32
                value_125 = value_124
                if value_124:
                    value_126 = local_t2p_l2771_750fd8f00f_1.get()
                    value_127 = not (value_126)
                    value_128 = value_127
                    if not value_127:
                        value_129 = local_t2p_l2780_f94fce7664_108.get()
                        _stmt_stack[-1].append(value_129)
                        if value_129.tag != 32:
                            raise PortableFault(1, None)
                        value_130 = value_129.cells[2].get()
                        value_131 = not (value_130)
                        value_128 = value_131
                    value_125 = value_128
                if value_125:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l2780_f94fce7664_108.get()
                        _stmt_stack[-1].append(value_132)
                        if value_132.tag != 32:
                            raise PortableFault(1, None)
                        value_133 = value_132.cells[0].get()
                        value_134 = value_133 + " own-key enumeration is not translated yet"
                        value_135 = "t2p: " + value_134
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_136)
                        _stmt_stack[-1].append(value_137)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_138 = local_t2p_l2773_6a20345c5f_6.get()
                        _roots.operands[0].append(value_138)
                        return value_138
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
                value_139 = local_t2p_l2780_f94fce7664_108.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _storage._read_tag_1ace6f09ebc9cd(value_139, _roots.operands[-1])
                value_141 = value_140 == 16
                if value_141:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l2780_f94fce7664_108.get()
                            _stmt_stack[-1].append(value_142)
                            if value_142.tag != 16:
                                raise PortableFault(1, None)
                            value_143 = value_142.cells[3].get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l2771_750fd8f00f_1.get()
                            if value_143 is None:
                                raise PortableFault(1, None)
                            value_145 = value_143.invoke(value_144)
                            _stmt_stack[-1].append(value_145)
                            local_t2p_l2781_9e59dacc4d_145 = _roots.bind(_Cell(value_145))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_147 = _Vector([], 0)
                                    local_t2p_l2782_f8b153b9a7_147 = _roots.bind(_Cell(value_147))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_149 = _roots.keep(local_t2p_l2782_f8b153b9a7_147)
                                value_150 = value_149
                            local_t2p_l2783_ca3cacd1eb_150 = _roots.bind(_Cell(value_150))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_152 = _Vector([], 0)
                                    local_t2p_l2784_ded9404392_152 = _roots.bind(_Cell(value_152))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_154 = _roots.keep(local_t2p_l2784_ded9404392_152)
                                value_155 = value_154
                            local_t2p_l2785_fac439e9ff_155 = _roots.bind(_Cell(value_155))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2786_55dffeaa26_156 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_158 = local_t2p_l2786_55dffeaa26_156
                                        value_159 = local_t2p_l2781_9e59dacc4d_145.get()
                                        if value_159 is None:
                                            raise PortableFault(1, None)
                                        value_160 = value_159.get()
                                        value_161 = len(value_160.cells)
                                        value_162 = int(value_161) & ((1 << 64) - 1)
                                        value_163 = float(value_162)
                                        value_164 = value_158 < value_163
                                        value_165 = value_164
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_165:
                                        break
                                    try:
                                        def value_166():
                                            nonlocal local_t2p_l2786_55dffeaa26_156
                                            _stmt_stack.append([])
                                            try:
                                                value_167 = local_t2p_l2781_9e59dacc4d_145.get()
                                                _stmt_stack[-1].append(value_167)
                                                if value_167 is None:
                                                    raise PortableFault(1, None)
                                                value_168 = value_167.get()
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = local_t2p_l2786_55dffeaa26_156
                                                value_170 = value_169
                                                if math.isnan(value_170):
                                                    value_170 = 0
                                                elif math.isinf(value_170):
                                                    value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                                                else:
                                                    value_170 = int(value_170)
                                                value_171 = int(value_170) & ((1 << 64) - 1)
                                                if value_171 < 0 or value_171 >= len(value_168.cells):
                                                    raise PortableFault(1, None)
                                                value_172 = value_168.cells[value_171].get()
                                                value_173 = _Cell(value_172)
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_173)
                                                local_t2p_l2787_f079a6e465_174 = value_174
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_176 = local_t2p_l2787_f079a6e465_174
                                                value_177 = value_176 >= 0.0
                                                if value_177:
                                                    try:
                                                        value_178 = local_t2p_l2785_fac439e9ff_155.get()
                                                        if value_178 is None:
                                                            raise PortableFault(1, None)
                                                        value_179 = value_178.get()
                                                        value_180 = len(value_179.cells)
                                                        value_181 = int(value_180) & ((1 << 64) - 1)
                                                        value_182 = float(value_181)
                                                        local_t2p_l2788_78c6117885_182 = value_182
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_184 = local_t2p_l2788_78c6117885_182
                                                                value_185 = value_184 > 0.0
                                                                value_186 = value_185
                                                                if value_185:
                                                                    value_187 = local_t2p_l2785_fac439e9ff_155.get()
                                                                    if value_187 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_188 = value_187.get()
                                                                    value_189 = local_t2p_l2788_78c6117885_182
                                                                    value_190 = value_189 - 1.0
                                                                    value_191 = value_190
                                                                    if math.isnan(value_191):
                                                                        value_191 = 0
                                                                    elif math.isinf(value_191):
                                                                        value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                                                    else:
                                                                        value_191 = int(value_191)
                                                                    value_192 = int(value_191) & ((1 << 64) - 1)
                                                                    if value_192 < 0 or value_192 >= len(value_188.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_193 = value_188.cells[value_192].get()
                                                                    value_194 = local_t2p_l2787_f079a6e465_174
                                                                    value_195 = value_193 > value_194
                                                                    value_186 = value_195
                                                                value_196 = value_186
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_196:
                                                                break
                                                            try:
                                                                try:
                                                                    value_197 = local_t2p_l2788_78c6117885_182
                                                                    value_198 = value_197 - 1.0
                                                                    local_t2p_l2788_78c6117885_182 = value_198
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
                                                    with _roots.heap.statement_context:
                                                        value_199 = local_t2p_l2783_ca3cacd1eb_150.get()
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = _Cell(value_199)
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = local_t2p_l2785_fac439e9ff_155.get()
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell(value_201)
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = local_t2p_l2788_78c6117885_182
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = local_t2p_l2781_9e59dacc4d_145.get()
                                                        _stmt_stack[-1].append(value_205)
                                                        if value_205 is None:
                                                            raise PortableFault(1, None)
                                                        value_206 = value_205.get()
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = local_t2p_l2786_55dffeaa26_156
                                                        value_208 = value_207
                                                        if math.isnan(value_208):
                                                            value_208 = 0
                                                        elif math.isinf(value_208):
                                                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                                                        else:
                                                            value_208 = int(value_208)
                                                        value_209 = int(value_208) & ((1 << 64) - 1)
                                                        if value_209 < 0 or value_209 >= len(value_206.cells):
                                                            raise PortableFault(1, None)
                                                        value_210 = value_206.cells[value_209].get()
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = local_t2p_l2787_f079a6e465_174
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_insertAt_325711____12d5132d4a(state, value_200, value_202, value_204, value_211, value_213)
                                                else:
                                                    pass
                                        value_166()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_215():
                                            nonlocal local_t2p_l2786_55dffeaa26_156
                                            try:
                                                value_216 = local_t2p_l2786_55dffeaa26_156
                                                value_217 = value_216 + 1.0
                                                local_t2p_l2786_55dffeaa26_156 = value_217
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_215()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2789_79f1c14a75_217 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_219 = local_t2p_l2789_79f1c14a75_217
                                        value_220 = local_t2p_l2783_ca3cacd1eb_150.get()
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        value_222 = len(value_221.cells)
                                        value_223 = int(value_222) & ((1 << 64) - 1)
                                        value_224 = float(value_223)
                                        value_225 = value_219 < value_224
                                        value_226 = value_225
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_226:
                                        break
                                    try:
                                        def value_227():
                                            nonlocal local_t2p_l2789_79f1c14a75_217
                                            with _roots.heap.statement_context:
                                                value_228 = local_t2p_l2773_6a20345c5f_6.get()
                                                _stmt_stack[-1].append(value_228)
                                                if value_228 is None:
                                                    raise PortableFault(1, None)
                                                value_229 = value_228.get()
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = local_t2p_l2783_ca3cacd1eb_150.get()
                                                _stmt_stack[-1].append(value_230)
                                                if value_230 is None:
                                                    raise PortableFault(1, None)
                                                value_231 = value_230.get()
                                                _stmt_stack[-1].append(value_231)
                                                value_232 = local_t2p_l2789_79f1c14a75_217
                                                value_233 = value_232
                                                if math.isnan(value_233):
                                                    value_233 = 0
                                                elif math.isinf(value_233):
                                                    value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                                                else:
                                                    value_233 = int(value_233)
                                                value_234 = int(value_233) & ((1 << 64) - 1)
                                                if value_234 < 0 or value_234 >= len(value_231.cells):
                                                    raise PortableFault(1, None)
                                                value_235 = value_231.cells[value_234].get()
                                                value_236 = value_229.capacity
                                                try:
                                                    value_229.cells.append(_Cell(value_235))
                                                    value_237 = len(value_229.cells)
                                                    value_229.capacity = value_236 if value_237 <= value_236 else max(value_237, max(1, value_236 * 2))
                                                    if value_229.capacity != value_236:
                                                        value_229.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_227()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_238():
                                            nonlocal local_t2p_l2789_79f1c14a75_217
                                            try:
                                                value_239 = local_t2p_l2789_79f1c14a75_217
                                                value_240 = value_239 + 1.0
                                                local_t2p_l2789_79f1c14a75_217 = value_240
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_238()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2790_2097b847f2_240 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_242 = local_t2p_l2790_2097b847f2_240
                                        value_243 = local_t2p_l2781_9e59dacc4d_145.get()
                                        if value_243 is None:
                                            raise PortableFault(1, None)
                                        value_244 = value_243.get()
                                        value_245 = len(value_244.cells)
                                        value_246 = int(value_245) & ((1 << 64) - 1)
                                        value_247 = float(value_246)
                                        value_248 = value_242 < value_247
                                        value_249 = value_248
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_249:
                                        break
                                    try:
                                        def value_250():
                                            nonlocal local_t2p_l2790_2097b847f2_240
                                            with _roots.heap.statement_context:
                                                value_251 = local_t2p_l2781_9e59dacc4d_145.get()
                                                _stmt_stack[-1].append(value_251)
                                                if value_251 is None:
                                                    raise PortableFault(1, None)
                                                value_252 = value_251.get()
                                                _stmt_stack[-1].append(value_252)
                                                value_253 = local_t2p_l2790_2097b847f2_240
                                                value_254 = value_253
                                                if math.isnan(value_254):
                                                    value_254 = 0
                                                elif math.isinf(value_254):
                                                    value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                                else:
                                                    value_254 = int(value_254)
                                                value_255 = int(value_254) & ((1 << 64) - 1)
                                                if value_255 < 0 or value_255 >= len(value_252.cells):
                                                    raise PortableFault(1, None)
                                                value_256 = value_252.cells[value_255].get()
                                                value_257 = _Cell(value_256)
                                                _stmt_stack[-1].append(value_257)
                                                value_258 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_257)
                                                value_259 = value_258 < 0.0
                                                if value_259:
                                                    with _roots.heap.statement_context:
                                                        value_260 = local_t2p_l2773_6a20345c5f_6.get()
                                                        _stmt_stack[-1].append(value_260)
                                                        if value_260 is None:
                                                            raise PortableFault(1, None)
                                                        value_261 = value_260.get()
                                                        _stmt_stack[-1].append(value_261)
                                                        value_262 = local_t2p_l2781_9e59dacc4d_145.get()
                                                        _stmt_stack[-1].append(value_262)
                                                        if value_262 is None:
                                                            raise PortableFault(1, None)
                                                        value_263 = value_262.get()
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = local_t2p_l2790_2097b847f2_240
                                                        value_265 = value_264
                                                        if math.isnan(value_265):
                                                            value_265 = 0
                                                        elif math.isinf(value_265):
                                                            value_265 = ((1 << 64) - 1) if value_265 > 0 else 0
                                                        else:
                                                            value_265 = int(value_265)
                                                        value_266 = int(value_265) & ((1 << 64) - 1)
                                                        if value_266 < 0 or value_266 >= len(value_263.cells):
                                                            raise PortableFault(1, None)
                                                        value_267 = value_263.cells[value_266].get()
                                                        value_268 = value_261.capacity
                                                        try:
                                                            value_261.cells.append(_Cell(value_267))
                                                            value_269 = len(value_261.cells)
                                                            value_261.capacity = value_268 if value_269 <= value_268 else max(value_269, max(1, value_268 * 2))
                                                            if value_261.capacity != value_268:
                                                                value_261.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_250()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_270():
                                            nonlocal local_t2p_l2790_2097b847f2_240
                                            try:
                                                value_271 = local_t2p_l2790_2097b847f2_240
                                                value_272 = value_271 + 1.0
                                                local_t2p_l2790_2097b847f2_240 = value_272
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_270()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_273 = local_t2p_l2773_6a20345c5f_6.get()
                            _roots.operands[0].append(value_273)
                            return value_273
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                value_274 = local_t2p_l2780_f94fce7664_108.get()
                _stmt_stack[-1].append(value_274)
                value_275 = _storage._read_tag_1ace6f09ebc9cd(value_274, _roots.operands[-1])
                value_276 = value_275 == 30
                if value_276:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_277 = _Vector([], 0)
                                    local_t2p_l2791_6cf931f913_277 = _roots.bind(_Cell(value_277))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_279 = _roots.keep(local_t2p_l2791_6cf931f913_277)
                                value_280 = value_279
                            local_t2p_l2792_6d9003f2f5_280 = _roots.bind(_Cell(value_280))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_282 = _Vector([], 0)
                                    local_t2p_l2793_29f223a44c_282 = _roots.bind(_Cell(value_282))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_284 = _roots.keep(local_t2p_l2793_29f223a44c_282)
                                value_285 = value_284
                            local_t2p_l2794_0ab71f0033_285 = _roots.bind(_Cell(value_285))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2795_9ff50ed9f5_286 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_288 = local_t2p_l2795_9ff50ed9f5_286
                                        value_289 = local_t2p_l2780_f94fce7664_108.get()
                                        if value_289.tag != 30:
                                            raise PortableFault(1, None)
                                        value_290 = value_289.cells[0].get()
                                        if value_290 is None:
                                            raise PortableFault(1, None)
                                        value_291 = value_290.get()
                                        value_292 = len(value_291.cells)
                                        value_293 = int(value_292) & ((1 << 64) - 1)
                                        value_294 = float(value_293)
                                        value_295 = value_288 < value_294
                                        value_296 = value_295
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_296:
                                        break
                                    try:
                                        def value_297():
                                            nonlocal local_t2p_l2795_9ff50ed9f5_286
                                            try:
                                                value_298 = local_t2p_l2780_f94fce7664_108.get()
                                                if value_298.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_299 = value_298.cells[0].get()
                                                if value_299 is None:
                                                    raise PortableFault(1, None)
                                                value_300 = value_299.get()
                                                value_301 = local_t2p_l2795_9ff50ed9f5_286
                                                value_302 = value_301
                                                if math.isnan(value_302):
                                                    value_302 = 0
                                                elif math.isinf(value_302):
                                                    value_302 = ((1 << 64) - 1) if value_302 > 0 else 0
                                                else:
                                                    value_302 = int(value_302)
                                                value_303 = int(value_302) & ((1 << 64) - 1)
                                                if value_303 < 0 or value_303 >= len(value_300.cells):
                                                    raise PortableFault(1, None)
                                                value_304 = value_300.cells[value_303].get()
                                                if value_304 is None:
                                                    raise PortableFault(1, None)
                                                value_305 = value_304.get()
                                                value_306 = (value_305._fields[0].get() if value_305._addressed & (1 << 0) else value_305._fields[0])
                                                local_t2p_l2796_53cb465322_306 = value_306
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_308 = local_t2p_l2796_53cb465322_306
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_309)
                                                local_t2p_l2797_785b1071ba_310 = value_310
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_312 = local_t2p_l2797_785b1071ba_310
                                                value_313 = value_312 >= 0.0
                                                if value_313:
                                                    try:
                                                        value_314 = local_t2p_l2794_0ab71f0033_285.get()
                                                        if value_314 is None:
                                                            raise PortableFault(1, None)
                                                        value_315 = value_314.get()
                                                        value_316 = len(value_315.cells)
                                                        value_317 = int(value_316) & ((1 << 64) - 1)
                                                        value_318 = float(value_317)
                                                        local_t2p_l2798_e115780eee_318 = value_318
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_320 = local_t2p_l2798_e115780eee_318
                                                                value_321 = value_320 > 0.0
                                                                value_322 = value_321
                                                                if value_321:
                                                                    value_323 = local_t2p_l2794_0ab71f0033_285.get()
                                                                    if value_323 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_324 = value_323.get()
                                                                    value_325 = local_t2p_l2798_e115780eee_318
                                                                    value_326 = value_325 - 1.0
                                                                    value_327 = value_326
                                                                    if math.isnan(value_327):
                                                                        value_327 = 0
                                                                    elif math.isinf(value_327):
                                                                        value_327 = ((1 << 64) - 1) if value_327 > 0 else 0
                                                                    else:
                                                                        value_327 = int(value_327)
                                                                    value_328 = int(value_327) & ((1 << 64) - 1)
                                                                    if value_328 < 0 or value_328 >= len(value_324.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_329 = value_324.cells[value_328].get()
                                                                    value_330 = local_t2p_l2797_785b1071ba_310
                                                                    value_331 = value_329 > value_330
                                                                    value_322 = value_331
                                                                value_332 = value_322
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_332:
                                                                break
                                                            try:
                                                                try:
                                                                    value_333 = local_t2p_l2798_e115780eee_318
                                                                    value_334 = value_333 - 1.0
                                                                    local_t2p_l2798_e115780eee_318 = value_334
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
                                                    with _roots.heap.statement_context:
                                                        value_335 = local_t2p_l2792_6d9003f2f5_280.get()
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = _Cell(value_335)
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = local_t2p_l2794_0ab71f0033_285.get()
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = _Cell(value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = local_t2p_l2798_e115780eee_318
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = local_t2p_l2796_53cb465322_306
                                                        value_342 = _Cell(value_341)
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = local_t2p_l2797_785b1071ba_310
                                                        value_344 = _Cell(value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_insertAt_325711____12d5132d4a(state, value_336, value_338, value_340, value_342, value_344)
                                                else:
                                                    pass
                                        value_297()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_346():
                                            nonlocal local_t2p_l2795_9ff50ed9f5_286
                                            try:
                                                value_347 = local_t2p_l2795_9ff50ed9f5_286
                                                value_348 = value_347 + 1.0
                                                local_t2p_l2795_9ff50ed9f5_286 = value_348
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_346()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2799_5083a3a16b_348 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_350 = local_t2p_l2799_5083a3a16b_348
                                        value_351 = local_t2p_l2792_6d9003f2f5_280.get()
                                        if value_351 is None:
                                            raise PortableFault(1, None)
                                        value_352 = value_351.get()
                                        value_353 = len(value_352.cells)
                                        value_354 = int(value_353) & ((1 << 64) - 1)
                                        value_355 = float(value_354)
                                        value_356 = value_350 < value_355
                                        value_357 = value_356
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_357:
                                        break
                                    try:
                                        def value_358():
                                            nonlocal local_t2p_l2799_5083a3a16b_348
                                            with _roots.heap.statement_context:
                                                value_359 = local_t2p_l2773_6a20345c5f_6.get()
                                                _stmt_stack[-1].append(value_359)
                                                if value_359 is None:
                                                    raise PortableFault(1, None)
                                                value_360 = value_359.get()
                                                _stmt_stack[-1].append(value_360)
                                                value_361 = local_t2p_l2792_6d9003f2f5_280.get()
                                                _stmt_stack[-1].append(value_361)
                                                if value_361 is None:
                                                    raise PortableFault(1, None)
                                                value_362 = value_361.get()
                                                _stmt_stack[-1].append(value_362)
                                                value_363 = local_t2p_l2799_5083a3a16b_348
                                                value_364 = value_363
                                                if math.isnan(value_364):
                                                    value_364 = 0
                                                elif math.isinf(value_364):
                                                    value_364 = ((1 << 64) - 1) if value_364 > 0 else 0
                                                else:
                                                    value_364 = int(value_364)
                                                value_365 = int(value_364) & ((1 << 64) - 1)
                                                if value_365 < 0 or value_365 >= len(value_362.cells):
                                                    raise PortableFault(1, None)
                                                value_366 = value_362.cells[value_365].get()
                                                value_367 = value_360.capacity
                                                try:
                                                    value_360.cells.append(_Cell(value_366))
                                                    value_368 = len(value_360.cells)
                                                    value_360.capacity = value_367 if value_368 <= value_367 else max(value_368, max(1, value_367 * 2))
                                                    if value_360.capacity != value_367:
                                                        value_360.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_358()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_369():
                                            nonlocal local_t2p_l2799_5083a3a16b_348
                                            try:
                                                value_370 = local_t2p_l2799_5083a3a16b_348
                                                value_371 = value_370 + 1.0
                                                local_t2p_l2799_5083a3a16b_348 = value_371
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_369()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2800_89ff6f3a56_371 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_373 = local_t2p_l2800_89ff6f3a56_371
                                        value_374 = local_t2p_l2780_f94fce7664_108.get()
                                        if value_374.tag != 30:
                                            raise PortableFault(1, None)
                                        value_375 = value_374.cells[0].get()
                                        if value_375 is None:
                                            raise PortableFault(1, None)
                                        value_376 = value_375.get()
                                        value_377 = len(value_376.cells)
                                        value_378 = int(value_377) & ((1 << 64) - 1)
                                        value_379 = float(value_378)
                                        value_380 = value_373 < value_379
                                        value_381 = value_380
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_381:
                                        break
                                    try:
                                        def value_382():
                                            nonlocal local_t2p_l2800_89ff6f3a56_371
                                            try:
                                                value_383 = local_t2p_l2780_f94fce7664_108.get()
                                                if value_383.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_384 = value_383.cells[0].get()
                                                if value_384 is None:
                                                    raise PortableFault(1, None)
                                                value_385 = value_384.get()
                                                value_386 = local_t2p_l2800_89ff6f3a56_371
                                                value_387 = value_386
                                                if math.isnan(value_387):
                                                    value_387 = 0
                                                elif math.isinf(value_387):
                                                    value_387 = ((1 << 64) - 1) if value_387 > 0 else 0
                                                else:
                                                    value_387 = int(value_387)
                                                value_388 = int(value_387) & ((1 << 64) - 1)
                                                if value_388 < 0 or value_388 >= len(value_385.cells):
                                                    raise PortableFault(1, None)
                                                value_389 = value_385.cells[value_388].get()
                                                if value_389 is None:
                                                    raise PortableFault(1, None)
                                                value_390 = value_389.get()
                                                value_391 = (value_390._fields[0].get() if value_390._addressed & (1 << 0) else value_390._fields[0])
                                                local_t2p_l2801_c641143c4d_391 = value_391
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_393 = local_t2p_l2801_c641143c4d_391
                                                value_394 = _Cell(value_393)
                                                _stmt_stack[-1].append(value_394)
                                                value_395 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_394)
                                                value_396 = value_395 < 0.0
                                                if value_396:
                                                    with _roots.heap.statement_context:
                                                        value_397 = local_t2p_l2773_6a20345c5f_6.get()
                                                        _stmt_stack[-1].append(value_397)
                                                        if value_397 is None:
                                                            raise PortableFault(1, None)
                                                        value_398 = value_397.get()
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = local_t2p_l2801_c641143c4d_391
                                                        value_400 = value_398.capacity
                                                        try:
                                                            value_398.cells.append(_Cell(value_399))
                                                            value_401 = len(value_398.cells)
                                                            value_398.capacity = value_400 if value_401 <= value_400 else max(value_401, max(1, value_400 * 2))
                                                            if value_398.capacity != value_400:
                                                                value_398.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_382()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_402():
                                            nonlocal local_t2p_l2800_89ff6f3a56_371
                                            try:
                                                value_403 = local_t2p_l2800_89ff6f3a56_371
                                                value_404 = value_403 + 1.0
                                                local_t2p_l2800_89ff6f3a56_371 = value_404
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_402()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_405 = local_t2p_l2773_6a20345c5f_6.get()
                            _roots.operands[0].append(value_405)
                            return value_405
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_406 = _Vector([], 0)
                        local_t2p_l2802_7dd8cf4d89_406 = _roots.bind(_Cell(value_406))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_408 = _roots.keep(local_t2p_l2802_7dd8cf4d89_406)
                    value_409 = value_408
                local_t2p_l2803_0569d49b4d_409 = _roots.bind(_Cell(value_409))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_411 = _Vector([], 0)
                        local_t2p_l2804_adede86484_411 = _roots.bind(_Cell(value_411))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_413 = _roots.keep(local_t2p_l2804_adede86484_411)
                    value_414 = value_413
                local_t2p_l2805_e6992b8e8d_414 = _roots.bind(_Cell(value_414))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_416 = _Vector([], 0)
                        local_t2p_l2806_5ddb714e46_416 = _roots.bind(_Cell(value_416))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_418 = _roots.keep(local_t2p_l2806_5ddb714e46_416)
                    value_419 = value_418
                local_t2p_l2807_c88bc5687f_419 = _roots.bind(_Cell(value_419))
            except (_Return, _Thrown) as _stmt_error:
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
                value_421 = local_t2p_l2780_f94fce7664_108.get()
                _stmt_stack[-1].append(value_421)
                value_422 = _storage._read_tag_1ace6f09ebc9cd(value_421, _roots.operands[-1])
                value_423 = value_422 == 3
                if value_423:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l2808_bf6e59b581_423 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_425 = local_t2p_l2808_bf6e59b581_423
                                    value_426 = local_t2p_l2780_f94fce7664_108.get()
                                    if value_426.tag != 3:
                                        raise PortableFault(1, None)
                                    value_427 = value_426.cells[0].get()
                                    if value_427 is None:
                                        raise PortableFault(1, None)
                                    value_428 = value_427.get()
                                    value_429 = len(value_428.cells)
                                    value_430 = int(value_429) & ((1 << 64) - 1)
                                    value_431 = float(value_430)
                                    value_432 = value_425 < value_431
                                    value_433 = value_432
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_433:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_434 = local_t2p_l2780_f94fce7664_108.get()
                                        _stmt_stack[-1].append(value_434)
                                        if value_434.tag != 3:
                                            raise PortableFault(1, None)
                                        value_435 = value_434.cells[1].get()
                                        _stmt_stack[-1].append(value_435)
                                        if value_435 is None:
                                            raise PortableFault(1, None)
                                        value_436 = value_435.get()
                                        _stmt_stack[-1].append(value_436)
                                        value_437 = local_t2p_l2808_bf6e59b581_423
                                        value_438 = value_437
                                        if math.isnan(value_438):
                                            value_438 = 0
                                        elif math.isinf(value_438):
                                            value_438 = ((1 << 64) - 1) if value_438 > 0 else 0
                                        else:
                                            value_438 = int(value_438)
                                        value_439 = int(value_438) & ((1 << 64) - 1)
                                        if value_439 < 0 or value_439 >= len(value_436.cells):
                                            raise PortableFault(1, None)
                                        value_440 = value_436.cells[value_439].get()
                                        if value_440:
                                            def value_441():
                                                nonlocal local_t2p_l2808_bf6e59b581_423
                                                with _roots.heap.statement_context:
                                                    value_442 = local_t2p_l2803_0569d49b4d_409.get()
                                                    _stmt_stack[-1].append(value_442)
                                                    if value_442 is None:
                                                        raise PortableFault(1, None)
                                                    value_443 = value_442.get()
                                                    _stmt_stack[-1].append(value_443)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_444 = local_t2p_l2808_bf6e59b581_423
                                                            local_t2p_l2809_0debf99127_444 = value_444
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_446 = local_t2p_l2809_0debf99127_444
                                                        value_447 = value_446 == 0.0
                                                        if value_447:
                                                            value_448 = "0"
                                                        else:
                                                            value_449 = local_t2p_l2809_0debf99127_444
                                                            value_450 = _roots.keep(_t2p_float_text(value_449, 64, "Decimal"))
                                                            value_448 = value_450
                                                        value_451 = _roots.keep(value_448)
                                                    value_452 = value_451 + ""
                                                    value_453 = "" + value_452
                                                    value_454 = value_443.capacity
                                                    try:
                                                        value_443.cells.append(_Cell(value_453))
                                                        value_455 = len(value_443.cells)
                                                        value_443.capacity = value_454 if value_455 <= value_454 else max(value_455, max(1, value_454 * 2))
                                                        if value_443.capacity != value_454:
                                                            value_443.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_456 = local_t2p_l2807_c88bc5687f_419.get()
                                                    _stmt_stack[-1].append(value_456)
                                                    if value_456 is None:
                                                        raise PortableFault(1, None)
                                                    value_457 = value_456.get()
                                                    _stmt_stack[-1].append(value_457)
                                                    value_458 = local_t2p_l2808_bf6e59b581_423
                                                    value_459 = value_457.capacity
                                                    try:
                                                        value_457.cells.append(_Cell(value_458))
                                                        value_460 = len(value_457.cells)
                                                        value_457.capacity = value_459 if value_460 <= value_459 else max(value_460, max(1, value_459 * 2))
                                                        if value_457.capacity != value_459:
                                                            value_457.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_441()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_461 = local_t2p_l2808_bf6e59b581_423
                                        value_462 = value_461 + 1.0
                                        local_t2p_l2808_bf6e59b581_423 = value_462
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
                value_463 = local_t2p_l2780_f94fce7664_108.get()
                _stmt_stack[-1].append(value_463)
                value_464 = _storage._read_tag_1ace6f09ebc9cd(value_463, _roots.operands[-1])
                value_465 = value_464 == 33
                if value_465:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l2810_ed32808df7_465 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_467 = local_t2p_l2810_ed32808df7_465
                                    value_468 = local_t2p_l2780_f94fce7664_108.get()
                                    if value_468.tag != 33:
                                        raise PortableFault(1, None)
                                    value_469 = value_468.cells[0].get()
                                    if value_469 is None:
                                        raise PortableFault(1, None)
                                    value_470 = value_469.get()
                                    value_471 = (value_470._fields[2].get() if value_470._addressed & (1 << 2) else value_470._fields[2])
                                    value_472 = value_467 < value_471
                                    value_473 = value_472
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_473:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_474 = local_t2p_l2803_0569d49b4d_409.get()
                                        _stmt_stack[-1].append(value_474)
                                        if value_474 is None:
                                            raise PortableFault(1, None)
                                        value_475 = value_474.get()
                                        _stmt_stack[-1].append(value_475)
                                        def value_476():
                                            nonlocal local_t2p_l2810_ed32808df7_465
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_477 = local_t2p_l2810_ed32808df7_465
                                                    local_t2p_l2811_8f06773cca_477 = value_477
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_479 = local_t2p_l2811_8f06773cca_477
                                                value_480 = value_479 == 0.0
                                                if value_480:
                                                    value_481 = "0"
                                                else:
                                                    value_482 = local_t2p_l2811_8f06773cca_477
                                                    value_483 = _roots.keep(_t2p_float_text(value_482, 64, "Decimal"))
                                                    value_481 = value_483
                                                value_484 = _roots.keep(value_481)
                                            return value_484
                                        value_485 = _roots.keep(value_476())
                                        value_486 = value_485 + ""
                                        value_487 = "" + value_486
                                        value_488 = value_475.capacity
                                        try:
                                            value_475.cells.append(_Cell(value_487))
                                            value_489 = len(value_475.cells)
                                            value_475.capacity = value_488 if value_489 <= value_488 else max(value_489, max(1, value_488 * 2))
                                            if value_475.capacity != value_488:
                                                value_475.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_490 = local_t2p_l2807_c88bc5687f_419.get()
                                        _stmt_stack[-1].append(value_490)
                                        if value_490 is None:
                                            raise PortableFault(1, None)
                                        value_491 = value_490.get()
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = local_t2p_l2810_ed32808df7_465
                                        value_493 = value_491.capacity
                                        try:
                                            value_491.cells.append(_Cell(value_492))
                                            value_494 = len(value_491.cells)
                                            value_491.capacity = value_493 if value_494 <= value_493 else max(value_494, max(1, value_493 * 2))
                                            if value_491.capacity != value_493:
                                                value_491.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_495 = local_t2p_l2810_ed32808df7_465
                                        value_496 = value_495 + 1.0
                                        local_t2p_l2810_ed32808df7_465 = value_496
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
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2812_10c0989933_496 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_498 = local_t2p_l2812_10c0989933_496
                            value_499 = local_t2p_l2779_f1688a00a4_103
                            if value_499 is None:
                                raise PortableFault(1, None)
                            value_500 = value_499.get()
                            value_501 = (value_500._fields[3].get() if value_500._addressed & (1 << 3) else value_500._fields[3])
                            if value_501 is None:
                                raise PortableFault(1, None)
                            value_502 = value_501.get()
                            value_503 = len(value_502.cells)
                            value_504 = int(value_503) & ((1 << 64) - 1)
                            value_505 = float(value_504)
                            value_506 = value_498 < value_505
                            value_507 = value_506
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_507:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_508 = local_t2p_l2779_f1688a00a4_103
                                    if value_508 is None:
                                        raise PortableFault(1, None)
                                    value_509 = value_508.get()
                                    value_510 = (value_509._fields[3].get() if value_509._addressed & (1 << 3) else value_509._fields[3])
                                    if value_510 is None:
                                        raise PortableFault(1, None)
                                    value_511 = value_510.get()
                                    value_512 = local_t2p_l2812_10c0989933_496
                                    value_513 = value_512
                                    if math.isnan(value_513):
                                        value_513 = 0
                                    elif math.isinf(value_513):
                                        value_513 = ((1 << 64) - 1) if value_513 > 0 else 0
                                    else:
                                        value_513 = int(value_513)
                                    value_514 = int(value_513) & ((1 << 64) - 1)
                                    if value_514 < 0 or value_514 >= len(value_511.cells):
                                        raise PortableFault(1, None)
                                    value_515 = value_511.cells[value_514].get()
                                    local_t2p_l2813_0e06b263a7_515 = _roots.bind(_Cell(value_515))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_517 = local_t2p_l2813_0e06b263a7_515.get()
                                    _stmt_stack[-1].append(value_517)
                                    if value_517 is None:
                                        raise PortableFault(1, None)
                                    value_518 = value_517.get()
                                    _stmt_stack[-1].append(value_518)
                                    value_519 = (value_518._fields[0].get() if value_518._addressed & (1 << 0) else value_518._fields[0])
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = value_519.tag
                                    value_521 = value_520 == 4
                                    value_522 = value_521
                                    if value_521:
                                        value_523 = local_t2p_l2813_0e06b263a7_515.get()
                                        _stmt_stack[-1].append(value_523)
                                        if value_523 is None:
                                            raise PortableFault(1, None)
                                        value_524 = value_523.get()
                                        _stmt_stack[-1].append(value_524)
                                        value_525 = (value_524._fields[5].get() if value_524._addressed & (1 << 5) else value_524._fields[5])
                                        value_526 = value_525
                                        if not value_525:
                                            value_527 = local_t2p_l2771_750fd8f00f_1.get()
                                            value_528 = not (value_527)
                                            value_526 = value_528
                                        value_522 = value_526
                                    if value_522:
                                        def value_529():
                                            nonlocal local_t2p_l2812_10c0989933_496
                                            _stmt_stack.append([])
                                            try:
                                                value_530 = local_t2p_l2813_0e06b263a7_515.get()
                                                _stmt_stack[-1].append(value_530)
                                                if value_530 is None:
                                                    raise PortableFault(1, None)
                                                value_531 = value_530.get()
                                                _stmt_stack[-1].append(value_531)
                                                value_532 = (value_531._fields[0].get() if value_531._addressed & (1 << 0) else value_531._fields[0])
                                                _stmt_stack[-1].append(value_532)
                                                if value_532.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_533 = value_532._read(0)
                                                value_534 = _Cell(value_533)
                                                _stmt_stack[-1].append(value_534)
                                                value_535 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_534)
                                                local_t2p_l2814_3423e72b97_535 = value_535
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_537 = local_t2p_l2814_3423e72b97_535
                                                value_538 = value_537 >= 0.0
                                                value_539 = value_538
                                                if value_538:
                                                    value_540 = local_t2p_l2780_f94fce7664_108.get()
                                                    _stmt_stack[-1].append(value_540)
                                                    value_541 = _storage._read_tag_1ace6f09ebc9cd(value_540, _roots.operands[-1])
                                                    value_542 = value_541 == 3
                                                    value_543 = value_542
                                                    if value_542:
                                                        value_544 = local_t2p_l2814_3423e72b97_535
                                                        value_545 = local_t2p_l2780_f94fce7664_108.get()
                                                        _stmt_stack[-1].append(value_545)
                                                        if value_545.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_546 = value_545.cells[0].get()
                                                        _stmt_stack[-1].append(value_546)
                                                        if value_546 is None:
                                                            raise PortableFault(1, None)
                                                        value_547 = value_546.get()
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = len(value_547.cells)
                                                        value_549 = int(value_548) & ((1 << 64) - 1)
                                                        value_550 = float(value_549)
                                                        value_551 = value_544 < value_550
                                                        value_543 = value_551
                                                    value_552 = value_543
                                                    if value_543:
                                                        value_553 = local_t2p_l2780_f94fce7664_108.get()
                                                        _stmt_stack[-1].append(value_553)
                                                        if value_553.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_554 = value_553.cells[1].get()
                                                        _stmt_stack[-1].append(value_554)
                                                        if value_554 is None:
                                                            raise PortableFault(1, None)
                                                        value_555 = value_554.get()
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = local_t2p_l2814_3423e72b97_535
                                                        value_557 = value_556
                                                        if math.isnan(value_557):
                                                            value_557 = 0
                                                        elif math.isinf(value_557):
                                                            value_557 = ((1 << 64) - 1) if value_557 > 0 else 0
                                                        else:
                                                            value_557 = int(value_557)
                                                        value_558 = int(value_557) & ((1 << 64) - 1)
                                                        if value_558 < 0 or value_558 >= len(value_555.cells):
                                                            raise PortableFault(1, None)
                                                        value_559 = value_555.cells[value_558].get()
                                                        value_552 = value_559
                                                    value_560 = not (value_552)
                                                    value_539 = value_560
                                                if value_539:
                                                    try:
                                                        value_561 = local_t2p_l2807_c88bc5687f_419.get()
                                                        if value_561 is None:
                                                            raise PortableFault(1, None)
                                                        value_562 = value_561.get()
                                                        value_563 = len(value_562.cells)
                                                        value_564 = int(value_563) & ((1 << 64) - 1)
                                                        value_565 = float(value_564)
                                                        local_t2p_l2815_762c15c3b1_565 = value_565
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_567 = local_t2p_l2815_762c15c3b1_565
                                                                value_568 = value_567 > 0.0
                                                                value_569 = value_568
                                                                if value_568:
                                                                    value_570 = local_t2p_l2807_c88bc5687f_419.get()
                                                                    if value_570 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_571 = value_570.get()
                                                                    value_572 = local_t2p_l2815_762c15c3b1_565
                                                                    value_573 = value_572 - 1.0
                                                                    value_574 = value_573
                                                                    if math.isnan(value_574):
                                                                        value_574 = 0
                                                                    elif math.isinf(value_574):
                                                                        value_574 = ((1 << 64) - 1) if value_574 > 0 else 0
                                                                    else:
                                                                        value_574 = int(value_574)
                                                                    value_575 = int(value_574) & ((1 << 64) - 1)
                                                                    if value_575 < 0 or value_575 >= len(value_571.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_576 = value_571.cells[value_575].get()
                                                                    value_577 = local_t2p_l2814_3423e72b97_535
                                                                    value_578 = value_576 > value_577
                                                                    value_569 = value_578
                                                                value_579 = value_569
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_579:
                                                                break
                                                            try:
                                                                try:
                                                                    value_580 = local_t2p_l2815_762c15c3b1_565
                                                                    value_581 = value_580 - 1.0
                                                                    local_t2p_l2815_762c15c3b1_565 = value_581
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
                                                    with _roots.heap.statement_context:
                                                        value_582 = local_t2p_l2803_0569d49b4d_409.get()
                                                        _stmt_stack[-1].append(value_582)
                                                        value_583 = _Cell(value_582)
                                                        _stmt_stack[-1].append(value_583)
                                                        value_584 = local_t2p_l2807_c88bc5687f_419.get()
                                                        _stmt_stack[-1].append(value_584)
                                                        value_585 = _Cell(value_584)
                                                        _stmt_stack[-1].append(value_585)
                                                        value_586 = local_t2p_l2815_762c15c3b1_565
                                                        value_587 = _Cell(value_586)
                                                        _stmt_stack[-1].append(value_587)
                                                        value_588 = local_t2p_l2813_0e06b263a7_515.get()
                                                        _stmt_stack[-1].append(value_588)
                                                        if value_588 is None:
                                                            raise PortableFault(1, None)
                                                        value_589 = value_588.get()
                                                        _stmt_stack[-1].append(value_589)
                                                        value_590 = (value_589._fields[0].get() if value_589._addressed & (1 << 0) else value_589._fields[0])
                                                        _stmt_stack[-1].append(value_590)
                                                        if value_590.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_591 = value_590._read(0)
                                                        value_592 = _Cell(value_591)
                                                        _stmt_stack[-1].append(value_592)
                                                        value_593 = local_t2p_l2814_3423e72b97_535
                                                        value_594 = _Cell(value_593)
                                                        _stmt_stack[-1].append(value_594)
                                                        value_595 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_insertAt_325711____12d5132d4a(state, value_583, value_585, value_587, value_592, value_594)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_596 = local_t2p_l2814_3423e72b97_535
                                                        value_597 = value_596 < 0.0
                                                        value_598 = value_597
                                                        if value_597:
                                                            value_599 = local_t2p_l2780_f94fce7664_108.get()
                                                            _stmt_stack[-1].append(value_599)
                                                            value_600 = _storage._read_tag_1ace6f09ebc9cd(value_599, _roots.operands[-1])
                                                            value_601 = value_600 == 3
                                                            value_602 = value_601
                                                            if value_601:
                                                                value_603 = local_t2p_l2813_0e06b263a7_515.get()
                                                                _stmt_stack[-1].append(value_603)
                                                                if value_603 is None:
                                                                    raise PortableFault(1, None)
                                                                value_604 = value_603.get()
                                                                _stmt_stack[-1].append(value_604)
                                                                value_605 = (value_604._fields[0].get() if value_604._addressed & (1 << 0) else value_604._fields[0])
                                                                _stmt_stack[-1].append(value_605)
                                                                if value_605.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_606 = value_605._read(0)
                                                                value_607 = value_606 == "length"
                                                                value_602 = value_607
                                                            value_608 = not (value_602)
                                                            value_598 = value_608
                                                        if value_598:
                                                            with _roots.heap.statement_context:
                                                                value_609 = local_t2p_l2805_e6992b8e8d_414.get()
                                                                _stmt_stack[-1].append(value_609)
                                                                if value_609 is None:
                                                                    raise PortableFault(1, None)
                                                                value_610 = value_609.get()
                                                                _stmt_stack[-1].append(value_610)
                                                                value_611 = local_t2p_l2813_0e06b263a7_515.get()
                                                                _stmt_stack[-1].append(value_611)
                                                                if value_611 is None:
                                                                    raise PortableFault(1, None)
                                                                value_612 = value_611.get()
                                                                _stmt_stack[-1].append(value_612)
                                                                value_613 = (value_612._fields[0].get() if value_612._addressed & (1 << 0) else value_612._fields[0])
                                                                _stmt_stack[-1].append(value_613)
                                                                if value_613.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_614 = value_613._read(0)
                                                                value_615 = value_610.capacity
                                                                try:
                                                                    value_610.cells.append(_Cell(value_614))
                                                                    value_616 = len(value_610.cells)
                                                                    value_610.capacity = value_615 if value_616 <= value_615 else max(value_616, max(1, value_615 * 2))
                                                                    if value_610.capacity != value_615:
                                                                        value_610.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                        value_529()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_617 = local_t2p_l2812_10c0989933_496
                                value_618 = value_617 + 1.0
                                local_t2p_l2812_10c0989933_496 = value_618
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
                    local_t2p_l2816_2b9d7cce37_618 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_620 = local_t2p_l2816_2b9d7cce37_618
                            value_621 = local_t2p_l2803_0569d49b4d_409.get()
                            if value_621 is None:
                                raise PortableFault(1, None)
                            value_622 = value_621.get()
                            value_623 = len(value_622.cells)
                            value_624 = int(value_623) & ((1 << 64) - 1)
                            value_625 = float(value_624)
                            value_626 = value_620 < value_625
                            value_627 = value_626
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_627:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_628 = local_t2p_l2773_6a20345c5f_6.get()
                                _stmt_stack[-1].append(value_628)
                                if value_628 is None:
                                    raise PortableFault(1, None)
                                value_629 = value_628.get()
                                _stmt_stack[-1].append(value_629)
                                value_630 = local_t2p_l2803_0569d49b4d_409.get()
                                _stmt_stack[-1].append(value_630)
                                if value_630 is None:
                                    raise PortableFault(1, None)
                                value_631 = value_630.get()
                                _stmt_stack[-1].append(value_631)
                                value_632 = local_t2p_l2816_2b9d7cce37_618
                                value_633 = value_632
                                if math.isnan(value_633):
                                    value_633 = 0
                                elif math.isinf(value_633):
                                    value_633 = ((1 << 64) - 1) if value_633 > 0 else 0
                                else:
                                    value_633 = int(value_633)
                                value_634 = int(value_633) & ((1 << 64) - 1)
                                if value_634 < 0 or value_634 >= len(value_631.cells):
                                    raise PortableFault(1, None)
                                value_635 = value_631.cells[value_634].get()
                                value_636 = value_629.capacity
                                try:
                                    value_629.cells.append(_Cell(value_635))
                                    value_637 = len(value_629.cells)
                                    value_629.capacity = value_636 if value_637 <= value_636 else max(value_637, max(1, value_636 * 2))
                                    if value_629.capacity != value_636:
                                        value_629.owner = object()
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
                                value_638 = local_t2p_l2816_2b9d7cce37_618
                                value_639 = value_638 + 1.0
                                local_t2p_l2816_2b9d7cce37_618 = value_639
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
                value_640 = local_t2p_l2771_750fd8f00f_1.get()
                value_641 = not (value_640)
                value_642 = value_641
                if value_641:
                    value_643 = local_t2p_l2780_f94fce7664_108.get()
                    _stmt_stack[-1].append(value_643)
                    value_644 = _storage._read_tag_1ace6f09ebc9cd(value_643, _roots.operands[-1])
                    value_645 = value_644 == 3
                    value_642 = value_645
                if value_642:
                    _stmt_stack.append([])
                    try:
                        value_646 = local_t2p_l2773_6a20345c5f_6.get()
                        _stmt_stack[-1].append(value_646)
                        if value_646 is None:
                            raise PortableFault(1, None)
                        value_647 = value_646.get()
                        _stmt_stack[-1].append(value_647)
                        value_648 = value_647.capacity
                        try:
                            value_647.cells.append(_Cell("length"))
                            value_649 = len(value_647.cells)
                            value_647.capacity = value_648 if value_649 <= value_648 else max(value_649, max(1, value_648 * 2))
                            if value_647.capacity != value_648:
                                value_647.owner = object()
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
                try:
                    local_t2p_l2817_95189fc10e_649 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_651 = local_t2p_l2817_95189fc10e_649
                            value_652 = local_t2p_l2805_e6992b8e8d_414.get()
                            if value_652 is None:
                                raise PortableFault(1, None)
                            value_653 = value_652.get()
                            value_654 = len(value_653.cells)
                            value_655 = int(value_654) & ((1 << 64) - 1)
                            value_656 = float(value_655)
                            value_657 = value_651 < value_656
                            value_658 = value_657
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_658:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_659 = local_t2p_l2773_6a20345c5f_6.get()
                                _stmt_stack[-1].append(value_659)
                                if value_659 is None:
                                    raise PortableFault(1, None)
                                value_660 = value_659.get()
                                _stmt_stack[-1].append(value_660)
                                value_661 = local_t2p_l2805_e6992b8e8d_414.get()
                                _stmt_stack[-1].append(value_661)
                                if value_661 is None:
                                    raise PortableFault(1, None)
                                value_662 = value_661.get()
                                _stmt_stack[-1].append(value_662)
                                value_663 = local_t2p_l2817_95189fc10e_649
                                value_664 = value_663
                                if math.isnan(value_664):
                                    value_664 = 0
                                elif math.isinf(value_664):
                                    value_664 = ((1 << 64) - 1) if value_664 > 0 else 0
                                else:
                                    value_664 = int(value_664)
                                value_665 = int(value_664) & ((1 << 64) - 1)
                                if value_665 < 0 or value_665 >= len(value_662.cells):
                                    raise PortableFault(1, None)
                                value_666 = value_662.cells[value_665].get()
                                value_667 = value_660.capacity
                                try:
                                    value_660.cells.append(_Cell(value_666))
                                    value_668 = len(value_660.cells)
                                    value_660.capacity = value_667 if value_668 <= value_667 else max(value_668, max(1, value_667 * 2))
                                    if value_660.capacity != value_667:
                                        value_660.owner = object()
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
                                value_669 = local_t2p_l2817_95189fc10e_649
                                value_670 = value_669 + 1.0
                                local_t2p_l2817_95189fc10e_649 = value_670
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
                value_671 = local_t2p_l2773_6a20345c5f_6.get()
                _roots.operands[0].append(value_671)
                return value_671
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

_linked_fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259 = False
def fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259(state, local_t2p_l2818_1ece93c328_0, local_t2p_l2819_d2f4277c5f_1, local_t2p_l2820_10ff7550bc_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259"
    global _linked_fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownEnumerable_320580____c2da526259 = True
    with state._heap.frame(state, (local_t2p_l2818_1ece93c328_0, local_t2p_l2819_d2f4277c5f_1, local_t2p_l2820_10ff7550bc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2818_1ece93c328_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2819_d2f4277c5f_1.get()
                value_7 = value_6
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                state._heap.poll()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2820_10ff7550bc_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, value_5, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412 = False
def fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412(state, local_t2p_l2880_e3fd7a56c0_0, local_t2p_l2881_34a726802b_1):
    "Generated function: fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412"
    global _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412 = True
    with state._heap.frame(state, (local_t2p_l2880_e3fd7a56c0_0, local_t2p_l2881_34a726802b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2881_34a726802b_1.get()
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
                local_t2p_l2882_d7691964a6_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2882_d7691964a6_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2881_34a726802b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2883_26a18b66a6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2883_26a18b66a6_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2883_26a18b66a6_13
                value_16 = value_15.tag
                value_17 = value_16 != 7
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l2883_26a18b66a6_13
                    value_20 = value_19.tag
                    value_21 = value_20 != 1
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l2883_26a18b66a6_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_prototypeArgumentFault_32_cd0d44f423(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l2882_d7691964a6_8
                value_26 = value_25.tag
                value_27 = value_26 != 7
                if value_27:
                    try:
                        value_28 = local_t2p_l2882_d7691964a6_8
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
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l2882_d7691964a6_8
                if value_29.tag != 7:
                    raise PortableFault(1, None)
                value_30 = value_29._read(0)
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._read_tag_1ace6f09ebc9cd(value_32, _roots.operands[-1])
                value_34 = value_33 == 1
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2880_e3fd7a56c0_0.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l2882_d7691964a6_8
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell("setPrototypeOf")
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxyFallback_246610____ec12aa05cf(state, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l2883_26a18b66a6_13
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _roots.keep(_Vector([value_41, value_43], 2))
                                local_t2p_l2884_5eae0c7da6_44 = _roots.bind(_Cell(value_44))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = _roots.keep(local_t2p_l2884_5eae0c7da6_44)
                            value_47 = value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = fn_t2p_rt_core_ts_objectSetPrototypeOf_3264_744415e412(state, value_36, value_48)
                        _stmt_stack[-1].append(value_49)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = local_t2p_l2882_d7691964a6_8
                        _roots.operands[0].append(value_50)
                        return value_50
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
                value_51 = local_t2p_l2882_d7691964a6_8
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l2883_26a18b66a6_13
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_55, value_57)
                if value_58:
                    try:
                        value_59 = local_t2p_l2882_d7691964a6_8
                        _roots.operands[0].append(value_59)
                        return value_59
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
                value_60 = local_t2p_l2882_d7691964a6_8
                if value_60.tag != 7:
                    raise PortableFault(1, None)
                value_61 = value_60._read(0)
                _stmt_stack[-1].append(value_61)
                value_62 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _reference_identity(value_61) == _reference_identity(value_62)
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = _Cell("Immutable prototype object 'Object.prototype' cannot have their prototype set")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_64)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l2882_d7691964a6_8
                if value_66.tag != 7:
                    raise PortableFault(1, None)
                value_67 = value_66._read(0)
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[5].get() if value_68._addressed & (1 << 5) else value_68._fields[5])
                _stmt_stack[-1].append(value_69)
                value_70 = _storage._read_tag_1ace6f09ebc9cd(value_69, _roots.operands[-1])
                value_71 = value_70 == 35
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = _Cell("Immutable prototype object '#<Window>' cannot have their prototype set")
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
                    except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l2882_d7691964a6_8
                if value_74.tag != 7:
                    raise PortableFault(1, None)
                value_75 = value_74._read(0)
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[5].get() if value_76._addressed & (1 << 5) else value_76._fields[5])
                _stmt_stack[-1].append(value_77)
                value_78 = _storage._read_tag_1ace6f09ebc9cd(value_77, _roots.operands[-1])
                value_79 = value_78 == 36
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = _Cell("Immutable prototype object '#<EventTarget>' cannot have their prototype set")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        _roots.operands[0].append(value_81)
                        return value_81
                    except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l2882_d7691964a6_8
                if value_82.tag != 7:
                    raise PortableFault(1, None)
                value_83 = value_82._read(0)
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = (value_84._fields[8].get() if value_84._addressed & (1 << 8) else value_84._fields[8])
                value_86 = not (value_85)
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l2882_d7691964a6_8
                        if value_87.tag != 7:
                            raise PortableFault(1, None)
                        value_88 = value_87._read(0)
                        _stmt_stack[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[5].get() if value_89._addressed & (1 << 5) else value_89._fields[5])
                        _stmt_stack[-1].append(value_90)
                        value_91 = _storage._read_tag_1ace6f09ebc9cd(value_90, _roots.operands[-1])
                        value_92 = value_91 == 30
                        if value_92:
                            value_93 = "[object Module] is not extensible"
                        else:
                            value_93 = "#<Object> is not extensible"
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_94)
                        _stmt_stack[-1].append(value_95)
                        _roots.operands[0].append(value_95)
                        return value_95
                    except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l2883_26a18b66a6_13
                local_t2p_l2885_8148a133b5_96 = _roots.bind(_Cell(value_96))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_98 = local_t2p_l2885_8148a133b5_96.get()
                        value_99 = value_98.tag
                        value_100 = value_99 == 7
                        value_101 = value_100
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_101:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_102 = local_t2p_l2885_8148a133b5_96.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l2882_d7691964a6_8
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_103, value_105)
                            if value_106:
                                _stmt_stack.append([])
                                try:
                                    value_107 = _Cell("Cyclic __proto__ value")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    _roots.operands[0].append(value_108)
                                    return value_108
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_109 = local_t2p_l2885_8148a133b5_96.get()
                            _stmt_stack[-1].append(value_109)
                            if value_109.tag != 7:
                                raise PortableFault(1, None)
                            value_110 = value_109._read(0)
                            _stmt_stack[-1].append(value_110)
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = (value_111._fields[5].get() if value_111._addressed & (1 << 5) else value_111._fields[5])
                            _stmt_stack[-1].append(value_112)
                            value_113 = _storage._read_tag_1ace6f09ebc9cd(value_112, _roots.operands[-1])
                            value_114 = value_113 == 1
                            if value_114:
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
                            value_115 = local_t2p_l2885_8148a133b5_96.get()
                            _stmt_stack[-1].append(value_115)
                            if value_115.tag != 7:
                                raise PortableFault(1, None)
                            value_116 = value_115._read(0)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_117)
                            _stmt_stack[-1].append(value_118)
                            local_t2p_l2885_8148a133b5_96.value = value_118
                        except (_Return, _Thrown) as _stmt_error:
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
                value_119 = None
                try:
                    value_121 = local_t2p_l2882_d7691964a6_8
                    if value_121.tag != 7:
                        raise PortableFault(1, None)
                    value_122 = value_121._read(0)
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122.get()
                    value_120 = value_123
                except PortableFault as value_124:
                    value_119 = value_124
                    value_120 = None
                value_125 = local_t2p_l2883_26a18b66a6_13
                if value_119 is not None:
                    raise value_119
                value_120._cell(0).value = value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_126 = local_t2p_l2882_d7691964a6_8
                _roots.operands[0].append(value_126)
                return value_126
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

_linked_fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911 = False
def fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911(state, local_t2p_l3015_81ef16eec8_0, local_t2p_l3016_aaf11c3d60_1):
    "Generated function: fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911"
    global _linked_fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectFreeze_347191____4a71b2b911 = True
    with state._heap.frame(state, (local_t2p_l3015_81ef16eec8_0, local_t2p_l3016_aaf11c3d60_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3016_aaf11c3d60_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1(state, value_7)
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

_linked_fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d = False
def fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d(state, local_t2p_l3048_68c336cbfb_0, local_t2p_l3049_dcdd7e0113_1):
    "Generated function: fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d"
    global _linked_fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d, unit_232313f05355, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectFromEntries_349286__8d31f3bd6d = True
    with state._heap.frame(state, (local_t2p_l3048_68c336cbfb_0, local_t2p_l3049_dcdd7e0113_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3050_86be4d9a3c_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3050_86be4d9a3c_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3049_dcdd7e0113_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3051_03092fd97d_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                            value_14 = local_t2p_l3051_03092fd97d_10.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_15, value_16)
                            local_t2p_l3052_cdbf3e323d_17 = value_17
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_19 = local_t2p_l3052_cdbf3e323d_17
                                    value_20 = value_19 >= 0.0
                                    value_21 = value_20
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
                                            value_22 = local_t2p_l3051_03092fd97d_10.get()
                                            _stmt_stack[-1].append(value_22)
                                            value_23 = _Cell(value_22)
                                            _stmt_stack[-1].append(value_23)
                                            value_24 = local_t2p_l3052_cdbf3e323d_17
                                            value_25 = _Cell(value_24)
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_23, value_25)
                                            _stmt_stack[-1].append(value_26)
                                            local_t2p_l3053_64d5eaa8b0_26 = _roots.bind(_Cell(value_26))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_28 = local_t2p_l3053_64d5eaa8b0_26.get()
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = value_28.tag
                                            value_30 = value_29 != 7
                                            if value_30:
                                                def value_31():
                                                    nonlocal local_t2p_l3052_cdbf3e323d_17
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l3053_64d5eaa8b0_26.get()
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = value_32.tag
                                                        value_34 = value_33 == 6
                                                        if value_34:
                                                            value_36 = local_t2p_l3053_64d5eaa8b0_26.get()
                                                            _stmt_stack[-1].append(value_36)
                                                            if value_36.tag != 6:
                                                                raise PortableFault(1, None)
                                                            value_37 = value_36._read(0)
                                                            _stmt_stack[-1].append(value_37)
                                                            value_38 = _Cell(value_37)
                                                            _stmt_stack[-1].append(value_38)
                                                            value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSymbolText_115898____5a4f674e87(state, value_38)
                                                            value_35 = value_39
                                                        else:
                                                            value_40 = local_t2p_l3053_64d5eaa8b0_26.get()
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = _Cell(value_40)
                                                            _stmt_stack[-1].append(value_41)
                                                            value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_41)
                                                            value_35 = value_42
                                                        local_t2p_l3054_2469e94537_42 = value_35
                                                    with _roots.heap.statement_context:
                                                        value_44 = local_t2p_l3054_2469e94537_42
                                                        value_45 = value_44 + " is not an entry object"
                                                        value_46 = "Iterator value " + value_45
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        raise _Return(value_48)
                                                value_31()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = local_t2p_l3053_64d5eaa8b0_26.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell("0")
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l3055_d150929899_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l3055_d150929899_52)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_54 = local_t2p_l3053_64d5eaa8b0_26.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell("1")
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                                            _stmt_stack[-1].append(value_57)
                                            local_t2p_l3056_654241a421_57 = value_57
                                            _roots.scopes[-1].append(local_t2p_l3056_654241a421_57)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_59 = local_t2p_l3050_86be4d9a3c_3
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = local_t2p_l3055_d150929899_52
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = local_t2p_l3056_654241a421_57
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_60, value_64, value_66)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_68 = local_t2p_l3051_03092fd97d_10.get()
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = local_t2p_l3052_cdbf3e323d_17
                                            value_71 = value_70 + 1.0
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_69, value_72)
                                            local_t2p_l3052_cdbf3e323d_17 = value_73
                                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_13.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l3057_1f04b71e77_73 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_75 = local_t2p_l3051_03092fd97d_10.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = value_75.tag
                                    value_77 = value_76 == 7
                                    if value_77:
                                        def value_78():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_79 = local_t2p_l3051_03092fd97d_10.get()
                                                    if value_79.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79._read(0)
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.get()
                                                    value_82 = (value_81._fields[5].get() if value_81._addressed & (1 << 5) else value_81._fields[5])
                                                    value_83 = _storage._copy_1ace6f09ebc9cd(value_82, False)
                                                    local_t2p_l3058_393c50e273_83 = value_83
                                                    _roots.scopes[-1].append(local_t2p_l3058_393c50e273_83)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_85 = local_t2p_l3058_393c50e273_83
                                                    value_86 = _storage._read_tag_1ace6f09ebc9cd(value_85, _roots.operands[-1])
                                                    value_87 = value_86 == 26
                                                    if value_87:
                                                        try:
                                                            value_88 = None
                                                            try:
                                                                value_90 = local_t2p_l3058_393c50e273_83
                                                                if value_90.tag != 26:
                                                                    raise PortableFault(1, None)
                                                                value_91 = value_90.cells[0].get()
                                                                if value_91 is None:
                                                                    raise PortableFault(1, None)
                                                                value_92 = value_91.get()
                                                                value_89 = value_92
                                                            except PortableFault as value_93:
                                                                value_88 = value_93
                                                                value_89 = None
                                                            if value_88 is not None:
                                                                raise value_88
                                                            value_89._cell(3).value = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                        value_78()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_94 = None
                                    try:
                                        try:
                                            def value_96():
                                                _stmt_stack.append([])
                                                try:
                                                    value_97 = local_t2p_l3051_03092fd97d_10.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_98)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_96()
                                        except _Thrown as value_95:
                                            if value_95.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l3059_e17b1495a5_99 = _roots.bind(_Cell(value_95.value))
                                            else:
                                                raise
                                    except BaseException as value_95:
                                        value_94 = value_95
                                    if not isinstance(value_94, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_94):
                                                pass
                                        except BaseException as value_95:
                                            value_94 = value_95
                                    if value_94 is not None:
                                        raise value_94
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l3057_1f04b71e77_73.get()
                                    _stmt_stack[-1].append(value_101)
                                    raise _Thrown("_exception_e18b50ad06c684", value_101, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l3050_86be4d9a3c_3
                raise _Return(value_102)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c = False
def fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, local_t2p_l3173_821a3e4d8e_0, local_t2p_l3174_247a6b1ad1_1):
    "Generated function: fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c"
    global _linked_fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c = True
    with state._heap.frame(state, (local_t2p_l3173_821a3e4d8e_0, local_t2p_l3174_247a6b1ad1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3173_821a3e4d8e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("default")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3175_ddd25f9eec_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3175_ddd25f9eec_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3174_247a6b1ad1_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("default")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3176_6234fea182_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3176_6234fea182_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l3175_ddd25f9eec_6
                value_14 = value_13.tag
                value_15 = value_14 == 5
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l3176_6234fea182_11
                    value_18 = value_17.tag
                    value_19 = value_18 == 5
                    value_16 = value_19
                if value_16:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l3175_ddd25f9eec_6
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l3177_c1217855ad_22 = _roots.bind(_Cell(value_22))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l3176_6234fea182_11
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l3178_41261fd596_26 = _roots.bind(_Cell(value_26))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3179_b8e978b532_27 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_29 = local_t2p_l3179_b8e978b532_27
                                        value_30 = local_t2p_l3178_41261fd596_26.get()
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
                                        def value_37():
                                            nonlocal local_t2p_l3179_b8e978b532_27
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l3177_c1217855ad_22.get()
                                                _stmt_stack[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = local_t2p_l3178_41261fd596_26.get()
                                                _stmt_stack[-1].append(value_40)
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = local_t2p_l3179_b8e978b532_27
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
                                                value_46 = value_39.capacity
                                                try:
                                                    value_39.cells.append(_Cell(value_45))
                                                    value_47 = len(value_39.cells)
                                                    value_39.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                                                    if value_39.capacity != value_46:
                                                        value_39.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_37()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_48():
                                            nonlocal local_t2p_l3179_b8e978b532_27
                                            try:
                                                value_49 = local_t2p_l3179_b8e978b532_27
                                                value_50 = value_49 + 1.0
                                                local_t2p_l3179_b8e978b532_27 = value_50
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_48()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l3177_c1217855ad_22.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00(state, value_52)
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l3175_ddd25f9eec_6
                value_55 = value_54.tag
                value_56 = value_55 == 4
                value_57 = value_56
                if not value_56:
                    value_58 = local_t2p_l3176_6234fea182_11
                    value_59 = value_58.tag
                    value_60 = value_59 == 4
                    value_57 = value_60
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l3175_ddd25f9eec_6
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_62)
                        value_64 = local_t2p_l3176_6234fea182_11
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_65)
                        value_67 = value_63 + value_66
                        value_68 = value_67
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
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
                value_70 = local_t2p_l3175_ddd25f9eec_6
                value_71 = value_70.tag
                value_72 = value_71 == 8
                value_73 = value_72
                if not value_72:
                    value_74 = local_t2p_l3176_6234fea182_11
                    value_75 = value_74.tag
                    value_76 = value_75 == 8
                    value_73 = value_76
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_77 = _Cell("Add")
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l3175_ddd25f9eec_6
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l3176_6234fea182_11
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_77, value_79, value_81)
                        _stmt_stack[-1].append(value_82)
                        _roots.operands[0].append(value_82)
                        return value_82
                    except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l3175_ddd25f9eec_6
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_84)
                value_86 = local_t2p_l3176_6234fea182_11
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_87)
                value_89 = value_85 + value_88
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_90,))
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

_linked_fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915 = False
def fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915(state, local_t2p_l3180_387094f3e4_0, local_t2p_l3181_7b1289f2a0_1, local_t2p_l3182_aa5aa39658_2):
    "Generated function: fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915"
    global _linked_fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numericBinary_366003____0b94fb4915 = True
    with state._heap.frame(state, (local_t2p_l3180_387094f3e4_0, local_t2p_l3181_7b1289f2a0_1, local_t2p_l3182_aa5aa39658_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3181_7b1289f2a0_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3183_acf21de5dd_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3183_acf21de5dd_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3182_aa5aa39658_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3184_c8889b45c8_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3184_c8889b45c8_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3183_acf21de5dd_6
                value_13 = value_12.tag
                value_14 = value_13 == 8
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l3184_c8889b45c8_10
                    value_17 = value_16.tag
                    value_18 = value_17 == 8
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l3180_387094f3e4_0.get()
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3183_acf21de5dd_6
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l3184_c8889b45c8_10
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsBigIntBinary_155999____8c5e71a513(state, value_20, value_22, value_24)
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
                value_26 = local_t2p_l3183_acf21de5dd_6
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_27)
                local_t2p_l3185_a63379f993_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l3184_c8889b45c8_10
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_31)
                local_t2p_l3186_8ceb180a2d_32 = value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l3180_387094f3e4_0.get()
                value_35 = value_34 == "Sub"
                if value_35:
                    try:
                        value_36 = local_t2p_l3185_a63379f993_28
                        value_37 = local_t2p_l3186_8ceb180a2d_32
                        value_38 = value_36 - value_37
                        value_39 = value_38
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
                        _roots.operands[0].append(value_40)
                        return value_40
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
                value_41 = local_t2p_l3180_387094f3e4_0.get()
                value_42 = value_41 == "Mul"
                if value_42:
                    try:
                        value_43 = local_t2p_l3185_a63379f993_28
                        value_44 = local_t2p_l3186_8ceb180a2d_32
                        value_45 = value_43 * value_44
                        value_46 = value_45
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
                        _roots.operands[0].append(value_47)
                        return value_47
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
                value_48 = local_t2p_l3180_387094f3e4_0.get()
                value_49 = value_48 == "Div"
                if value_49:
                    try:
                        value_50 = local_t2p_l3185_a63379f993_28
                        value_51 = local_t2p_l3186_8ceb180a2d_32
                        if value_51 == 0.0:
                            value_52 = float('nan') if value_50 == 0.0 or math.isnan(value_50) else math.copysign(float('inf'), value_50 * math.copysign(1.0, value_51))
                        else:
                            value_52 = value_50 / value_51
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                        _roots.operands[0].append(value_54)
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
            try:
                value_55 = local_t2p_l3185_a63379f993_28
                value_56 = local_t2p_l3186_8ceb180a2d_32
                if value_56 == 0.0:
                    value_57 = float('nan')
                else:
                    try:
                        value_57 = math.fmod(value_55, value_56)
                    except ValueError:
                        value_57 = float('nan')
                value_58 = value_57
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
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

_linked_fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b = False
def fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b(state, local_t2p_l3290_a0e75e4445_0, local_t2p_l3291_be3d168630_1):
    "Generated function: fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b"
    global _linked_fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathClz32_376531____d4b0aa180b = True
    with state._heap.frame(state, (local_t2p_l3290_a0e75e4445_0, local_t2p_l3291_be3d168630_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3291_be3d168630_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_7)
                local_t2p_l3292_0ac763669d_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3292_0ac763669d_8
                value_11 = value_10 == 0.0
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = 32.0
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        state._heap.poll()
                        _roots.operands[0].append(value_13)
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
                local_t2p_l3293_21507ef8c5_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3292_0ac763669d_8
                value_16 = value_15 < 65536.0
                if value_16:
                    try:
                        value_17 = local_t2p_l3293_21507ef8c5_13
                        value_18 = value_17 + 16.0
                        local_t2p_l3293_21507ef8c5_13 = value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_19 = local_t2p_l3292_0ac763669d_8
                        value_20 = value_19 * 65536.0
                        local_t2p_l3292_0ac763669d_8 = value_20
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
                value_21 = local_t2p_l3292_0ac763669d_8
                value_22 = value_21 < 16777216.0
                if value_22:
                    try:
                        value_23 = local_t2p_l3293_21507ef8c5_13
                        value_24 = value_23 + 8.0
                        local_t2p_l3293_21507ef8c5_13 = value_24
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_25 = local_t2p_l3292_0ac763669d_8
                        value_26 = value_25 * 256.0
                        local_t2p_l3292_0ac763669d_8 = value_26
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
                value_27 = local_t2p_l3292_0ac763669d_8
                value_28 = value_27 < 268435456.0
                if value_28:
                    try:
                        value_29 = local_t2p_l3293_21507ef8c5_13
                        value_30 = value_29 + 4.0
                        local_t2p_l3293_21507ef8c5_13 = value_30
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_31 = local_t2p_l3292_0ac763669d_8
                        value_32 = value_31 * 16.0
                        local_t2p_l3292_0ac763669d_8 = value_32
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
                value_33 = local_t2p_l3292_0ac763669d_8
                value_34 = value_33 < 1073741824.0
                if value_34:
                    try:
                        value_35 = local_t2p_l3293_21507ef8c5_13
                        value_36 = value_35 + 2.0
                        local_t2p_l3293_21507ef8c5_13 = value_36
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_37 = local_t2p_l3292_0ac763669d_8
                        value_38 = value_37 * 4.0
                        local_t2p_l3292_0ac763669d_8 = value_38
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
                value_39 = local_t2p_l3292_0ac763669d_8
                value_40 = value_39 < 2147483648.0
                if value_40:
                    try:
                        value_41 = local_t2p_l3293_21507ef8c5_13
                        value_42 = value_41 + 1.0
                        local_t2p_l3293_21507ef8c5_13 = value_42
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
                value_43 = local_t2p_l3293_21507ef8c5_13
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                _stmt_stack[-1].append(value_45)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a = False
def fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a(state, local_t2p_l3306_19165e2f02_0, local_t2p_l3307_40083859ad_1):
    "Generated function: fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a"
    global _linked_fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathMin_377858____97b66bea7a = True
    with state._heap.frame(state, (local_t2p_l3306_19165e2f02_0, local_t2p_l3307_40083859ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                if 0.0 == 0.0:
                    value_3 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_3 = 1.0 / 0.0
                local_t2p_l3308_b3a8b36d9a_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l3309_9f67228dee_4 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3310_6abd56cffb_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l3310_6abd56cffb_5
                            value_8 = local_t2p_l3307_40083859ad_1.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l3307_40083859ad_1.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l3310_6abd56cffb_5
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
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_21)
                                local_t2p_l3311_1e7ef4ad66_22 = value_22
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l3311_1e7ef4ad66_22
                                value_25 = local_t2p_l3311_1e7ef4ad66_22
                                value_26 = value_24 != value_25
                                if value_26:
                                    try:
                                        local_t2p_l3309_9f67228dee_4 = True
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
                                value_27 = local_t2p_l3311_1e7ef4ad66_22
                                value_28 = local_t2p_l3308_b3a8b36d9a_3
                                value_29 = value_27 < value_28
                                value_30 = value_29
                                if not value_29:
                                    value_31 = local_t2p_l3311_1e7ef4ad66_22
                                    value_32 = value_31 == 0.0
                                    value_33 = value_32
                                    if value_32:
                                        value_34 = local_t2p_l3308_b3a8b36d9a_3
                                        value_35 = value_34 == 0.0
                                        value_33 = value_35
                                    value_36 = value_33
                                    if value_33:
                                        value_37 = local_t2p_l3311_1e7ef4ad66_22
                                        if value_37 == 0.0:
                                            value_38 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_37))
                                        else:
                                            value_38 = 1.0 / value_37
                                        value_39 = value_38 < 0.0
                                        value_36 = value_39
                                    value_30 = value_36
                                if value_30:
                                    try:
                                        value_40 = local_t2p_l3311_1e7ef4ad66_22
                                        local_t2p_l3308_b3a8b36d9a_3 = value_40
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
                                value_41 = local_t2p_l3310_6abd56cffb_5
                                value_42 = value_41 + 1.0
                                local_t2p_l3310_6abd56cffb_5 = value_42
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
                value_43 = local_t2p_l3309_9f67228dee_4
                if value_43:
                    if 0.0 == 0.0:
                        value_45 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_45 = 0.0 / 0.0
                    value_44 = value_45
                else:
                    value_46 = local_t2p_l3308_b3a8b36d9a_3
                    value_44 = value_46
                value_47 = value_44
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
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

_linked_fn_t2p_rt_core_ts_jsArraySliceFrom_399818___346c8d912f = False
def fn_t2p_rt_core_ts_jsArraySliceFrom_399818___346c8d912f(state, local_t2p_l3500_b6a3384e51_0, local_t2p_l3501_7d55688a56_1):
    "Generated function: fn_t2p_rt_core_ts_jsArraySliceFrom_399818___346c8d912f"
    global _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_399818___346c8d912f, unit_3d0c4d3b503e, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_399818___346c8d912f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsArraySliceFrom_399818___346c8d912f = True
    with state._heap.frame(state, (local_t2p_l3500_b6a3384e51_0, local_t2p_l3501_7d55688a56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3500_b6a3384e51_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l3502_b90e8677f0_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l3503_b2e1ac67d3_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l3503_b2e1ac67d3_7)
                    value_10 = value_9
                local_t2p_l3504_3c974b26ad_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3504_3c974b26ad_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_12 = local_t2p_l3501_7d55688a56_1.get()
                    local_t2p_l3505_0ef5cbbeff_12 = value_12
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l3505_0ef5cbbeff_12
                            value_15 = local_t2p_l3502_b90e8677f0_5
                            value_16 = value_14 < value_15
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
                                value_18 = local_t2p_l3504_3c974b26ad_10
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l3500_b6a3384e51_0.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l3505_0ef5cbbeff_12
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_21, value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = value_19.capacity
                                try:
                                    value_19.cells.append(_Cell(value_24))
                                    value_26 = len(value_19.cells)
                                    value_19.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                                    if value_19.capacity != value_25:
                                        value_19.owner = object()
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
                                value_27 = local_t2p_l3505_0ef5cbbeff_12
                                value_28 = value_27 + 1.0
                                local_t2p_l3505_0ef5cbbeff_12 = value_28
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
                value_29 = local_t2p_l3504_3c974b26ad_10
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_30)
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

_linked_fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f = False
def fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f"
    global _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9 = False
def fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9(state, local_t2p_l3529_5a998bea3f_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9"
    global _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9 = True
    with state._heap.frame(state, (local_t2p_l3529_5a998bea3f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmEntryChecks_401489___6201dcfffa.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l3529_5a998bea3f_0.get()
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

_linked_fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887 = False
def fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887"
    global _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_401419___86fedee060.get()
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
                value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3534_16c797a44f_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3534_16c797a44f_2
                            value_5 = state.global_t2p_rt_core_ts_realmJobFinalizers_401450_3ffee49fd7.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = state.global_t2p_rt_core_ts_realmJobFinalizers_401450_3ffee49fd7.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l3534_16c797a44f_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.invoke()
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l3534_16c797a44f_2
                                value_20 = value_19 + 1.0
                                local_t2p_l3534_16c797a44f_2 = value_20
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91 = False
def fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91(state, local_t2p_l3535_8cdb4e2d8a_0, local_t2p_l3536_e96ab14ec1_1):
    "Generated function: fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91"
    global _linked_fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91, unit_3d0c4d3b503e, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayAt_406264____2f6fb57a91 = True
    with state._heap.frame(state, (local_t2p_l3535_8cdb4e2d8a_0, local_t2p_l3536_e96ab14ec1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3535_8cdb4e2d8a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3537_4de6216c0f_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3537_4de6216c0f_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 7
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l3537_4de6216c0f_5.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 4
                    value_10 = value_13
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l3537_4de6216c0f_5.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_boxedPrimitive_359534____1b1aebfbfa(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l3537_4de6216c0f_5.value = value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l3537_4de6216c0f_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("length")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_21)
                local_t2p_l3538_4638d073dd_22 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l3538_4638d073dd_22
                value_25 = value_24 < 0.0
                if value_25:
                    try:
                        local_t2p_l3538_4638d073dd_22 = 0.0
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
                value_26 = local_t2p_l3538_4638d073dd_22
                value_27 = value_26 > 9007199254740991.0
                if value_27:
                    try:
                        local_t2p_l3538_4638d073dd_22 = 9007199254740991.0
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
                value_28 = local_t2p_l3536_e96ab14ec1_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_32)
                local_t2p_l3539_4b049d8197_33 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l3539_4b049d8197_33
                value_36 = value_35 < 0.0
                if value_36:
                    value_38 = local_t2p_l3538_4638d073dd_22
                    value_39 = local_t2p_l3539_4b049d8197_33
                    value_40 = value_38 + value_39
                    value_37 = value_40
                else:
                    value_41 = local_t2p_l3539_4b049d8197_33
                    value_37 = value_41
                local_t2p_l3540_d838e5a9ca_41 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l3540_d838e5a9ca_41
                value_44 = value_43 < 0.0
                value_45 = value_44
                if not value_44:
                    value_46 = local_t2p_l3540_d838e5a9ca_41
                    value_47 = local_t2p_l3538_4638d073dd_22
                    value_48 = value_46 >= value_47
                    value_45 = value_48
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_49)
                        state._heap.poll()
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
                value_50 = local_t2p_l3537_4de6216c0f_5.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l3540_d838e5a9ca_41
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_51, value_53)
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

_linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4 = False
def fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4(state):
    "Generated function: fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4"
    global _linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_executionScope_2295___ini_5fc4536be4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0):
                                return unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_2340____194680a216), (state, ))
                        value_2 = _roots.keep(value_1())
                        value_3 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_2))
                        local_t2p_l0_f2d30b3280_3 = _roots.bind(_Cell(value_3))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l0_f2d30b3280_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_setClassCache_14783___ini_44ef7658f5 = False
def fn_t2p_rt_core_ts_setClassCache_14783___ini_44ef7658f5(state):
    "Generated function: fn_t2p_rt_core_ts_setClassCache_14783___ini_44ef7658f5"
    global _linked_fn_t2p_rt_core_ts_setClassCache_14783___ini_44ef7658f5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setClassCache_14783___ini_44ef7658f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setClassCache_14783___ini_44ef7658f5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_booleanGlobalCache_15106__1bbbeb5614 = False
def fn_t2p_rt_core_ts_booleanGlobalCache_15106__1bbbeb5614(state):
    "Generated function: fn_t2p_rt_core_ts_booleanGlobalCache_15106__1bbbeb5614"
    global _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15106__1bbbeb5614, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15106__1bbbeb5614:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15106__1bbbeb5614 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_parseIntCache_15162___ini_6e875e8f5a = False
def fn_t2p_rt_core_ts_parseIntCache_15162___ini_6e875e8f5a(state):
    "Generated function: fn_t2p_rt_core_ts_parseIntCache_15162___ini_6e875e8f5a"
    global _linked_fn_t2p_rt_core_ts_parseIntCache_15162___ini_6e875e8f5a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseIntCache_15162___ini_6e875e8f5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseIntCache_15162___ini_6e875e8f5a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756 = False
def fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756(state):
    "Generated function: fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756"
    global _linked_fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayPrototype_64160___in_63f9483756 = True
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
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l6_67104717c4_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6_67104717c4_5)
                    value_8 = value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l7_cf2c831fd4_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l7_cf2c831fd4_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9200____337aa4a3ba(0.0, True, False, False, True)
                        local_t2p_l8_73d7c64049_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l8_73d7c64049_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(3, [value_9, value_14, value_19])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_21)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72 = False
def fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72(state):
    "Generated function: fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72"
    global _linked_fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorPrototype_103579___i_f01603ef72 = True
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

_linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e = False
def fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e(state):
    "Generated function: fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e"
    global _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_dcdd323f9e = True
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

def fn_t2p_rt_core_ts_sortMinGallop_213870___in_8a9372d0f3(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortMinGallop_213870___in_8a9372d0f3"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 7.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b = False
def fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_269963_done___ini_760350914b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_269963____308e1766fd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43 = False
def fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43"
    global _linked_fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_405912_done___ini_9610c07c43 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_405912____58c0591b62(state)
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
