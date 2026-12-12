# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys
from pcc_js.runtime import _key_comparison

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15 = False
def fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15(state, local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15"
    global _linked_fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_findOwn_20544____1c44d18e15 = True
    with state._heap.frame(state, (local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l722_eadf510c11_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l723_b1605f31d7_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_findOwnKey_22690____d0dcf531a5(state, value_4, value_8)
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_53933__e507f69112 = False
def fn_t2p_rt_core_ts_jsArrayLiteralHole_53933__e507f69112(state, local_t2p_l989_7163d6439f_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralHole_53933__e507f69112"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_53933__e507f69112, unit_232313f05355, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_53933__e507f69112:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralHole_53933__e507f69112 = True
    with state._heap.frame(state, (local_t2p_l989_7163d6439f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l989_7163d6439f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l989_7163d6439f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_7)
                value_9 = value_8 + 1.0
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArraySetLength_48824____0ec720b4ec(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4 = False
def fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4(state, local_t2p_l1005_b9cccd6e93_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4"
    global _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsInstallSpeciesGetter_56_74377233b4 = True
    with state._heap.frame(state, (local_t2p_l1005_b9cccd6e93_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1005_b9cccd6e93_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_5 = _Cell("get [Symbol.species]")
                            _stmt_stack[-1].append(value_5)
                            value_6 = _Cell(0.0)
                            _stmt_stack[-1].append(value_6)
                            def value_7():
                                def invoke(argument0, argument1):
                                    return unit_a3f5c78ce292.fn_t2p_rt_core_ts_speciesThis_55815____119721b288(state, _Cell(argument0), _Cell(argument1))
                                def clone():
                                    return value_7()
                                return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_speciesThis_55815____119721b288, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_speciesThis_55815____119721b288), (state, ))
                            value_8 = _roots.keep(value_7())
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_5, value_6, value_9)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l1006_14395d4aad_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l1006_14395d4aad_10)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_12 = None
                            try:
                                value_14 = local_t2p_l1005_b9cccd6e93_0.get()
                                if value_14.tag != 6:
                                    raise PortableFault(1, None)
                                value_15 = value_14._read(0)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_13 = value_16
                            except PortableFault as value_17:
                                value_12 = value_17
                                value_13 = None
                            value_18 = local_t2p_l1006_14395d4aad_10
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            if value_12 is not None:
                                raise value_12
                            value_13._cell(6).value = _storage._store_37f69ecb266d05(value_13._cell(6).value, value_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l1005_b9cccd6e93_0.get()
                            _stmt_stack[-1].append(value_20)
                            if value_20.tag != 6:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("species")
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1006_14395d4aad_10
                            value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_73e301235121.fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, value_22, value_25, value_28, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

_linked_fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f = False
def fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f(state):
    "Generated function: fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f"
    global _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsFunctionGlobal_62147____08d115478f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                            _stmt_stack[-1].append(value_4)
                            value_5 = value_4
                            _stmt_stack[-1].append(value_5)
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_5,))
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("Function")
                            _stmt_stack[-1].append(value_8)
                            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(8, [value_8])
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = value_11
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_12,))
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l1065_b6437e2bdf_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l1065_b6437e2bdf_13
                            if value_15.tag != 6:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell("Function")
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(1.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_17, value_18, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l1065_b6437e2bdf_13
                            if value_21.tag != 6:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("prototype")
                            _stmt_stack[-1].append(value_24)
                            value_25 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = value_25
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_26,))
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(False)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_23, value_24, value_28, value_29, value_30, value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l1065_b6437e2bdf_13
                            value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                            value_35 = value_34 == 6
                            if value_35:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l1065_b6437e2bdf_13
                                    if value_36.tag != 6:
                                        raise PortableFault(1, None)
                                    value_37 = value_36._read(0)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("Function")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_38, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            value_41 = local_t2p_l1065_b6437e2bdf_13
                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                            state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde.value, value_42)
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
                value_43 = state.global_t2p_rt_core_ts_functionConstructorCache__2f3df4fdde.get()
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[0].append(value_44)
                return value_44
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

_linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21 = False
def fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21(state, local_t2p_l1093_c475a4fb51_0, local_t2p_l1094_94c0690383_1):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21"
    global _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__46ca2f7e21 = True
    with state._heap.frame(state, (local_t2p_l1093_c475a4fb51_0, local_t2p_l1094_94c0690383_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: native allocating super constructors need the derived this/newTarget protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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

_linked_fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416 = False
def fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416(state, local_t2p_l1116_2736728410_0, local_t2p_l1117_af23be2dfd_1, local_t2p_l1118_aebb9bd0d5_2):
    "Generated function: fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416"
    global _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDerivedClassNew_69368___701123f416 = True
    with state._heap.frame(state, (local_t2p_l1116_2736728410_0, local_t2p_l1117_af23be2dfd_1, local_t2p_l1118_aebb9bd0d5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1118_aebb9bd0d5_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 1
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l1118_aebb9bd0d5_2.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIsConstructor_83098____face203016(state, value_10)
                    value_12 = not (value_11)
                    value_7 = value_12
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: nonconstructible class heritage needs its original evaluation diagnostic")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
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
                value_15 = local_t2p_l1118_aebb9bd0d5_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 1
                if value_17:
                    value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _stmt_stack[-1].append(value_19)
                    value_18 = value_19
                else:
                    value_20 = local_t2p_l1118_aebb9bd0d5_2.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell("prototype")
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_18 = value_24
                local_t2p_l1119_a7f4635d43_24 = value_18
                _roots.scopes[-1].append(local_t2p_l1119_a7f4635d43_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1119_a7f4635d43_24
                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                value_28 = value_27 != 6
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l1119_a7f4635d43_24
                    value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                    value_32 = value_31 != 1
                    value_29 = value_32
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_33 = _Cell("t2p: invalid superclass prototype needs its original evaluation diagnostic")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_33)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l1116_2736728410_0.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1117_af23be2dfd_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1118_aebb9bd0d5_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l1119_a7f4635d43_24
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_44, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_classWithPrototype_71169__19fd34e090(state, value_36, value_38, value_41, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l1120_c39107b961_49 = value_49
                _roots.scopes[-1].append(local_t2p_l1120_c39107b961_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1120_c39107b961_49
                value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                value_53 = value_52 == 6
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = state.global_t2p_rt_core_ts_sourceDerivedClasses_6928_81cdbe8857.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l1120_c39107b961_49
                        if value_55.tag != 6:
                            raise PortableFault(1, None)
                        value_56 = value_55._read(0)
                        _stmt_stack[-1].append(value_56)
                        if not isinstance(value_54, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_54.check(state._heap, value_56, 1, "t2p: invalid weak-table handle")
                        value_54.set_entry(value_56, True)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_57 = local_t2p_l1120_c39107b961_49
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[0].append(value_58)
                return value_58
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

_linked_fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba = False
def fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba(state, local_t2p_l1211_2004cbb1f3_0, local_t2p_l1212_1a9f128058_1):
    "Generated function: fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba"
    global _linked_fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsErrorInitialize_83998___309d0a29ba = True
    with state._heap.frame(state, (local_t2p_l1211_2004cbb1f3_0, local_t2p_l1212_1a9f128058_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1211_2004cbb1f3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    try:
                        value_6 = local_t2p_l1211_2004cbb1f3_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[0].append(value_7)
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
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l1211_2004cbb1f3_0.get()
                    if value_10.tag != 6:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_9 = value_12
                except PortableFault as value_13:
                    value_8 = value_13
                    value_9 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(12, [])
                if value_8 is not None:
                    raise value_8
                value_9._cell(5).value = _storage._store_798546d244897c(value_9._cell(5).value, value_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1212_1a9f128058_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1213_2ffbcadcdd_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1213_2ffbcadcdd_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1213_2ffbcadcdd_18
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 != 0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1211_2004cbb1f3_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23.tag != 6:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(0)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("message")
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l1213_2ffbcadcdd_18
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_25, value_26, value_33, value_34, value_35, value_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_38 = local_t2p_l1212_1a9f128058_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(1.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l1214_d0c12f42cc_41 = value_41
                _roots.scopes[-1].append(local_t2p_l1214_d0c12f42cc_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1214_d0c12f42cc_41
                value_44 = _storage._read_tag_37f69ecb266d05(value_43, _roots.operands[-1])
                value_45 = value_44 == 6
                value_46 = value_45
                if value_45:
                    value_47 = local_t2p_l1214_d0c12f42cc_41
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell("cause")
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_49, value_50)
                    value_46 = value_51
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l1211_2004cbb1f3_0.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52.tag != 6:
                            raise PortableFault(1, None)
                        value_53 = value_52._read(0)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("cause")
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l1214_d0c12f42cc_41
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("cause")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(False)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(True)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(True)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_54, value_55, value_61, value_62, value_63, value_64)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e = False
def fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e(state, local_t2p_l1222_94c6521933_0, local_t2p_l1223_4ef665522d_1):
    "Generated function: fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e"
    global _linked_fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_errorToString_86981____da7114cc8e = True
    with state._heap.frame(state, (local_t2p_l1222_94c6521933_0, local_t2p_l1223_4ef665522d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1222_94c6521933_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("name")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1224_64b0c2da61_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1224_64b0c2da61_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1222_94c6521933_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("message")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l1225_5f46dc2204_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1225_5f46dc2204_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1224_64b0c2da61_7
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 == 0
                if value_17:
                    value_18 = "Error"
                else:
                    value_19 = local_t2p_l1224_64b0c2da61_7
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_21)
                    value_18 = value_22
                local_t2p_l1226_e7e65226d2_22 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1225_5f46dc2204_13
                value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                value_26 = value_25 == 0
                if value_26:
                    value_27 = ""
                else:
                    value_28 = local_t2p_l1225_5f46dc2204_13
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_30)
                    value_27 = value_31
                local_t2p_l1227_ef2c531b43_31 = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1226_e7e65226d2_22
                value_34 = value_33 == ""
                if value_34:
                    try:
                        value_35 = local_t2p_l1227_ef2c531b43_31
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_36,))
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
                value_38 = local_t2p_l1227_ef2c531b43_31
                value_39 = value_38 == ""
                if value_39:
                    try:
                        value_40 = local_t2p_l1226_e7e65226d2_22
                        value_41 = value_40
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_41,))
                        _roots.operands[0].append(value_42)
                        return value_42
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
                value_43 = local_t2p_l1226_e7e65226d2_22
                value_44 = "" + value_43
                value_45 = value_44 + ": "
                value_46 = local_t2p_l1227_ef2c531b43_31
                value_47 = value_45 + value_46
                value_48 = value_47 + ""
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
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

_linked_fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0 = False
def fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0"
    global _linked_fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _value = _key_comparison.equal(local_t2p_l1243_5b54c06045_0.get(), local_t2p_l1244_e0127f2446_1, 'strict')
            if _value is not None:
                _result = _value
                state._heap.poll((state, local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, _result))
                return _result
    with state._heap.frame(state, (local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1243_5b54c06045_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1244_e0127f2446_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsPrimitiveEqual_89150____3f83554c32(state, value_5, value_8)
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

_linked_fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a = False
def fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a(state, local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1):
    "Generated function: fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a"
    global _linked_fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a = True
    with state._heap.frame(state, (local_t2p_l1373_3dd7f02064_0, local_t2p_l1374_66dc219c2c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1373_3dd7f02064_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 2
                if value_5:
                    try:
                        value_6 = local_t2p_l1373_3dd7f02064_0.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[0].append(value_7)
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
                value_8 = local_t2p_l1373_3dd7f02064_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 == 6
                if value_10:
                    with _roots.heap.scope_context:
                        try:
                            value_11 = local_t2p_l1373_3dd7f02064_0.get()
                            if value_11.tag != 6:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                            value_15 = _storage._copy_798546d244897c(value_14, False)
                            local_t2p_l1375_ec670c2adc_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1375_ec670c2adc_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l1375_ec670c2adc_15
                            value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                            value_20 = value_19 == 21
                            value_21 = value_20
                            if value_20:
                                value_22 = local_t2p_l1375_ec670c2adc_15
                                if value_22.tag != 21:
                                    raise PortableFault(1, None)
                                value_23 = value_22.cells[0].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._read_tag_37f69ecb266d05(value_23, _roots.operands[-1])
                                value_25 = value_24 == 2
                                value_21 = value_25
                            if value_21:
                                try:
                                    value_26 = local_t2p_l1375_ec670c2adc_15
                                    if value_26.tag != 21:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.cells[0].get()
                                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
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
                value_29 = local_t2p_l1374_66dc219c2c_1.get()
                value_30 = "Boolean.prototype." + value_29
                value_31 = value_30 + " requires that 'this' be a Boolean"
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

def fn_t2p_rt_core_ts_booleanValueOf_105679____bccb606b85(state, local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1):
    "Generated function: fn_t2p_rt_core_ts_booleanValueOf_105679____bccb606b85"
    with state._heap.frame(state, (local_t2p_l1376_1843ceeb01_0, local_t2p_l1377_36a11e78b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1376_1843ceeb01_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("valueOf")
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_booleanValue_105301____8477b54d7a(state, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4 = False
def fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4(state, local_t2p_l1413_db7f8324f5_0, local_t2p_l1414_bb53569d08_1, local_t2p_l1415_7f79b0c548_2, local_t2p_l1416_b1b9360b0e_3, local_t2p_l1417_99a0287a9e_4, local_t2p_l1418_902e7ed3e9_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4"
    global _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1117_93dcb9efd4 = True
    with state._heap.frame(state, (local_t2p_l1413_db7f8324f5_0, local_t2p_l1414_bb53569d08_1, local_t2p_l1415_7f79b0c548_2, local_t2p_l1416_b1b9360b0e_3, local_t2p_l1417_99a0287a9e_4, local_t2p_l1418_902e7ed3e9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_7 = None
                try:
                    value_9 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l1413_db7f8324f5_0.get()
                if value_7 is not None:
                    raise value_7
                value_8._cell(0).value = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l1414_bb53569d08_1.get()
                if value_13 is not None:
                    raise value_13
                value_14._cell(1).value = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l1415_7f79b0c548_2.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = None
                try:
                    value_27 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l1416_b1b9360b0e_3.get()
                if value_25 is not None:
                    raise value_25
                value_26._cell(3).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = None
                try:
                    value_33 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                value_36 = local_t2p_l1417_99a0287a9e_4.get()
                if value_31 is not None:
                    raise value_31
                value_32._cell(4).value = value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = None
                try:
                    value_39 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                value_42 = local_t2p_l1418_902e7ed3e9_5.get()
                if value_37 is not None:
                    raise value_37
                value_38._cell(5).value = value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c = False
def fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c(state, local_t2p_l1421_7a7f85c6ff_0, local_t2p_l1422_0c1ef68a4a_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c"
    global _linked_fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_rejectRegExp_112284____bd96a23e3c = True
    with state._heap.frame(state, (local_t2p_l1421_7a7f85c6ff_0, local_t2p_l1422_0c1ef68a4a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1421_7a7f85c6ff_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsIsRegExp_112027____38e083f74e(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1422_0c1ef68a4a_1.get()
                        value_8 = "First argument to String.prototype." + value_7
                        value_9 = value_8 + " must not be a regular expression"
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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

def fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, local_t2p_l1505_d5ef840ef8_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725"
    with state._heap.frame(state, (local_t2p_l1505_d5ef840ef8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1505_d5ef840ef8_0.get()
                value_3 = value_2 == 32.0
                value_4 = value_3
                if not value_3:
                    value_5 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_6 = value_5 >= 9.0
                    value_7 = value_6
                    if value_6:
                        value_8 = local_t2p_l1505_d5ef840ef8_0.get()
                        value_9 = value_8 <= 13.0
                        value_7 = value_9
                    value_4 = value_7
                value_10 = value_4
                if not value_4:
                    value_11 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_12 = value_11 == 160.0
                    value_10 = value_12
                value_13 = value_10
                if not value_10:
                    value_14 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_15 = value_14 == 65279.0
                    value_13 = value_15
                if value_13:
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
                value_16 = local_t2p_l1505_d5ef840ef8_0.get()
                value_17 = value_16 < 5760.0
                if value_17:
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
                value_18 = local_t2p_l1505_d5ef840ef8_0.get()
                value_19 = value_18 == 5760.0
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_22 = value_21 >= 8192.0
                    value_23 = value_22
                    if value_22:
                        value_24 = local_t2p_l1505_d5ef840ef8_0.get()
                        value_25 = value_24 <= 8202.0
                        value_23 = value_25
                    value_20 = value_23
                value_26 = value_20
                if not value_20:
                    value_27 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_28 = value_27 == 8232.0
                    value_26 = value_28
                value_29 = value_26
                if not value_26:
                    value_30 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_31 = value_30 == 8233.0
                    value_29 = value_31
                value_32 = value_29
                if not value_29:
                    value_33 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_34 = value_33 == 8239.0
                    value_32 = value_34
                value_35 = value_32
                if not value_32:
                    value_36 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_37 = value_36 == 8287.0
                    value_35 = value_37
                value_38 = value_35
                if not value_35:
                    value_39 = local_t2p_l1505_d5ef840ef8_0.get()
                    value_40 = value_39 == 12288.0
                    value_38 = value_40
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

_linked_fn_t2p_rt_core_ts_stringRepeat_120038____500641cae2 = False
def fn_t2p_rt_core_ts_stringRepeat_120038____500641cae2(state, local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1):
    "Generated function: fn_t2p_rt_core_ts_stringRepeat_120038____500641cae2"
    global _linked_fn_t2p_rt_core_ts_stringRepeat_120038____500641cae2, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringRepeat_120038____500641cae2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringRepeat_120038____500641cae2 = True
    with state._heap.frame(state, (local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1541_ba1e5be0e1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("repeat")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_6)
                local_t2p_l1543_5841177602_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1542_f50184dca6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_13)
                local_t2p_l1544_fd520a9449_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1544_fd520a9449_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l1544_fd520a9449_14
                    if 0.0 == 0.0:
                        value_20 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_20 = 1.0 / 0.0
                    value_21 = value_19 == value_20
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l1544_fd520a9449_14
                                local_t2p_l1545_5900c977cb_24 = value_24
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l1545_5900c977cb_24
                            value_27 = value_26 == 0.0
                            if value_27:
                                value_28 = "0"
                            else:
                                value_29 = local_t2p_l1545_5900c977cb_24
                                value_30 = _roots.keep(_t2p_float_text(value_29, 64, "Decimal"))
                                value_28 = value_30
                            value_31 = _roots.keep(value_28)
                        value_32 = "Invalid count value: " + value_31
                        value_33 = value_32 + ""
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_23, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_36)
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
                value_38 = local_t2p_l1544_fd520a9449_14
                value_39 = local_t2p_l1543_5841177602_7
                value_40 = _roots.keep(len(value_39.encode('utf-16-le')) // 2)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_38 * value_42
                value_44 = value_43 > 536870888.0
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("Invalid string length")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_49)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                local_t2p_l1546_4e29da307b_50 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_52 = local_t2p_l1543_5841177602_7
                local_t2p_l1547_fc82b9e6d7_52 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = local_t2p_l1544_fd520a9449_14
                local_t2p_l1548_6a253081ef_54 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_56 = local_t2p_l1548_6a253081ef_54
                        value_57 = value_56 > 0.0
                        value_58 = value_57
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_58:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l1548_6a253081ef_54
                            if 2.0 == 0.0:
                                value_60 = float('nan')
                            else:
                                try:
                                    value_60 = math.fmod(value_59, 2.0)
                                except ValueError:
                                    value_60 = float('nan')
                            value_61 = value_60 == 1.0
                            if value_61:
                                try:
                                    value_62 = local_t2p_l1546_4e29da307b_50
                                    value_63 = local_t2p_l1547_fc82b9e6d7_52
                                    value_64 = value_62 + value_63
                                    local_t2p_l1546_4e29da307b_50 = value_64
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
                            value_65 = local_t2p_l1548_6a253081ef_54
                            value_66 = local_t2p_l1548_6a253081ef_54
                            if 2.0 == 0.0:
                                value_67 = float('nan')
                            else:
                                try:
                                    value_67 = math.fmod(value_66, 2.0)
                                except ValueError:
                                    value_67 = float('nan')
                            value_68 = value_65 - value_67
                            if 2.0 == 0.0:
                                value_69 = float('nan') if value_68 == 0.0 or math.isnan(value_68) else math.copysign(float('inf'), value_68 * math.copysign(1.0, 2.0))
                            else:
                                value_69 = value_68 / 2.0
                            local_t2p_l1548_6a253081ef_54 = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l1548_6a253081ef_54
                            value_71 = value_70 > 0.0
                            if value_71:
                                try:
                                    value_72 = local_t2p_l1547_fc82b9e6d7_52
                                    value_73 = local_t2p_l1547_fc82b9e6d7_52
                                    value_74 = value_72 + value_73
                                    local_t2p_l1547_fc82b9e6d7_52 = value_74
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
                value_75 = local_t2p_l1546_4e29da307b_50
                value_76 = value_75
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_76,))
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

_linked_fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8 = False
def fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8(state, local_t2p_l1701_d334225e2d_0, local_t2p_l1702_81478edeba_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8"
    global _linked_fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringToLowerCase_134966__fc221e9fd8 = True
    with state._heap.frame(state, (local_t2p_l1701_d334225e2d_0, local_t2p_l1702_81478edeba_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1701_d334225e2d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toLowerCase")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58(state, value_5, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8 = False
def fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8(state, local_t2p_l1711_eff5b67206_0, local_t2p_l1712_3c4a552f24_1):
    "Generated function: fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8"
    global _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8 = True
    with state._heap.frame(state, (local_t2p_l1711_eff5b67206_0, local_t2p_l1712_3c4a552f24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1711_eff5b67206_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("toLocaleLowerCase")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_caseMap_133924____71e28b4e58(state, value_5, value_6, value_7)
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

_linked_fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1 = False
def fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1(state, local_t2p_l1912_3acad03da0_0, local_t2p_l1913_c6d270a1f2_1):
    "Generated function: fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1"
    global _linked_fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayShift_149891____13d4b988a1 = True
    with state._heap.frame(state, (local_t2p_l1912_3acad03da0_0, local_t2p_l1913_c6d270a1f2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1912_3acad03da0_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l1914_35bf4bfbae_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1914_35bf4bfbae_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1915_3f4f0d543f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1915_3f4f0d543f_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1915_3f4f0d543f_15
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("length")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_22)
                local_t2p_l1916_6e9684e532_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1916_6e9684e532_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l1916_6e9684e532_23 = 0.0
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
                value_27 = local_t2p_l1916_6e9684e532_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l1916_6e9684e532_23 = 9007199254740991.0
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
                value_29 = local_t2p_l1916_6e9684e532_23
                value_30 = value_29 == 0.0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l1915_3f4f0d543f_15
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("length")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(0.0)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_33, value_34, value_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_40 = local_t2p_l1915_3f4f0d543f_15
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l1917_77e9bf6a1a_44 = value_44
                _roots.scopes[-1].append(local_t2p_l1917_77e9bf6a1a_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l1915_3f4f0d543f_15
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1916_6e9684e532_23
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(0.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(1.0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(0.0)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayMoveTail_148945____b9522d2237(state, value_48, value_50, value_51, value_52, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l1915_3f4f0d543f_15
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("length")
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1916_6e9684e532_23
                value_60 = value_59 - 1.0
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_57, value_58, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l1917_77e9bf6a1a_44
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72 = False
def fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72(state, local_t2p_l1952_f207d3ada9_0, local_t2p_l1953_75368baa4c_1):
    "Generated function: fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72"
    global _linked_fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayReduce_153772____8d5397be72 = True
    with state._heap.frame(state, (local_t2p_l1952_f207d3ada9_0, local_t2p_l1953_75368baa4c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1952_f207d3ada9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_5)
                local_t2p_l1954_9e156839e7_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1953_75368baa4c_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1955_a305959a88_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1955_a305959a88_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1955_a305959a88_11
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireCallable_137332____fca75c8af7(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l1956_42b7cc1990_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1957_1d4b5b89c9_18 = _roots.bind(_Cell(value_18))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1953_75368baa4c_1.get()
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
                        value_26 = local_t2p_l1953_75368baa4c_1.get()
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
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        local_t2p_l1957_1d4b5b89c9_18.value = _storage._store_37f69ecb266d05(local_t2p_l1957_1d4b5b89c9_18.value, value_31)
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
                                value_32 = local_t2p_l1956_42b7cc1990_16
                                value_33 = local_t2p_l1954_9e156839e7_6
                                value_34 = value_32 < value_33
                                value_35 = value_34
                                if value_34:
                                    value_36 = local_t2p_l1952_f207d3ada9_0.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = local_t2p_l1956_42b7cc1990_16
                                            local_t2p_l1958_64a041347a_39 = value_39
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_41 = local_t2p_l1958_64a041347a_39
                                        value_42 = value_41 == 0.0
                                        if value_42:
                                            value_43 = "0"
                                        else:
                                            value_44 = local_t2p_l1958_64a041347a_39
                                            value_45 = _roots.keep(_t2p_float_text(value_44, 64, "Decimal"))
                                            value_43 = value_45
                                        value_46 = _roots.keep(value_43)
                                    value_47 = "" + value_46
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_38, value_48)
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
                                    value_52 = local_t2p_l1956_42b7cc1990_16
                                    value_53 = value_52 + 1.0
                                    local_t2p_l1956_42b7cc1990_16 = value_53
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
                        value_54 = local_t2p_l1956_42b7cc1990_16
                        value_55 = local_t2p_l1954_9e156839e7_6
                        value_56 = value_54 == value_55
                        if value_56:
                            _stmt_stack.append([])
                            try:
                                value_57 = _Cell("Reduce of empty array with no initial value")
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_57)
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
                        value_59 = local_t2p_l1952_f207d3ada9_0.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l1956_42b7cc1990_16
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_61, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l1957_1d4b5b89c9_18.value = _storage._store_37f69ecb266d05(local_t2p_l1957_1d4b5b89c9_18.value, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_65 = local_t2p_l1956_42b7cc1990_16
                        value_66 = value_65 + 1.0
                        local_t2p_l1956_42b7cc1990_16 = value_66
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
                            value_67 = local_t2p_l1956_42b7cc1990_16
                            value_68 = local_t2p_l1954_9e156839e7_6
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
                                value_71 = local_t2p_l1952_f207d3ada9_0.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                with _roots.heap.scope_context:
                                    try:
                                        value_74 = local_t2p_l1956_42b7cc1990_16
                                        local_t2p_l1959_956617fd9c_74 = value_74
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_76 = local_t2p_l1959_956617fd9c_74
                                    value_77 = value_76 == 0.0
                                    if value_77:
                                        value_78 = "0"
                                    else:
                                        value_79 = local_t2p_l1959_956617fd9c_74
                                        value_80 = _roots.keep(_t2p_float_text(value_79, 64, "Decimal"))
                                        value_78 = value_80
                                    value_81 = _roots.keep(value_78)
                                value_82 = "" + value_81
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_73, value_83)
                                if value_84:
                                    with _roots.heap.statement_context:
                                        value_85 = local_t2p_l1955_a305959a88_11
                                        value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        def value_90():
                                            nonlocal local_t2p_l1954_9e156839e7_6, local_t2p_l1956_42b7cc1990_16
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_91 = local_t2p_l1957_1d4b5b89c9_18.get()
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = _Cell(value_92)
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = local_t2p_l1952_f207d3ada9_0.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = local_t2p_l1956_42b7cc1990_16
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_96, value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = local_t2p_l1956_42b7cc1990_16
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = local_t2p_l1952_f207d3ada9_0.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _roots.keep(_Vector([value_93, value_100, value_104, value_107], 4))
                                                    local_t2p_l1960_1baf76544d_108 = _roots.bind(_Cell(value_108))
                                                value_110 = _roots.keep(local_t2p_l1960_1baf76544d_108)
                                                value_111 = value_110
                                            return value_111
                                        value_112 = _roots.keep(value_90())
                                        value_113 = _Cell(value_112)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_87, value_89, value_113)
                                        _stmt_stack[-1].append(value_114)
                                        local_t2p_l1957_1d4b5b89c9_18.value = _storage._store_37f69ecb266d05(local_t2p_l1957_1d4b5b89c9_18.value, value_114)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_115 = local_t2p_l1956_42b7cc1990_16
                                value_116 = value_115 + 1.0
                                local_t2p_l1956_42b7cc1990_16 = value_116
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
                value_117 = local_t2p_l1957_1d4b5b89c9_18.get()
                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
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

_linked_fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc = False
def fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc(state, local_t2p_l1989_b097d7e915_0, local_t2p_l1990_3d7817d003_1):
    "Generated function: fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc"
    global _linked_fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_functionApply_157443____879c1b11dc = True
    with state._heap.frame(state, (local_t2p_l1989_b097d7e915_0, local_t2p_l1990_3d7817d003_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1990_3d7817d003_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1991_c8a5228dd7_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1991_c8a5228dd7_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1989_b097d7e915_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1991_c8a5228dd7_6
                        value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                        value_15 = value_14 == 1
                        value_16 = value_15
                        if not value_15:
                            value_17 = local_t2p_l1991_c8a5228dd7_6
                            value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                            value_19 = value_18 == 0
                            value_16 = value_19
                        value_20 = value_16
                        if not value_16:
                            value_21 = local_t2p_l1989_b097d7e915_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                            value_23 = value_22 == 6
                            value_20 = value_23
                        if value_20:
                            _stmt_stack.append([])
                            try:
                                value_24 = _Cell("t2p: apply on this noncallable target needs original callsite/object diagnostics")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_24)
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
                        value_26 = local_t2p_l1989_b097d7e915_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                        value_28 = value_27 == 1
                        if value_28:
                            value_29 = "null"
                        else:
                            value_30 = local_t2p_l1989_b097d7e915_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_32)
                            value_34 = "a " + value_33
                            value_35 = value_34 + ""
                            value_29 = value_35
                        local_t2p_l1992_067d0656f1_35 = value_29
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l1989_b097d7e915_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_39)
                        value_41 = "Function.prototype.apply was called on " + value_40
                        value_42 = value_41 + ", which is "
                        value_43 = local_t2p_l1992_067d0656f1_35
                        value_44 = value_42 + value_43
                        value_45 = value_44 + " and not a function"
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_48 = local_t2p_l1991_c8a5228dd7_6
                value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                value_50 = value_49 == 1
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l1991_c8a5228dd7_6
                    value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                    value_54 = value_53 == 0
                    value_51 = value_54
                if value_51:
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l1993_5c4acc44af_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l1993_5c4acc44af_56)
                        value_59 = value_58
                    value_55 = value_59
                else:
                    value_60 = local_t2p_l1991_c8a5228dd7_6
                    value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell("apply")
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayLikeArguments_158293_59849c789a(state, value_62, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_55 = value_64
                local_t2p_l1994_71b75ba5a0_64 = value_55
                _roots.scopes[-1].append(local_t2p_l1994_71b75ba5a0_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l1989_b097d7e915_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l1990_3d7817d003_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(0.0)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l1994_71b75ba5a0_64
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_68, value_73, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b = False
def fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b(state, local_t2p_l2053_417bc2a860_0, local_t2p_l2054_6957ba8b43_1):
    "Generated function: fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b"
    global _linked_fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectSet_166655____ffb997575b = True
    with state._heap.frame(state, (local_t2p_l2053_417bc2a860_0, local_t2p_l2054_6957ba8b43_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2054_6957ba8b43_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2055_903339b70d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2055_903339b70d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2055_903339b70d_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.set called on non-object")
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
                value_13 = local_t2p_l2054_6957ba8b43_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2056_5152425bb9_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2056_5152425bb9_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l2055_903339b70d_6
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2056_5152425bb9_18
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2054_6957ba8b43_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2054_6957ba8b43_1.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 < 4.0
                if value_36:
                    value_38 = local_t2p_l2055_903339b70d_6
                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_37 = value_39
                else:
                    value_40 = local_t2p_l2054_6957ba8b43_1.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(3.0)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_41, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_37 = value_43
                value_44 = _Cell(value_37)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_setWithReceiver_164555____4820c85a3d(state, value_22, value_25, value_30, value_44)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_46)
                _stmt_stack[-1].append(value_47)
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyState_169051____531a993d9a = False
def fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, local_t2p_l2078_8b5896a18e_0, local_t2p_l2079_8512047026_1):
    "Generated function: fn_t2p_rt_core_ts_proxyState_169051____531a993d9a"
    global _linked_fn_t2p_rt_core_ts_proxyState_169051____531a993d9a, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_proxyState_169051____531a993d9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_proxyState_169051____531a993d9a = True
    with state._heap.frame(state, (local_t2p_l2078_8b5896a18e_0, local_t2p_l2079_8512047026_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2078_8b5896a18e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2078_8b5896a18e_0.get()
                            if value_6.tag != 6:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_798546d244897c(value_9, False)
                            local_t2p_l2080_34b6c3a29c_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2080_34b6c3a29c_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2080_34b6c3a29c_10
                            value_14 = _storage._read_tag_798546d244897c(value_12, _stmt_stack[-1])
                            value_15 = value_14 == 1
                            if value_15:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l2080_34b6c3a29c_10
                                    if value_16.tag != 1:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.cells[0].get()
                                    _stmt_stack[-1].append(value_17)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                                    value_20 = not (value_19)
                                    if value_20:
                                        def value_21():
                                            with _roots.heap.statement_context:
                                                value_22 = local_t2p_l2079_8512047026_1.get()
                                                value_23 = "Cannot perform '" + value_22
                                                value_24 = value_23 + "' on a proxy that has been revoked"
                                                value_25 = _Cell(value_24)
                                                _stmt_stack[-1].append(value_25)
                                                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_25)
                                                _stmt_stack[-1].append(value_26)
                                        value_21()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_27 = local_t2p_l2080_34b6c3a29c_10
                                    if value_27.tag != 1:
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
                value_29 = _Cell("t2p: missing private Proxy state")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_6873____7bafe7a27a(value_31, value_32, False, False, False))
                        local_t2p_l2081_91e746e817_33 = _roots.bind(_Cell(value_33))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l2081_91e746e817_33)
                    value_36 = value_35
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

_linked_fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22 = False
def fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_186140____4bf832cd22 = True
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
                value_3 = _Cell("concat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayConcat_152575____61ef92754d), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3 = False
def fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3 = True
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
                value_3 = _Cell("startsWith")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringStartsWith_115889___f94ec76c72(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringStartsWith_115889___f94ec76c72, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringStartsWith_115889___f94ec76c72), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55 = False
def fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55, unit_73e301235121, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187322____e5f7a89e55 = True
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
                value_3 = _Cell("split")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringSplit_121194____b874a42917(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringSplit_121194____b874a42917, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringSplit_121194____b874a42917), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_188055____650f250856 = False
def fn_t2p_rt_core_ts_t2p_top_188055____650f250856(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_188055____650f250856"
    global _linked_fn_t2p_rt_core_ts_t2p_top_188055____650f250856, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_188055____650f250856:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_188055____650f250856 = True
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
                value_3 = _Cell("toLocaleLowerCase")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringToLocaleLowerCase_1_b0a02bf4a8), (state, ))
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

_linked_fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb = False
def fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1):
    "Generated function: fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb"
    global _linked_fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb = True
    with state._heap.frame(state, (local_t2p_l2204_b1cee2ea92_0, local_t2p_l2205_6b8e7f2aa9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l2206_50b2a06aa9_3 = value_3
                _roots.scopes[-1].append(local_t2p_l2206_50b2a06aa9_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2206_50b2a06aa9_3
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2204_b1cee2ea92_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_7, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2206_50b2a06aa9_3
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("done")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2205_6b8e7f2aa9_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l2206_50b2a06aa9_3
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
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

_linked_fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34 = False
def fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34(state, local_t2p_l2219_71a3c29293_0, local_t2p_l2220_a1cb645d3d_1):
    "Generated function: fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34"
    global _linked_fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_builtinNext_190822____aa51696e34 = True
    with state._heap.frame(state, (local_t2p_l2219_71a3c29293_0, local_t2p_l2220_a1cb645d3d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2219_71a3c29293_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2220_a1cb645d3d_1.get()
                        value_7 = "Method " + value_6
                        value_8 = value_7 + " Iterator.prototype.next called on incompatible receiver"
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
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
                value_11 = local_t2p_l2219_71a3c29293_0.get()
                if value_11.tag != 6:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
                value_15 = _storage._copy_798546d244897c(value_14, False)
                local_t2p_l2221_8df52da5c4_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2221_8df52da5c4_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2221_8df52da5c4_15
                value_19 = _storage._read_tag_798546d244897c(value_17, _stmt_stack[-1])
                value_20 = value_19 != 27
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2220_a1cb645d3d_1.get()
                        value_22 = "Method " + value_21
                        value_23 = value_22 + " Iterator.prototype.next called on incompatible receiver"
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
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
            try:
                value_26 = local_t2p_l2221_8df52da5c4_15
                if value_26.tag != 27:
                    raise PortableFault(1, None)
                value_27 = value_26.cells[0].get()
                local_t2p_l2222_483c1c1ad0_27 = _roots.bind(_Cell(value_27))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = local_t2p_l2222_483c1c1ad0_27.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                local_t2p_l2223_9cfcc964e7_31 = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = local_t2p_l2223_9cfcc964e7_31
                value_34 = value_33 == "array-values"
                value_35 = value_34
                if not value_34:
                    value_36 = local_t2p_l2223_9cfcc964e7_31
                    value_37 = value_36 == "array-keys"
                    value_35 = value_37
                value_38 = value_35
                if not value_35:
                    value_39 = local_t2p_l2223_9cfcc964e7_31
                    value_40 = value_39 == "array-entries"
                    value_38 = value_40
                local_t2p_l2224_9f4ab76236_40 = value_38
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_42 = local_t2p_l2223_9cfcc964e7_31
                value_43 = value_42 == "map-values"
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l2223_9cfcc964e7_31
                    value_46 = value_45 == "map-keys"
                    value_44 = value_46
                value_47 = value_44
                if not value_44:
                    value_48 = local_t2p_l2223_9cfcc964e7_31
                    value_49 = value_48 == "map-entries"
                    value_47 = value_49
                local_t2p_l2225_53e40170c7_49 = value_47
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_51 = local_t2p_l2223_9cfcc964e7_31
                value_52 = value_51 == "set-values"
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l2223_9cfcc964e7_31
                    value_55 = value_54 == "set-entries"
                    value_53 = value_55
                local_t2p_l2226_f180f521b0_55 = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l2220_a1cb645d3d_1.get()
                value_58 = value_57 == "Array"
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l2224_9f4ab76236_40
                    value_61 = not (value_60)
                    value_59 = value_61
                value_62 = value_59
                if not value_59:
                    value_63 = local_t2p_l2220_a1cb645d3d_1.get()
                    value_64 = value_63 == "Map"
                    value_65 = value_64
                    if value_64:
                        value_66 = local_t2p_l2225_53e40170c7_49
                        value_67 = not (value_66)
                        value_65 = value_67
                    value_62 = value_65
                value_68 = value_62
                if not value_62:
                    value_69 = local_t2p_l2220_a1cb645d3d_1.get()
                    value_70 = value_69 == "Set"
                    value_71 = value_70
                    if value_70:
                        value_72 = local_t2p_l2226_f180f521b0_55
                        value_73 = not (value_72)
                        value_71 = value_73
                    value_68 = value_71
                value_74 = value_68
                if not value_68:
                    value_75 = local_t2p_l2220_a1cb645d3d_1.get()
                    value_76 = value_75 == "String"
                    value_77 = value_76
                    if value_76:
                        value_78 = local_t2p_l2223_9cfcc964e7_31
                        value_79 = value_78 != "string"
                        value_77 = value_79
                    value_74 = value_77
                if value_74:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l2220_a1cb645d3d_1.get()
                        value_81 = "Method " + value_80
                        value_82 = value_81 + " Iterator.prototype.next called on incompatible receiver"
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_83)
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
                value_85 = local_t2p_l2222_483c1c1ad0_27.get()
                _stmt_stack[-1].append(value_85)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                value_88 = value_87
                if value_87:
                    value_89 = local_t2p_l2224_9f4ab76236_40
                    value_90 = not (value_89)
                    value_88 = value_90
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_91 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(True)
                        _stmt_stack[-1].append(value_93)
                        value_94 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_95 = local_t2p_l2224_9f4ab76236_40
                if value_95:
                    try:
                        value_96 = local_t2p_l2222_483c1c1ad0_27.get()
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                        local_t2p_l2227_2bd3d90331_98 = value_98
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l2222_483c1c1ad0_27.get()
                        _stmt_stack[-1].append(value_100)
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                        _stmt_stack[-1].append(value_102)
                        value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("length")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_107)
                        local_t2p_l2228_f8682416b5_108 = value_108
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l2227_2bd3d90331_98
                        value_111 = local_t2p_l2228_f8682416b5_108
                        value_112 = value_110 < value_111
                        value_113 = value_112
                        if value_112:
                            value_114 = local_t2p_l2227_2bd3d90331_98
                            value_115 = value_114 < 9007199254740991.0
                            value_113 = value_115
                        if value_113:
                            with _roots.heap.scope_context:
                                try:
                                    value_116 = None
                                    try:
                                        value_118 = local_t2p_l2222_483c1c1ad0_27.get()
                                        if value_118 is None:
                                            raise PortableFault(1, None)
                                        value_119 = value_118.get()
                                        value_117 = value_119
                                    except PortableFault as value_120:
                                        value_116 = value_120
                                        value_117 = None
                                    value_121 = local_t2p_l2227_2bd3d90331_98
                                    value_122 = value_121 + 1.0
                                    if value_116 is not None:
                                        raise value_116
                                    value_117._cell(1).value = value_122
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_123 = None
                                    try:
                                        value_125 = local_t2p_l2222_483c1c1ad0_27.get()
                                        if value_125 is None:
                                            raise PortableFault(1, None)
                                        value_126 = value_125.get()
                                        value_124 = value_126
                                    except PortableFault as value_127:
                                        value_123 = value_127
                                        value_124 = None
                                    if value_123 is not None:
                                        raise value_123
                                    value_124._cell(3).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_128 = local_t2p_l2223_9cfcc964e7_31
                                    value_129 = value_128 == "array-keys"
                                    if value_129:
                                        def value_130():
                                            nonlocal local_t2p_l2223_9cfcc964e7_31, local_t2p_l2224_9f4ab76236_40, local_t2p_l2225_53e40170c7_49, local_t2p_l2226_f180f521b0_55, local_t2p_l2227_2bd3d90331_98, local_t2p_l2228_f8682416b5_108
                                            _stmt_stack.append([])
                                            try:
                                                value_131 = local_t2p_l2227_2bd3d90331_98
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = _Cell(value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = _Cell(False)
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_134, value_135)
                                                _stmt_stack[-1].append(value_136)
                                                _roots.operands[0].append(value_136)
                                                return (value_136,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_130()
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
                                    value_137 = local_t2p_l2222_483c1c1ad0_27.get()
                                    _stmt_stack[-1].append(value_137)
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_142 = local_t2p_l2227_2bd3d90331_98
                                            local_t2p_l2229_0b4e5c2943_142 = value_142
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_144 = local_t2p_l2229_0b4e5c2943_142
                                        value_145 = value_144 == 0.0
                                        if value_145:
                                            value_146 = "0"
                                        else:
                                            value_147 = local_t2p_l2229_0b4e5c2943_142
                                            value_148 = _roots.keep(_t2p_float_text(value_147, 64, "Decimal"))
                                            value_146 = value_148
                                        value_149 = _roots.keep(value_146)
                                    value_150 = "" + value_149
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_141, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    local_t2p_l2230_93866a0b9b_152 = _roots.bind(_Cell(value_152))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_154 = local_t2p_l2223_9cfcc964e7_31
                                    value_155 = value_154 == "array-entries"
                                    if value_155:
                                        def value_157():
                                            nonlocal local_t2p_l2223_9cfcc964e7_31, local_t2p_l2224_9f4ab76236_40, local_t2p_l2225_53e40170c7_49, local_t2p_l2226_f180f521b0_55, local_t2p_l2227_2bd3d90331_98, local_t2p_l2228_f8682416b5_108
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_158 = local_t2p_l2227_2bd3d90331_98
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = _Cell(value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = local_t2p_l2230_93866a0b9b_152.get()
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _roots.keep(_Vector([value_161, value_164], 2))
                                                    local_t2p_l2231_9b2a490b24_165 = _roots.bind(_Cell(value_165))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_167 = _roots.keep(local_t2p_l2231_9b2a490b24_165)
                                                value_168 = value_167
                                            return value_168
                                        value_169 = _roots.keep(value_157())
                                        value_170 = _Cell(value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_156 = value_171
                                    else:
                                        value_172 = local_t2p_l2230_93866a0b9b_152.get()
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                                        _stmt_stack[-1].append(value_173)
                                        value_156 = value_173
                                    value_174 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell(False)
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_174, value_175)
                                    _stmt_stack[-1].append(value_176)
                                    _roots.operands[0].append(value_176)
                                    return value_176
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_177 = None
                        try:
                            value_179 = local_t2p_l2222_483c1c1ad0_27.get()
                            if value_179 is None:
                                raise PortableFault(1, None)
                            value_180 = value_179.get()
                            value_178 = value_180
                        except PortableFault as value_181:
                            value_177 = value_181
                            value_178 = None
                        if value_177 is not None:
                            raise value_177
                        value_178._cell(1).value = 9007199254740991.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_182 = local_t2p_l2222_483c1c1ad0_27.get()
                        _stmt_stack[-1].append(value_182)
                        if value_182 is None:
                            raise PortableFault(1, None)
                        value_183 = value_182.get()
                        _stmt_stack[-1].append(value_183)
                        value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                        _stmt_stack[-1].append(value_184)
                        value_185 = _storage._read_tag_37f69ecb266d05(value_184, _roots.operands[-1])
                        value_186 = value_185 == 4
                        if value_186:
                            _stmt_stack.append([])
                            try:
                                value_187 = local_t2p_l2222_483c1c1ad0_27.get()
                                _stmt_stack[-1].append(value_187)
                                if value_187 is None:
                                    raise PortableFault(1, None)
                                value_188 = value_187.get()
                                _stmt_stack[-1].append(value_188)
                                value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
                                value_190 = local_t2p_l2222_483c1c1ad0_27.get()
                                _stmt_stack[-1].append(value_190)
                                if value_190 is None:
                                    raise PortableFault(1, None)
                                value_191 = value_190.get()
                                _stmt_stack[-1].append(value_191)
                                value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                                _stmt_stack[-1].append(value_192)
                                if value_192.tag != 4:
                                    raise PortableFault(1, None)
                                value_193 = value_192._read(0)
                                value_194 = len(value_193)
                                value_195 = int(value_194) & ((1 << 64) - 1)
                                value_196 = float(value_195)
                                value_197 = value_189 < value_196
                                if value_197:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_198 = local_t2p_l2222_483c1c1ad0_27.get()
                                            _stmt_stack[-1].append(value_198)
                                            if value_198 is None:
                                                raise PortableFault(1, None)
                                            value_199 = value_198.get()
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = (value_199._fields[0].get() if value_199._addressed & (1 << 0) else value_199._fields[0])
                                            _stmt_stack[-1].append(value_200)
                                            if value_200.tag != 4:
                                                raise PortableFault(1, None)
                                            value_201 = value_200._read(0)
                                            value_202 = local_t2p_l2222_483c1c1ad0_27.get()
                                            _stmt_stack[-1].append(value_202)
                                            if value_202 is None:
                                                raise PortableFault(1, None)
                                            value_203 = value_202.get()
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = (value_203._fields[1].get() if value_203._addressed & (1 << 1) else value_203._fields[1])
                                            value_205 = value_204
                                            if math.isnan(value_205):
                                                value_205 = 0
                                            elif math.isinf(value_205):
                                                value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                                            else:
                                                value_205 = int(value_205)
                                            value_206 = int(value_205) & ((1 << 64) - 1)
                                            if value_206 < 0 or value_206 >= len(value_201):
                                                raise PortableFault(1, None)
                                            value_207 = _roots.keep(value_201[value_206])
                                            value_208 = _Cell(value_207)
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_208)
                                            _stmt_stack[-1].append(value_209)
                                            local_t2p_l2232_404e9e3f0f_209 = value_209
                                            _roots.scopes[-1].append(local_t2p_l2232_404e9e3f0f_209)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_211 = None
                                            try:
                                                value_213 = local_t2p_l2222_483c1c1ad0_27.get()
                                                if value_213 is None:
                                                    raise PortableFault(1, None)
                                                value_214 = value_213.get()
                                                value_212 = value_214
                                            except PortableFault as value_215:
                                                value_211 = value_215
                                                value_212 = None
                                            value_216 = local_t2p_l2222_483c1c1ad0_27.get()
                                            if value_216 is None:
                                                raise PortableFault(1, None)
                                            value_217 = value_216.get()
                                            value_218 = (value_217._fields[1].get() if value_217._addressed & (1 << 1) else value_217._fields[1])
                                            value_219 = value_218 + 1.0
                                            if value_211 is not None:
                                                raise value_211
                                            value_212._cell(1).value = value_219
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_220 = local_t2p_l2232_404e9e3f0f_209
                                            value_221 = _storage._copy_37f69ecb266d05(value_220, False)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = _Cell(value_221)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = _Cell(False)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_222, value_223)
                                            _stmt_stack[-1].append(value_224)
                                            _roots.operands[0].append(value_224)
                                            return value_224
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_225 = local_t2p_l2222_483c1c1ad0_27.get()
                                    _stmt_stack[-1].append(value_225)
                                    if value_225 is None:
                                        raise PortableFault(1, None)
                                    value_226 = value_225.get()
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = (value_226._fields[0].get() if value_226._addressed & (1 << 0) else value_226._fields[0])
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _storage._copy_37f69ecb266d05(value_227, False)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setData_200307____ae306008d6(state, value_229)
                                    _stmt_stack[-1].append(value_230)
                                    local_t2p_l2233_2bdeed0a57_230 = _roots.bind(_Cell(value_230))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_232 = local_t2p_l2222_483c1c1ad0_27.get()
                                            if value_232 is None:
                                                raise PortableFault(1, None)
                                            value_233 = value_232.get()
                                            value_234 = (value_233._fields[1].get() if value_233._addressed & (1 << 1) else value_233._fields[1])
                                            value_235 = local_t2p_l2233_2bdeed0a57_230.get()
                                            if value_235 is None:
                                                raise PortableFault(1, None)
                                            value_236 = value_235.get()
                                            value_237 = (value_236._fields[0].get() if value_236._addressed & (1 << 0) else value_236._fields[0])
                                            if value_237 is None:
                                                raise PortableFault(1, None)
                                            value_238 = value_237.get()
                                            value_239 = len(value_238.cells)
                                            value_240 = int(value_239) & ((1 << 64) - 1)
                                            value_241 = float(value_240)
                                            value_242 = value_234 < value_241
                                            value_243 = value_242
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_243:
                                            break
                                        try:
                                            def value_244():
                                                nonlocal local_t2p_l2223_9cfcc964e7_31, local_t2p_l2224_9f4ab76236_40, local_t2p_l2225_53e40170c7_49, local_t2p_l2226_f180f521b0_55
                                                try:
                                                    value_245 = local_t2p_l2222_483c1c1ad0_27.get()
                                                    if value_245 is None:
                                                        raise PortableFault(1, None)
                                                    value_246 = value_245.get()
                                                    value_247 = (value_246._fields[1].get() if value_246._addressed & (1 << 1) else value_246._fields[1])
                                                    local_t2p_l2234_5f94661316_247 = value_247
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_249 = None
                                                    try:
                                                        value_251 = local_t2p_l2222_483c1c1ad0_27.get()
                                                        if value_251 is None:
                                                            raise PortableFault(1, None)
                                                        value_252 = value_251.get()
                                                        value_250 = value_252
                                                    except PortableFault as value_253:
                                                        value_249 = value_253
                                                        value_250 = None
                                                    value_254 = local_t2p_l2222_483c1c1ad0_27.get()
                                                    if value_254 is None:
                                                        raise PortableFault(1, None)
                                                    value_255 = value_254.get()
                                                    value_256 = (value_255._fields[1].get() if value_255._addressed & (1 << 1) else value_255._fields[1])
                                                    value_257 = value_256 + 1.0
                                                    if value_249 is not None:
                                                        raise value_249
                                                    value_250._cell(1).value = value_257
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_258 = local_t2p_l2233_2bdeed0a57_230.get()
                                                    _stmt_stack[-1].append(value_258)
                                                    if value_258 is None:
                                                        raise PortableFault(1, None)
                                                    value_259 = value_258.get()
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = (value_259._fields[2].get() if value_259._addressed & (1 << 2) else value_259._fields[2])
                                                    _stmt_stack[-1].append(value_260)
                                                    if value_260 is None:
                                                        raise PortableFault(1, None)
                                                    value_261 = value_260.get()
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = local_t2p_l2234_5f94661316_247
                                                    value_263 = value_262
                                                    if math.isnan(value_263):
                                                        value_263 = 0
                                                    elif math.isinf(value_263):
                                                        value_263 = ((1 << 64) - 1) if value_263 > 0 else 0
                                                    else:
                                                        value_263 = int(value_263)
                                                    value_264 = int(value_263) & ((1 << 64) - 1)
                                                    if value_264 < 0 or value_264 >= len(value_261.cells):
                                                        raise PortableFault(1, None)
                                                    value_265 = value_261.cells[value_264].get()
                                                    if value_265:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_266 = local_t2p_l2233_2bdeed0a57_230.get()
                                                                if value_266 is None:
                                                                    raise PortableFault(1, None)
                                                                value_267 = value_266.get()
                                                                value_268 = (value_267._fields[0].get() if value_267._addressed & (1 << 0) else value_267._fields[0])
                                                                if value_268 is None:
                                                                    raise PortableFault(1, None)
                                                                value_269 = value_268.get()
                                                                value_270 = local_t2p_l2234_5f94661316_247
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
                                                                value_274 = _storage._copy_37f69ecb266d05(value_273, False)
                                                                local_t2p_l2235_c0d4f60c97_274 = value_274
                                                                _roots.scopes[-1].append(local_t2p_l2235_c0d4f60c97_274)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_276 = local_t2p_l2233_2bdeed0a57_230.get()
                                                                if value_276 is None:
                                                                    raise PortableFault(1, None)
                                                                value_277 = value_276.get()
                                                                value_278 = (value_277._fields[1].get() if value_277._addressed & (1 << 1) else value_277._fields[1])
                                                                if value_278 is None:
                                                                    raise PortableFault(1, None)
                                                                value_279 = value_278.get()
                                                                value_280 = local_t2p_l2234_5f94661316_247
                                                                value_281 = value_280
                                                                if math.isnan(value_281):
                                                                    value_281 = 0
                                                                elif math.isinf(value_281):
                                                                    value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                                                                else:
                                                                    value_281 = int(value_281)
                                                                value_282 = int(value_281) & ((1 << 64) - 1)
                                                                if value_282 < 0 or value_282 >= len(value_279.cells):
                                                                    raise PortableFault(1, None)
                                                                value_283 = value_279.cells[value_282].get()
                                                                value_284 = _storage._copy_37f69ecb266d05(value_283, False)
                                                                local_t2p_l2236_4678a28fb0_284 = value_284
                                                                _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_284)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_286 = local_t2p_l2223_9cfcc964e7_31
                                                                value_287 = value_286 == "map-entries"
                                                                if value_287:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_288 = local_t2p_l2235_c0d4f60c97_274
                                                                                value_289 = _storage._copy_37f69ecb266d05(value_288, False)
                                                                                value_290 = _Cell(value_289)
                                                                                value_291 = local_t2p_l2236_4678a28fb0_284
                                                                                value_292 = _storage._copy_37f69ecb266d05(value_291, False)
                                                                                value_293 = _Cell(value_292)
                                                                                value_294 = _Vector([value_290, value_293], 2)
                                                                                local_t2p_l2237_6750f387a5_294 = _roots.bind(_Cell(value_294))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_296 = _roots.keep(local_t2p_l2237_6750f387a5_294)
                                                                            value_297 = value_296
                                                                        value_298 = _Cell(value_297)
                                                                        _stmt_stack[-1].append(value_298)
                                                                        value_299 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_298)
                                                                        _stmt_stack[-1].append(value_299)
                                                                        value_300 = _Cell(value_299)
                                                                        _stmt_stack[-1].append(value_300)
                                                                        value_301 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_301)
                                                                        value_302 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_300, value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        _roots.operands[0].append(value_302)
                                                                        return (value_302,)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_303 = local_t2p_l2223_9cfcc964e7_31
                                                                value_304 = value_303 == "set-entries"
                                                                if value_304:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_305 = local_t2p_l2235_c0d4f60c97_274
                                                                                value_306 = _storage._copy_37f69ecb266d05(value_305, False)
                                                                                value_307 = _Cell(value_306)
                                                                                value_308 = local_t2p_l2235_c0d4f60c97_274
                                                                                value_309 = _storage._copy_37f69ecb266d05(value_308, False)
                                                                                value_310 = _Cell(value_309)
                                                                                value_311 = _Vector([value_307, value_310], 2)
                                                                                local_t2p_l2238_9b79c57cb6_311 = _roots.bind(_Cell(value_311))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_313 = _roots.keep(local_t2p_l2238_9b79c57cb6_311)
                                                                            value_314 = value_313
                                                                        value_315 = _Cell(value_314)
                                                                        _stmt_stack[-1].append(value_315)
                                                                        value_316 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_315)
                                                                        _stmt_stack[-1].append(value_316)
                                                                        value_317 = _Cell(value_316)
                                                                        _stmt_stack[-1].append(value_317)
                                                                        value_318 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_318)
                                                                        value_319 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_317, value_318)
                                                                        _stmt_stack[-1].append(value_319)
                                                                        _roots.operands[0].append(value_319)
                                                                        return (value_319,)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_320 = local_t2p_l2223_9cfcc964e7_31
                                                                value_321 = value_320 == "map-values"
                                                                if value_321:
                                                                    value_323 = local_t2p_l2236_4678a28fb0_284
                                                                    value_324 = _storage._copy_37f69ecb266d05(value_323, False)
                                                                    _stmt_stack[-1].append(value_324)
                                                                    value_322 = value_324
                                                                else:
                                                                    value_325 = local_t2p_l2235_c0d4f60c97_274
                                                                    value_326 = _storage._copy_37f69ecb266d05(value_325, False)
                                                                    _stmt_stack[-1].append(value_326)
                                                                    value_322 = value_326
                                                                value_327 = _Cell(value_322)
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _Cell(False)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_327, value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                _roots.operands[0].append(value_329)
                                                                return (value_329,)
                                                    else:
                                                        pass
                                            _forwarded = value_244()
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
                value_330 = None
                try:
                    value_332 = local_t2p_l2222_483c1c1ad0_27.get()
                    if value_332 is None:
                        raise PortableFault(1, None)
                    value_333 = value_332.get()
                    value_331 = value_333
                except PortableFault as value_334:
                    value_330 = value_334
                    value_331 = None
                if value_330 is not None:
                    raise value_330
                value_331._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_335 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell(True)
                _stmt_stack[-1].append(value_337)
                value_338 = fn_t2p_rt_core_ts_iteratorResult_189513____444dd571fb(state, value_336, value_337)
                _stmt_stack[-1].append(value_338)
                _roots.operands[0].append(value_338)
                return value_338
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3 = False
def fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3(state, local_t2p_l2373_178bcb7a1e_0, local_t2p_l2374_81b193bfd9_1, local_t2p_l2375_4d6e20cb2e_2):
    "Generated function: fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3"
    global _linked_fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3, unit_232313f05355, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakInitialize_211112____cd98c416d3 = True
    with state._heap.frame(state, (local_t2p_l2373_178bcb7a1e_0, local_t2p_l2374_81b193bfd9_1, local_t2p_l2375_4d6e20cb2e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2373_178bcb7a1e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing weak collection constructor receiver")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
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
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_newWeakStorage_202774____6352e0a122(state)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2376_82adad8ebe_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2376_82adad8ebe_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l2373_178bcb7a1e_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 6:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_12 = value_15
                except PortableFault as value_16:
                    value_11 = value_16
                    value_12 = None
                value_17 = local_t2p_l2375_4d6e20cb2e_2.get()
                if value_17:
                    value_19 = local_t2p_l2376_82adad8ebe_9
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(20, [value_20])
                    _stmt_stack[-1].append(value_21)
                    value_18 = value_21
                else:
                    value_22 = local_t2p_l2376_82adad8ebe_9
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(19, [value_23])
                    _stmt_stack[-1].append(value_24)
                    value_18 = value_24
                if value_11 is not None:
                    raise value_11
                value_12._cell(5).value = _storage._store_798546d244897c(value_12._cell(5).value, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2373_178bcb7a1e_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2374_81b193bfd9_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2375_4d6e20cb2e_2.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_collectionInitialize_2100_933044938f(state, value_27, value_29, value_31)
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

_linked_fn_t2p_rt_core_ts_entriesDelete_215017____8880107580 = False
def fn_t2p_rt_core_ts_entriesDelete_215017____8880107580(state, local_t2p_l2407_7f7a6a023f_0, local_t2p_l2408_d4fd08d81c_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_entriesDelete_215017____8880107580"
    global _linked_fn_t2p_rt_core_ts_entriesDelete_215017____8880107580, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entriesDelete_215017____8880107580:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entriesDelete_215017____8880107580 = True
    with state._heap.frame(state, (local_t2p_l2407_7f7a6a023f_0, local_t2p_l2408_d4fd08d81c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2407_7f7a6a023f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l2408_d4fd08d81c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entryIndex_213760____4dd7cf5e2b(state, value_4, value_7)
                local_t2p_l2409_3809eed3a7_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2409_3809eed3a7_8
                value_11 = value_10 < 0.0
                if value_11:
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
                value_12 = None
                try:
                    value_14 = local_t2p_l2407_7f7a6a023f_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_13 = value_17
                except PortableFault as value_18:
                    value_12 = value_18
                    value_13 = None
                value_19 = local_t2p_l2409_3809eed3a7_8
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_12 is not None:
                    raise value_12
                if value_21 < 0 or value_21 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_13.cells[value_21].value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l2407_7f7a6a023f_0.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    value_23 = value_27
                except PortableFault as value_28:
                    value_22 = value_28
                    value_23 = None
                value_29 = local_t2p_l2409_3809eed3a7_8
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                if value_22 is not None:
                    raise value_22
                if value_31 < 0 or value_31 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_23.cells[value_31].value = _storage._store_37f69ecb266d05(value_23.cells[value_31].value, value_32)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l2407_7f7a6a023f_0.get()
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_34 = value_38
                except PortableFault as value_39:
                    value_33 = value_39
                    value_34 = None
                value_40 = local_t2p_l2409_3809eed3a7_8
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                if value_33 is not None:
                    raise value_33
                if value_42 < 0 or value_42 >= len(value_34.cells):
                    raise PortableFault(1, None)
                value_34.cells[value_42].value = _storage._store_37f69ecb266d05(value_34.cells[value_42].value, value_43)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_44 = None
                try:
                    value_46 = local_t2p_l2407_7f7a6a023f_0.get()
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                value_49 = local_t2p_l2407_7f7a6a023f_0.get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                value_52 = value_51 - 1.0
                if value_44 is not None:
                    raise value_44
                value_45._cell(3).value = value_52
            finally:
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

_linked_fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5 = False
def fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5(state, local_t2p_l2426_d559016a14_0, local_t2p_l2427_473be28c5c_1):
    "Generated function: fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5"
    global _linked_fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapDelete_216517____c6d07581d5 = True
    with state._heap.frame(state, (local_t2p_l2426_d559016a14_0, local_t2p_l2427_473be28c5c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2426_d559016a14_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("delete")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_mapData_214148____46e846afd2(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2427_473be28c5c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_core_ts_entriesDelete_215017____8880107580(state, value_8, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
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

_linked_fn_t2p_rt_core_ts_setValues_219017____2abc53bf87 = False
def fn_t2p_rt_core_ts_setValues_219017____2abc53bf87(state, local_t2p_l2463_2848b3f9ca_0, local_t2p_l2464_84c289acfe_1):
    "Generated function: fn_t2p_rt_core_ts_setValues_219017____2abc53bf87"
    global _linked_fn_t2p_rt_core_ts_setValues_219017____2abc53bf87, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_setValues_219017____2abc53bf87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_setValues_219017____2abc53bf87 = True
    with state._heap.frame(state, (local_t2p_l2463_2848b3f9ca_0, local_t2p_l2464_84c289acfe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2463_2848b3f9ca_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("values")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_214439____ba4f95a41e(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2463_2848b3f9ca_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("set-values")
                _stmt_stack[-1].append(value_11)
                value_12 = state.global_t2p_rt_core_ts_setIteratorPrototype_1890_d18556eeac.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_builtinIterator_189284____16ba98bfc1(state, value_10, value_11, value_13)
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

_linked_fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18 = False
def fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18(state, local_t2p_l2624_5b39513ebe_0, local_t2p_l2625_0ac5c67c67_1):
    "Generated function: fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18"
    global _linked_fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18, unit_232313f05355, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_objectCreate_237509____166fcb5f18 = True
    with state._heap.frame(state, (local_t2p_l2624_5b39513ebe_0, local_t2p_l2625_0ac5c67c67_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2625_0ac5c67c67_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2626_7b4300c799_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2626_7b4300c799_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2626_7b4300c799_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l2626_7b4300c799_6
                    value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                    value_14 = value_13 != 1
                    value_11 = value_14
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Object prototype may only be an Object or null")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_15)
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
                value_17 = local_t2p_l2626_7b4300c799_6
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = value_22
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_23,))
                _stmt_stack[-1].append(value_24)
                local_t2p_l2627_8f038299e1_24 = _roots.bind(_Cell(value_24))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2625_0ac5c67c67_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l2628_bf5bed9e6d_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l2628_bf5bed9e6d_29.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                value_33 = value_32 != 0
                if value_33:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l2628_bf5bed9e6d_29.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_ownPropertyKeys_101569____238537cfde(state, value_38)
                            _stmt_stack[-1].append(value_39)
                            local_t2p_l2629_622a57bfde_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l2630_9eb1e8ccca_40 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_42 = local_t2p_l2630_9eb1e8ccca_40
                                        value_43 = local_t2p_l2629_622a57bfde_39.get()
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        value_45 = len(value_44.cells)
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        value_47 = float(value_46)
                                        value_48 = value_42 < value_47
                                        value_49 = value_48
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_49:
                                        break
                                    try:
                                        def value_50():
                                            nonlocal local_t2p_l2630_9eb1e8ccca_40
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l2628_bf5bed9e6d_29.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = local_t2p_l2629_622a57bfde_39.get()
                                                _stmt_stack[-1].append(value_54)
                                                if value_54 is None:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = local_t2p_l2630_9eb1e8ccca_40
                                                value_57 = value_56
                                                if math.isnan(value_57):
                                                    value_57 = 0
                                                elif math.isinf(value_57):
                                                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                                else:
                                                    value_57 = int(value_57)
                                                value_58 = int(value_57) & ((1 << 64) - 1)
                                                if value_58 < 0 or value_58 >= len(value_55.cells):
                                                    raise PortableFault(1, None)
                                                value_59 = value_55.cells[value_58].get()
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(True)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_ownEnumerableKey_230407___060ec94f8e(state, value_53, value_61, value_62)
                                                if value_63:
                                                    with _roots.heap.statement_context:
                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_66 = local_t2p_l2627_8f038299e1_24.get()
                                                                _stmt_stack[-1].append(value_66)
                                                                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = _Cell(value_67)
                                                                _stmt_stack[-1].append(value_68)
                                                                value_69 = local_t2p_l2629_622a57bfde_39.get()
                                                                _stmt_stack[-1].append(value_69)
                                                                if value_69 is None:
                                                                    raise PortableFault(1, None)
                                                                value_70 = value_69.get()
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = local_t2p_l2630_9eb1e8ccca_40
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
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = _Cell(value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = local_t2p_l2628_bf5bed9e6d_29.get()
                                                                _stmt_stack[-1].append(value_77)
                                                                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = _Cell(value_78)
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = local_t2p_l2629_622a57bfde_39.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                if value_80 is None:
                                                                    raise PortableFault(1, None)
                                                                value_81 = value_80.get()
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = local_t2p_l2630_9eb1e8ccca_40
                                                                value_83 = value_82
                                                                if math.isnan(value_83):
                                                                    value_83 = 0
                                                                elif math.isinf(value_83):
                                                                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                                                else:
                                                                    value_83 = int(value_83)
                                                                value_84 = int(value_83) & ((1 << 64) - 1)
                                                                if value_84 < 0 or value_84 >= len(value_81.cells):
                                                                    raise PortableFault(1, None)
                                                                value_85 = value_81.cells[value_84].get()
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_79, value_87)
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = _Cell(value_88)
                                                                _stmt_stack[-1].append(value_89)
                                                                value_90 = _roots.keep(_Vector([value_68, value_76, value_89], 3))
                                                                local_t2p_l2631_8bbb6d3601_90 = _roots.bind(_Cell(value_90))
                                                            value_92 = _roots.keep(local_t2p_l2631_8bbb6d3601_90)
                                                            value_93 = value_92
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_2406_3773c732b0(state, value_65, value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                else:
                                                    pass
                                        value_50()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_96():
                                            nonlocal local_t2p_l2630_9eb1e8ccca_40
                                            try:
                                                value_97 = local_t2p_l2630_9eb1e8ccca_40
                                                value_98 = value_97 + 1.0
                                                local_t2p_l2630_9eb1e8ccca_40 = value_98
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_96()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    pass
            try:
                value_99 = local_t2p_l2627_8f038299e1_24.get()
                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                _roots.operands[0].append(value_100)
                return value_100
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

_linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54 = False
def fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54(state, local_t2p_l2714_5f09b40455_0):
    "Generated function: fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54"
    global _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsFreezeIntrinsic_251799__792e0f9b54 = True
    with state._heap.frame(state, (local_t2p_l2714_5f09b40455_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2714_5f09b40455_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef(state, value_4, value_5)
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

_linked_fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff = False
def fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff(state, local_t2p_l2722_c8511b3ffc_0, local_t2p_l2723_335b374f26_1):
    "Generated function: fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff"
    global _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectPreventExtensions__d814dd21ff = True
    with state._heap.frame(state, (local_t2p_l2722_c8511b3ffc_0, local_t2p_l2723_335b374f26_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2723_335b374f26_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2724_7a41f7a24a_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2724_7a41f7a24a_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2724_7a41f7a24a_6
                value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.preventExtensions called on non-object")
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
                value_13 = local_t2p_l2724_7a41f7a24a_6
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_preventObjectExtensions_2_c4443a181e(state, value_15)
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

_linked_fn_t2p_rt_core_ts_objectValues_252598____9b1993d991 = False
def fn_t2p_rt_core_ts_objectValues_252598____9b1993d991(state, local_t2p_l2725_184d5c3999_0, local_t2p_l2726_5408b73ac5_1):
    "Generated function: fn_t2p_rt_core_ts_objectValues_252598____9b1993d991"
    global _linked_fn_t2p_rt_core_ts_objectValues_252598____9b1993d991, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectValues_252598____9b1993d991:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectValues_252598____9b1993d991 = True
    with state._heap.frame(state, (local_t2p_l2725_184d5c3999_0, local_t2p_l2726_5408b73ac5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2726_5408b73ac5_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2727_3707101972_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2727_3707101972_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2727_3707101972_8
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_enumerationKeys_247159____9cd2b69481(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2728_20eb83c28a_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2728_20eb83c28a_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = _Vector([], 0)
                        local_t2p_l2729_4acbf1fbfd_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l2729_4acbf1fbfd_15)
                    value_18 = value_17
                local_t2p_l2730_ab07790db6_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2730_ab07790db6_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2731_31cfe86c7f_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l2731_31cfe86c7f_19
                            value_22 = local_t2p_l2728_20eb83c28a_13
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
                                value_29 = local_t2p_l2727_3707101972_8
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l2728_20eb83c28a_13
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l2731_31cfe86c7f_19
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
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(True)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_ownEnumerable_230268____9884411f41(state, value_31, value_38, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l2730_ab07790db6_18
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l2727_3707101972_8
                                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l2728_20eb83c28a_13
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l2731_31cfe86c7f_19
                                        value_49 = value_48
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = value_42.capacity
                                        try:
                                            value_42.cells.append(_Cell(value_53))
                                            value_55 = len(value_42.cells)
                                            value_42.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                            if value_42.capacity != value_54:
                                                value_42.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_56 = local_t2p_l2731_31cfe86c7f_19
                                value_57 = value_56 + 1.0
                                local_t2p_l2731_31cfe86c7f_19 = value_57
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
                value_58 = local_t2p_l2730_ab07790db6_18
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_59)
                _stmt_stack[-1].append(value_60)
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

_linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190 = False
def fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190(state, local_t2p_l2769_022f3063b1_0, local_t2p_l2770_a2500dc49a_1, local_t2p_l2771_750fd8f00f_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190"
    global _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190, unit_232313f05355, unit_51fda80c043a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsDeleteKeyMode_255704____9f95536190 = True
    with state._heap.frame(state, (local_t2p_l2769_022f3063b1_0, local_t2p_l2770_a2500dc49a_1, local_t2p_l2771_750fd8f00f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2769_022f3063b1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l2769_022f3063b1_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                    value_10 = value_9 == 1
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_11)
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
                value_13 = local_t2p_l2769_022f3063b1_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2770_a2500dc49a_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_97847____239d1ab8cf(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2771_750fd8f00f_2.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDeletePropertyMode_2819_9f08f2e617(state, value_15, value_20, value_22)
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

_linked_fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c = False
def fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, local_t2p_l2794_0ab71f0033_0):
    "Generated function: fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c"
    global _linked_fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c = True
    with state._heap.frame(state, (local_t2p_l2794_0ab71f0033_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2794_0ab71f0033_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l2794_0ab71f0033_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Cannot convert undefined or null to object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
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
                value_11 = local_t2p_l2794_0ab71f0033_0.get()
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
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

_linked_fn_t2p_rt_core_ts_jsRelational_265020____091bad6621 = False
def fn_t2p_rt_core_ts_jsRelational_265020____091bad6621(state, local_t2p_l2842_8fdfd07cf8_0, local_t2p_l2843_3e13e3fdcc_1, local_t2p_l2844_52f5119ac8_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRelational_265020____091bad6621"
    global _linked_fn_t2p_rt_core_ts_jsRelational_265020____091bad6621, unit_73e301235121, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsRelational_265020____091bad6621:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsRelational_265020____091bad6621 = True
    with state._heap.frame(state, (local_t2p_l2842_8fdfd07cf8_0, local_t2p_l2843_3e13e3fdcc_1, local_t2p_l2844_52f5119ac8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2842_8fdfd07cf8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("number")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2845_44f7e27253_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2845_44f7e27253_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2843_3e13e3fdcc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("number")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2846_5d05969dbe_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2846_5d05969dbe_14)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2847_1a874daf27_15 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2848_528ff7f745_16 = _roots.bind(_Cell(None, False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2845_44f7e27253_8
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 4
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l2846_5d05969dbe_14
                    value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                    value_24 = value_23 == 4
                    value_21 = value_24
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l2845_44f7e27253_8
                        if value_25.tag != 4:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l2846_5d05969dbe_14
                        if value_28.tag != 4:
                            raise PortableFault(1, None)
                        value_29 = value_28._read(0)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStringCompare_284259____9fe7a8da1e(state, value_27, value_30)
                        local_t2p_l2847_1a874daf27_15.value = value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l2848_528ff7f745_16.value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l2845_44f7e27253_8
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_34)
                        local_t2p_l2847_1a874daf27_15.value = value_35
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2846_5d05969dbe_14
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_38)
                        local_t2p_l2848_528ff7f745_16.value = value_39
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l2844_52f5119ac8_2.get()
                value_41 = value_40 == "Lt"
                if value_41:
                    try:
                        value_42 = local_t2p_l2847_1a874daf27_15.get()
                        value_43 = local_t2p_l2848_528ff7f745_16.get()
                        value_44 = value_42 < value_43
                        return value_44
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
                value_45 = local_t2p_l2844_52f5119ac8_2.get()
                value_46 = value_45 == "Le"
                if value_46:
                    try:
                        value_47 = local_t2p_l2847_1a874daf27_15.get()
                        value_48 = local_t2p_l2848_528ff7f745_16.get()
                        value_49 = value_47 <= value_48
                        return value_49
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
                value_50 = local_t2p_l2844_52f5119ac8_2.get()
                value_51 = value_50 == "Gt"
                if value_51:
                    try:
                        value_52 = local_t2p_l2847_1a874daf27_15.get()
                        value_53 = local_t2p_l2848_528ff7f745_16.get()
                        value_54 = value_52 > value_53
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
                value_55 = local_t2p_l2844_52f5119ac8_2.get()
                value_56 = value_55 == "Ge"
                if value_56:
                    try:
                        value_57 = local_t2p_l2847_1a874daf27_15.get()
                        value_58 = local_t2p_l2848_528ff7f745_16.get()
                        value_59 = value_57 >= value_58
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
                value_60 = _Cell("t2p: unknown source relational operation")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_60)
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

_linked_fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6 = False
def fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6(state, local_t2p_l2849_08d6962231_0, local_t2p_l2850_d0c9530586_1, local_t2p_l2851_bdb525e834_2):
    "Generated function: fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6"
    global _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_265702__06e184c6c6 = True
    with state._heap.frame(state, (local_t2p_l2849_08d6962231_0, local_t2p_l2850_d0c9530586_1, local_t2p_l2851_bdb525e834_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2849_08d6962231_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    try:
                        value_7 = local_t2p_l2849_08d6962231_0.get()
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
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
                value_9 = local_t2p_l2849_08d6962231_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2850_d0c9530586_1.get()
                if value_12:
                    value_13 = "toString"
                else:
                    value_13 = "valueOf"
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2852_530140f03a_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2852_530140f03a_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2852_530140f03a_15
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_19)
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l2852_530140f03a_15
                            value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l2849_08d6962231_0.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = _Vector([], 0)
                                    local_t2p_l2853_07ca7b0b3b_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l2853_07ca7b0b3b_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_23, value_26, value_31)
                            _stmt_stack[-1].append(value_32)
                            local_t2p_l2854_057b14c808_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l2854_057b14c808_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l2854_057b14c808_32
                            value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                            value_36 = value_35 != 6
                            if value_36:
                                try:
                                    value_37 = local_t2p_l2854_057b14c808_32
                                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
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
                value_39 = local_t2p_l2849_08d6962231_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2850_d0c9530586_1.get()
                if value_42:
                    value_43 = "valueOf"
                else:
                    value_43 = "toString"
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_41, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l2855_6f52219a3d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l2855_6f52219a3d_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l2855_6f52219a3d_45
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_49)
                if value_50:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l2855_6f52219a3d_45
                            value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l2849_08d6962231_0.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = _Vector([], 0)
                                    local_t2p_l2856_5d0ed34e59_57 = _roots.bind(_Cell(value_57))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_59 = _roots.keep(local_t2p_l2856_5d0ed34e59_57)
                                value_60 = value_59
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_53, value_56, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l2857_f78e45654b_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l2857_f78e45654b_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l2857_f78e45654b_62
                            value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                            value_66 = value_65 != 6
                            if value_66:
                                try:
                                    value_67 = local_t2p_l2857_f78e45654b_62
                                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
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
                value_69 = local_t2p_l2851_bdb525e834_2.get()
                value_70 = value_69 + "Cannot convert object to primitive value"
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_71)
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

_linked_fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c = False
def fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c(state, local_t2p_l2900_6ede755032_0, local_t2p_l2901_d47f5c823d_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c"
    global _linked_fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsParseInt_270321____5351159b7c = True
    with state._heap.frame(state, (local_t2p_l2900_6ede755032_0, local_t2p_l2901_d47f5c823d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l2900_6ede755032_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l2902_bd0ea40e7b_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l2902_bd0ea40e7b_6)
                    value_9 = value_8
                local_t2p_l2903_7675bd90fe_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2903_7675bd90fe_9)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2904_3277d39b56_10 = 0.0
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
                        value_12 = local_t2p_l2904_3277d39b56_10
                        value_13 = local_t2p_l2903_7675bd90fe_9
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = len(value_14.cells)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = float(value_16)
                        value_18 = value_12 < value_17
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l2903_7675bd90fe_9
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l2904_3277d39b56_10
                            value_23 = value_22
                            if math.isnan(value_23):
                                value_23 = 0
                            elif math.isinf(value_23):
                                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                            else:
                                value_23 = int(value_23)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            if value_24 < 0 or value_24 >= len(value_21.cells):
                                raise PortableFault(1, None)
                            value_25 = value_21.cells[value_24].get()
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = fn_t2p_rt_core_ts_isTrimmed_117873____436bf08725(state, value_26)
                            value_19 = value_27
                        value_28 = value_19
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_28:
                        break
                    try:
                        try:
                            value_29 = local_t2p_l2904_3277d39b56_10
                            value_30 = value_29 + 1.0
                            local_t2p_l2904_3277d39b56_10 = value_30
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
            try:
                local_t2p_l2905_f27de97a05_30 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l2904_3277d39b56_10
                value_33 = local_t2p_l2903_7675bd90fe_9
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = len(value_34.cells)
                value_36 = int(value_35) & ((1 << 64) - 1)
                value_37 = float(value_36)
                value_38 = value_32 < value_37
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l2903_7675bd90fe_9
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l2904_3277d39b56_10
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
                    value_46 = value_45 == 43.0
                    value_47 = value_46
                    if not value_46:
                        value_48 = local_t2p_l2903_7675bd90fe_9
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l2904_3277d39b56_10
                        value_51 = value_50
                        if math.isnan(value_51):
                            value_51 = 0
                        elif math.isinf(value_51):
                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                        else:
                            value_51 = int(value_51)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        if value_52 < 0 or value_52 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_53 = value_49.cells[value_52].get()
                        value_54 = value_53 == 45.0
                        value_47 = value_54
                    value_39 = value_47
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l2903_7675bd90fe_9
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l2904_3277d39b56_10
                        value_58 = value_57
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        if value_59 < 0 or value_59 >= len(value_56.cells):
                            raise PortableFault(1, None)
                        value_60 = value_56.cells[value_59].get()
                        value_61 = value_60 == 45.0
                        if value_61:
                            try:
                                value_62 = -(1.0)
                                local_t2p_l2905_f27de97a05_30 = value_62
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
                        value_63 = local_t2p_l2904_3277d39b56_10
                        value_64 = value_63 + 1.0
                        local_t2p_l2904_3277d39b56_10 = value_64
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
                value_65 = local_t2p_l2901_d47f5c823d_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa(state, value_67)
                local_t2p_l2906_b77548101b_68 = value_68
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2907_8fb35d0450_69 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l2906_b77548101b_68
                value_72 = value_71 != 0.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l2906_b77548101b_68
                        value_74 = value_73 < 2.0
                        value_75 = value_74
                        if not value_74:
                            value_76 = local_t2p_l2906_b77548101b_68
                            value_77 = value_76 > 36.0
                            value_75 = value_77
                        if value_75:
                            try:
                                if 0.0 == 0.0:
                                    value_78 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                else:
                                    value_78 = 0.0 / 0.0
                                return value_78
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
                        value_79 = local_t2p_l2906_b77548101b_68
                        value_80 = value_79 != 16.0
                        if value_80:
                            try:
                                local_t2p_l2907_8fb35d0450_69 = False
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
                        local_t2p_l2906_b77548101b_68 = 10.0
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
                value_81 = local_t2p_l2907_8fb35d0450_69
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l2904_3277d39b56_10
                    value_84 = value_83 + 1.0
                    value_85 = local_t2p_l2903_7675bd90fe_9
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = len(value_86.cells)
                    value_88 = int(value_87) & ((1 << 64) - 1)
                    value_89 = float(value_88)
                    value_90 = value_84 < value_89
                    value_82 = value_90
                value_91 = value_82
                if value_82:
                    value_92 = local_t2p_l2903_7675bd90fe_9
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    _stmt_stack[-1].append(value_93)
                    value_94 = local_t2p_l2904_3277d39b56_10
                    value_95 = value_94
                    if math.isnan(value_95):
                        value_95 = 0
                    elif math.isinf(value_95):
                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                    else:
                        value_95 = int(value_95)
                    value_96 = int(value_95) & ((1 << 64) - 1)
                    if value_96 < 0 or value_96 >= len(value_93.cells):
                        raise PortableFault(1, None)
                    value_97 = value_93.cells[value_96].get()
                    value_98 = value_97 == 48.0
                    value_91 = value_98
                value_99 = value_91
                if value_91:
                    value_100 = local_t2p_l2903_7675bd90fe_9
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100.get()
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l2904_3277d39b56_10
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
                    value_107 = value_106 == 120.0
                    value_108 = value_107
                    if not value_107:
                        value_109 = local_t2p_l2903_7675bd90fe_9
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l2904_3277d39b56_10
                        value_112 = value_111 + 1.0
                        value_113 = value_112
                        if math.isnan(value_113):
                            value_113 = 0
                        elif math.isinf(value_113):
                            value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                        else:
                            value_113 = int(value_113)
                        value_114 = int(value_113) & ((1 << 64) - 1)
                        if value_114 < 0 or value_114 >= len(value_110.cells):
                            raise PortableFault(1, None)
                        value_115 = value_110.cells[value_114].get()
                        value_116 = value_115 == 88.0
                        value_108 = value_116
                    value_99 = value_108
                if value_99:
                    try:
                        value_117 = local_t2p_l2904_3277d39b56_10
                        value_118 = value_117 + 2.0
                        local_t2p_l2904_3277d39b56_10 = value_118
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l2906_b77548101b_68 = 16.0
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
                value_119 = local_t2p_l2904_3277d39b56_10
                local_t2p_l2908_4886336e0d_119 = value_119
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
                        value_121 = local_t2p_l2904_3277d39b56_10
                        value_122 = local_t2p_l2903_7675bd90fe_9
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = len(value_123.cells)
                        value_125 = int(value_124) & ((1 << 64) - 1)
                        value_126 = float(value_125)
                        value_127 = value_121 < value_126
                        value_128 = value_127
                        if value_127:
                            value_129 = local_t2p_l2903_7675bd90fe_9
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l2904_3277d39b56_10
                            value_132 = value_131
                            if math.isnan(value_132):
                                value_132 = 0
                            elif math.isinf(value_132):
                                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                            else:
                                value_132 = int(value_132)
                            value_133 = int(value_132) & ((1 << 64) - 1)
                            if value_133 < 0 or value_133 >= len(value_130.cells):
                                raise PortableFault(1, None)
                            value_134 = value_130.cells[value_133].get()
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l2906_b77548101b_68
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_digitValue_267313____355028ecdf(state, value_135, value_137)
                            value_139 = value_138 >= 0.0
                            value_128 = value_139
                        value_140 = value_128
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_140:
                        break
                    try:
                        try:
                            value_141 = local_t2p_l2904_3277d39b56_10
                            value_142 = value_141 + 1.0
                            local_t2p_l2904_3277d39b56_10 = value_142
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
                value_143 = local_t2p_l2904_3277d39b56_10
                value_144 = local_t2p_l2908_4886336e0d_119
                value_145 = value_143 == value_144
                if value_145:
                    try:
                        if 0.0 == 0.0:
                            value_146 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_146 = 0.0 / 0.0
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
            _stmt_stack.append([])
            try:
                value_147 = local_t2p_l2906_b77548101b_68
                value_148 = value_147 == 10.0
                if value_148:
                    value_150 = local_t2p_l2903_7675bd90fe_9
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150.get()
                    _stmt_stack[-1].append(value_151)
                    value_152 = local_t2p_l2908_4886336e0d_119
                    value_153 = value_152
                    if math.isnan(value_153):
                        value_153 = 0
                    elif math.isinf(value_153):
                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                    else:
                        value_153 = int(value_153)
                    value_154 = int(value_153) & ((1 << 64) - 1)
                    value_155 = local_t2p_l2904_3277d39b56_10
                    value_156 = value_155
                    if math.isnan(value_156):
                        value_156 = 0
                    elif math.isinf(value_156):
                        value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                    else:
                        value_156 = int(value_156)
                    value_157 = int(value_156) & ((1 << 64) - 1)
                    if value_154 < 0 or value_157 < value_154 or value_157 > len(value_151.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_158 = _roots.keep(bytearray())
                    for value_159 in range(value_154, value_157):
                        value_160 = _roots.keep(value_151.cells[value_159].get())
                        if not (0 <= value_160 <= 65535) or int(value_160) != value_160:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_161 = int(value_160)
                        value_158.append(value_161 & 255)
                        value_158.append(value_161 >> 8)
                    try:
                        value_162 = value_158.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    if not _t2p_decimal_literal(value_162):
                        raise PortableFault(1, "t2p: internal: not a decimal literal")
                    value_163 = float(value_162)
                    value_149 = value_163
                else:
                    value_164 = local_t2p_l2903_7675bd90fe_9
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l2908_4886336e0d_119
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l2904_3277d39b56_10
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l2906_b77548101b_68
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_radixInteger_267993____c4d7f48167(state, value_165, value_167, value_169, value_171)
                    value_149 = value_172
                local_t2p_l2909_b7755bb608_172 = value_149
            except (_Return, _Thrown) as _stmt_error:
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
                value_174 = local_t2p_l2905_f27de97a05_30
                value_175 = local_t2p_l2909_b7755bb608_172
                value_176 = value_174 * value_175
                return value_176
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

_linked_fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75 = False
def fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75(state, local_t2p_l2936_ce54a83376_0, local_t2p_l2937_830ad60c4b_1):
    "Generated function: fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75"
    global _linked_fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_mathClz32_273454____da0e83cf75 = True
    with state._heap.frame(state, (local_t2p_l2936_ce54a83376_0, local_t2p_l2937_830ad60c4b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2937_830ad60c4b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToUint32_113276____e6ac028389(state, value_7)
                local_t2p_l2938_2c4543433e_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2938_2c4543433e_8
                value_11 = value_10 == 0.0
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell(32.0)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_12)
                        _stmt_stack[-1].append(value_13)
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
                local_t2p_l2939_cce6236fbd_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2938_2c4543433e_8
                value_16 = value_15 < 65536.0
                if value_16:
                    try:
                        value_17 = local_t2p_l2939_cce6236fbd_13
                        value_18 = value_17 + 16.0
                        local_t2p_l2939_cce6236fbd_13 = value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_19 = local_t2p_l2938_2c4543433e_8
                        value_20 = value_19 * 65536.0
                        local_t2p_l2938_2c4543433e_8 = value_20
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
                value_21 = local_t2p_l2938_2c4543433e_8
                value_22 = value_21 < 16777216.0
                if value_22:
                    try:
                        value_23 = local_t2p_l2939_cce6236fbd_13
                        value_24 = value_23 + 8.0
                        local_t2p_l2939_cce6236fbd_13 = value_24
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_25 = local_t2p_l2938_2c4543433e_8
                        value_26 = value_25 * 256.0
                        local_t2p_l2938_2c4543433e_8 = value_26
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
                value_27 = local_t2p_l2938_2c4543433e_8
                value_28 = value_27 < 268435456.0
                if value_28:
                    try:
                        value_29 = local_t2p_l2939_cce6236fbd_13
                        value_30 = value_29 + 4.0
                        local_t2p_l2939_cce6236fbd_13 = value_30
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_31 = local_t2p_l2938_2c4543433e_8
                        value_32 = value_31 * 16.0
                        local_t2p_l2938_2c4543433e_8 = value_32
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
                value_33 = local_t2p_l2938_2c4543433e_8
                value_34 = value_33 < 1073741824.0
                if value_34:
                    try:
                        value_35 = local_t2p_l2939_cce6236fbd_13
                        value_36 = value_35 + 2.0
                        local_t2p_l2939_cce6236fbd_13 = value_36
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_37 = local_t2p_l2938_2c4543433e_8
                        value_38 = value_37 * 4.0
                        local_t2p_l2938_2c4543433e_8 = value_38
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
                value_39 = local_t2p_l2938_2c4543433e_8
                value_40 = value_39 < 2147483648.0
                if value_40:
                    try:
                        value_41 = local_t2p_l2939_cce6236fbd_13
                        value_42 = value_41 + 1.0
                        local_t2p_l2939_cce6236fbd_13 = value_42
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
                value_43 = local_t2p_l2939_cce6236fbd_13
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_44)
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

_linked_fn_t2p_rt_core_ts_mathMax_274028____f38dac756d = False
def fn_t2p_rt_core_ts_mathMax_274028____f38dac756d(state, local_t2p_l2940_0287974719_0, local_t2p_l2941_324546b1cc_1):
    "Generated function: fn_t2p_rt_core_ts_mathMax_274028____f38dac756d"
    global _linked_fn_t2p_rt_core_ts_mathMax_274028____f38dac756d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mathMax_274028____f38dac756d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mathMax_274028____f38dac756d = True
    with state._heap.frame(state, (local_t2p_l2940_0287974719_0, local_t2p_l2941_324546b1cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = -(1.0)
                if 0.0 == 0.0:
                    value_4 = float('nan') if value_3 == 0.0 or math.isnan(value_3) else math.copysign(float('inf'), value_3 * math.copysign(1.0, 0.0))
                else:
                    value_4 = value_3 / 0.0
                local_t2p_l2942_6945542912_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2943_946d118f9d_5 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2944_180957de17_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l2944_180957de17_6
                            value_9 = local_t2p_l2941_324546b1cc_1.get()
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
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l2941_324546b1cc_1.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l2944_180957de17_6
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
                                _stmt_stack[-1].append(value_21)
                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_23)
                                local_t2p_l2945_7700bec1cd_24 = value_24
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l2945_7700bec1cd_24
                                value_27 = local_t2p_l2945_7700bec1cd_24
                                value_28 = value_26 != value_27
                                if value_28:
                                    try:
                                        local_t2p_l2943_946d118f9d_5 = True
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
                                value_29 = local_t2p_l2945_7700bec1cd_24
                                value_30 = local_t2p_l2942_6945542912_4
                                value_31 = value_29 > value_30
                                value_32 = value_31
                                if not value_31:
                                    value_33 = local_t2p_l2945_7700bec1cd_24
                                    value_34 = value_33 == 0.0
                                    value_35 = value_34
                                    if value_34:
                                        value_36 = local_t2p_l2942_6945542912_4
                                        value_37 = value_36 == 0.0
                                        value_35 = value_37
                                    value_38 = value_35
                                    if value_35:
                                        value_39 = local_t2p_l2942_6945542912_4
                                        if value_39 == 0.0:
                                            value_40 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_39))
                                        else:
                                            value_40 = 1.0 / value_39
                                        value_41 = value_40 < 0.0
                                        value_38 = value_41
                                    value_32 = value_38
                                if value_32:
                                    try:
                                        value_42 = local_t2p_l2945_7700bec1cd_24
                                        local_t2p_l2942_6945542912_4 = value_42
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
                                value_43 = local_t2p_l2944_180957de17_6
                                value_44 = value_43 + 1.0
                                local_t2p_l2944_180957de17_6 = value_44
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
                value_45 = local_t2p_l2943_946d118f9d_5
                if value_45:
                    if 0.0 == 0.0:
                        value_47 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                    else:
                        value_47 = 0.0 / 0.0
                    value_46 = value_47
                else:
                    value_48 = local_t2p_l2942_6945542912_4
                    value_46 = value_48
                value_49 = value_46
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_49,))
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_mathPow_274845____c377df817e = False
def fn_t2p_rt_core_ts_mathPow_274845____c377df817e(state, local_t2p_l2954_cbe89587fa_0, local_t2p_l2955_f5a85080ff_1):
    "Generated function: fn_t2p_rt_core_ts_mathPow_274845____c377df817e"
    global _linked_fn_t2p_rt_core_ts_mathPow_274845____c377df817e, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_mathPow_274845____c377df817e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_mathPow_274845____c377df817e = True
    with state._heap.frame(state, (local_t2p_l2954_cbe89587fa_0, local_t2p_l2955_f5a85080ff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: Math.pow needs its shared numeric operation")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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

_linked_fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3 = False
def fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3(state, local_t2p_l2987_500d4e8520_0, local_t2p_l2988_e06f566516_1):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3"
    global _linked_fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_parseFloatCall_278477____171905afc3 = True
    with state._heap.frame(state, (local_t2p_l2987_500d4e8520_0, local_t2p_l2988_e06f566516_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2988_e06f566516_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsParseFloat_269336____68606d68c8(state, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_11,))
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

_linked_fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9 = False
def fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9(state):
    "Generated function: fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9"
    global _linked_fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_functionPrototype_55121___25006653a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionPrototypeCall_571_eb797f6c01(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionPrototypeCall_571_eb797f6c01, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionPrototypeCall_571_eb797f6c01), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(9, [value_5, value_8])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_10)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_wellKnownSymbols_88500____9f17e1c060(state):
    "Generated function: fn_t2p_rt_core_ts_wellKnownSymbols_88500____9f17e1c060"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45801_2051a7f7f3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45801_2051a7f7f3_1)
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

_linked_fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7 = False
def fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_185715_done___ini_64504671c7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_185715____f740009824(state)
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

def fn_t2p_rt_core_ts_t2p_top_186603_done___ini_90312def8c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186603_done___ini_90312def8c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_186603____ddf48677f3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b = False
def fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_187015_done___ini_0b17543a8b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_187015____29b42194d7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667 = False
def fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc = False
def fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_187805_done___ini_9cac9675cc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_187805____bfdc53226f(state)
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

_linked_fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22 = False
def fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22(state):
    "Generated function: fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22"
    global _linked_fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_setIteratorPrototype_1890_3c84d12a22 = True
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

_linked_fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304 = False
def fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_293123____17606ce656(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_492be9bd82 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_mapClassCache_12178___ini_0a3fc24389(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a0c8575013 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectGlobalCache_12280___13de223f62(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6918c3c0f3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_objectPrototype_13686___i_e3019f540c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_71591d270b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_184016_done___ini_3162c3a654(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0106e9d501 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_185105_done___ini_787cc9e9c6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_7470d294b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_185764_done___ini_3c65829223(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_afd7f0b204 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_186093_done___ini_c96358c99d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_686922d099 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_187984_done___ini_f3f30efa94(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c1ecf0a670 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_188282_done___ini_5b61d25219(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_efb0196f23 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_realmJobFinalizers_288905_354fd28d17(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_14fa6f38e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_realmHostRelease_289148___862d59004c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c592ccd37c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_292550_done___ini_8a70ba1a5a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_733b2eaca9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_292923_done___ini_8902b3e04f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e8abbd61aa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_292987_done___ini_93fd1e6a39(state)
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

def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5891ddf643(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5891ddf643"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_core_ts_t2p_top_293123_done___ini_1fb421d304(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_ff9afc820c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_293200_done___ini_1726ae4d67(state)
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
