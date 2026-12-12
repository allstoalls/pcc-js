# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6 = False
def fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6"
    global _linked_fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6 = True
    with state._heap.frame(state, (local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l885_4a798794b6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l886_1e2d09f06c_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l887_cde8f3ad78_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l888_2e85d73c00_3.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetPropertyMode_39131___08bf27e020(state, value_7, value_11, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a7853d6fcd = False
def fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a7853d6fcd(state, local_t2p_l1076_f52cbb6b74_0, local_t2p_l1077_62f6da52b6_1, local_t2p_l1078_67d9741ce8_2):
    "Generated function: fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a7853d6fcd"
    global _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a7853d6fcd, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a7853d6fcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsEmptyGeneratorFunction__a7853d6fcd = True
    with state._heap.frame(state, (local_t2p_l1076_f52cbb6b74_0, local_t2p_l1077_62f6da52b6_1, local_t2p_l1078_67d9741ce8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1078_67d9741ce8_2.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_generatorFunctionPrototyp_efba821789(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1076_f52cbb6b74_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_generatorIteratorBoundary_48f2d243e2), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1077_62f6da52b6_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, [value_9, value_12, value_13, value_15])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = value_18
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_19,))
                _stmt_stack[-1].append(value_20)
                local_t2p_l1079_9cc8432b89_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1079_9cc8432b89_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("source generator instance")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_fccd93e365(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_26,))
                _stmt_stack[-1].append(value_27)
                local_t2p_l1080_1e6d6bb388_27 = value_27
                _roots.scopes[-1].append(local_t2p_l1080_1e6d6bb388_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l1079_9cc8432b89_20
                value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                value_31 = value_30 != 6
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l1079_9cc8432b89_20
                if value_33.tag != 6:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1076_f52cbb6b74_0.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_functionMetadata_60767____5856ab4fac(state, value_35, value_37, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l1079_9cc8432b89_20
                if value_40.tag != 6:
                    raise PortableFault(1, None)
                value_41 = value_40._read(0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1080_1e6d6bb388_27
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(False)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_42, value_43, value_46, value_47, value_48, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1079_9cc8432b89_20
                if value_51.tag != 6:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1078_67d9741ce8_2.get()
                if value_54:
                    value_55 = "AsyncGeneratorFunction.instance"
                else:
                    value_55 = "GeneratorFunction.instance"
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsInstallNativeProperties_43e6a237be(state, value_53, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_58 = local_t2p_l1079_9cc8432b89_20
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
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

_linked_fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628 = False
def fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, local_t2p_l1155_4e1c5f6b6a_0, local_t2p_l1156_b2736ff5fa_1):
    "Generated function: fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628"
    global _linked_fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628 = True
    with state._heap.frame(state, (local_t2p_l1155_4e1c5f6b6a_0, local_t2p_l1156_b2736ff5fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1155_4e1c5f6b6a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1156_b2736ff5fa_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1155_4e1c5f6b6a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstructTarget_74957___ae2d735981(state, value_5, value_7, value_10)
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

_linked_fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9 = False
def fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9(state, local_t2p_l1251_5e5d7c8318_0):
    "Generated function: fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9"
    global _linked_fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9, unit_73e301235121, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolForKey_91413____bdaf7970e9 = True
    with state._heap.frame(state, (local_t2p_l1251_5e5d7c8318_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1252_ccf57baf2e_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l1252_ccf57baf2e_1
                            value_4 = state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26.get()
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
                                value_11 = state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l1252_ccf57baf2e_1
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
                                value_19 = local_t2p_l1251_5e5d7c8318_0.get()
                                value_20 = value_18 == value_19
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l1252_ccf57baf2e_1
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
                                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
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
                                value_30 = local_t2p_l1252_ccf57baf2e_1
                                value_31 = value_30 + 1.0
                                local_t2p_l1252_ccf57baf2e_1 = value_31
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
                value_33 = local_t2p_l1251_5e5d7c8318_0.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_73e301235121.fn_t2p_rt_core_ts_symbolCreate_91149____b2c611bb61(state, value_32, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l1253_e44fae6421_36 = value_36
                _roots.scopes[-1].append(local_t2p_l1253_e44fae6421_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = state.global_t2p_rt_core_ts_symbolRegistry_88451____fe0d628d26.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l1251_5e5d7c8318_0.get()
                        value_41 = local_t2p_l1253_e44fae6421_36
                        value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_88393_3d957ebd2b(value_40, value_42)
                        local_t2p_l1254_322aa9bc6c_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1254_322aa9bc6c_43)
                    value_46 = value_45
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
            try:
                value_49 = local_t2p_l1253_e44fae6421_36
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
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

_linked_fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708 = False
def fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708(state, local_t2p_l1321_25514f801d_0, local_t2p_l1322_756a391089_1, local_t2p_l1323_d093f98300_2, local_t2p_l1324_4e4b2a8f03_3, local_t2p_l1325_1b71715160_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708"
    global _linked_fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_defineComputedMethod_9964_6e36510708 = True
    with state._heap.frame(state, (local_t2p_l1321_25514f801d_0, local_t2p_l1322_756a391089_1, local_t2p_l1323_d093f98300_2, local_t2p_l1324_4e4b2a8f03_3, local_t2p_l1325_1b71715160_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1321_25514f801d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 != 6
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l1323_d093f98300_2.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 != 6
                    value_9 = value_12
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: computed method needs an object and callable")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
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
                value_15 = local_t2p_l1322_756a391089_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_17)
                local_t2p_l1326_d8536add1b_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1322_756a391089_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 5
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1322_756a391089_1.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23.tag != 5:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(0)
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        if value_26:
                            value_28 = local_t2p_l1322_756a391089_1.get()
                            _stmt_stack[-1].append(value_28)
                            if value_28.tag != 5:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                            value_32 = "[" + value_31
                            value_33 = value_32 + "]"
                            value_27 = value_33
                        else:
                            value_27 = ""
                        local_t2p_l1326_d8536add1b_18 = value_27
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_34 = local_t2p_l1324_4e4b2a8f03_3.get()
                value_35 = value_34 == "get"
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l1324_4e4b2a8f03_3.get()
                    value_38 = value_37 == "set"
                    value_36 = value_38
                if value_36:
                    try:
                        value_39 = local_t2p_l1324_4e4b2a8f03_3.get()
                        value_40 = value_39 + " "
                        value_41 = local_t2p_l1326_d8536add1b_18
                        value_42 = value_40 + value_41
                        local_t2p_l1326_d8536add1b_18 = value_42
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
                value_43 = local_t2p_l1323_d093f98300_2.get()
                if value_43.tag != 6:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                value_47 = _storage._copy_798546d244897c(value_46, False)
                local_t2p_l1327_535037eea0_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1327_535037eea0_47)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1327_535037eea0_47
                value_51 = _storage._read_tag_798546d244897c(value_49, _stmt_stack[-1])
                value_52 = value_51 == 5
                if value_52:
                    try:
                        value_53 = None
                        try:
                            value_55 = local_t2p_l1323_d093f98300_2.get()
                            if value_55.tag != 6:
                                raise PortableFault(1, None)
                            value_56 = value_55._read(0)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_54 = value_57
                        except PortableFault as value_58:
                            value_53 = value_58
                            value_54 = None
                        value_59 = local_t2p_l1326_d8536add1b_18
                        value_60 = _Cell(value_59)
                        value_61 = local_t2p_l1327_535037eea0_47
                        if value_61.tag != 5:
                            raise PortableFault(1, None)
                        value_62 = value_61.cells[1].get()
                        value_63 = _Cell(value_62)
                        value_64 = local_t2p_l1327_535037eea0_47
                        if value_64.tag != 5:
                            raise PortableFault(1, None)
                        value_65 = value_64.cells[2].get()
                        value_66 = _Cell(value_65)
                        value_67 = local_t2p_l1327_535037eea0_47
                        if value_67.tag != 5:
                            raise PortableFault(1, None)
                        value_68 = value_67.cells[3].get()
                        value_69 = _Cell(value_68)
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(5, [value_60, value_63, value_66, value_69])
                        if value_53 is not None:
                            raise value_53
                        value_54._cell(5).value = _storage._store_798546d244897c(value_54._cell(5).value, value_70)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l1327_535037eea0_47
                        value_73 = _storage._read_tag_798546d244897c(value_71, _stmt_stack[-1])
                        value_74 = value_73 == 4
                        if value_74:
                            try:
                                value_75 = None
                                try:
                                    value_77 = local_t2p_l1323_d093f98300_2.get()
                                    if value_77.tag != 6:
                                        raise PortableFault(1, None)
                                    value_78 = value_77._read(0)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    value_76 = value_79
                                except PortableFault as value_80:
                                    value_75 = value_80
                                    value_76 = None
                                value_81 = local_t2p_l1326_d8536add1b_18
                                value_82 = _Cell(value_81)
                                value_83 = local_t2p_l1327_535037eea0_47
                                if value_83.tag != 4:
                                    raise PortableFault(1, None)
                                value_84 = value_83.cells[1].get()
                                value_85 = _Cell(value_84)
                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(4, [value_82, value_85])
                                if value_75 is not None:
                                    raise value_75
                                value_76._cell(5).value = _storage._store_798546d244897c(value_76._cell(5).value, value_86)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l1327_535037eea0_47
                                value_89 = _storage._read_tag_798546d244897c(value_87, _stmt_stack[-1])
                                value_90 = value_89 == 7
                                if value_90:
                                    try:
                                        value_91 = None
                                        try:
                                            value_93 = local_t2p_l1323_d093f98300_2.get()
                                            if value_93.tag != 6:
                                                raise PortableFault(1, None)
                                            value_94 = value_93._read(0)
                                            if value_94 is None:
                                                raise PortableFault(1, None)
                                            value_95 = value_94.get()
                                            value_92 = value_95
                                        except PortableFault as value_96:
                                            value_91 = value_96
                                            value_92 = None
                                        value_97 = local_t2p_l1326_d8536add1b_18
                                        value_98 = _Cell(value_97)
                                        value_99 = local_t2p_l1327_535037eea0_47
                                        if value_99.tag != 7:
                                            raise PortableFault(1, None)
                                        value_100 = value_99.cells[1].get()
                                        value_101 = _Cell(value_100)
                                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(7, [value_98, value_101])
                                        if value_91 is not None:
                                            raise value_91
                                        value_92._cell(5).value = _storage._store_798546d244897c(value_92._cell(5).value, value_102)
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
                    except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l1323_d093f98300_2.get()
                _stmt_stack[-1].append(value_103)
                if value_103.tag != 6:
                    raise PortableFault(1, None)
                value_104 = value_103._read(0)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("name")
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l1326_d8536add1b_18
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(False)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(False)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_105, value_106, value_110, value_111, value_112, value_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l1324_4e4b2a8f03_3.get()
                value_116 = value_115 == "get"
                if value_116:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l1321_25514f801d_0.get()
                        _stmt_stack[-1].append(value_117)
                        if value_117.tag != 6:
                            raise PortableFault(1, None)
                        value_118 = value_117._read(0)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l1322_756a391089_1.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l1323_d093f98300_2.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l1325_1b71715160_4.get()
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_73e301235121.fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, value_119, value_122, value_125, value_127, value_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                        value_131 = local_t2p_l1324_4e4b2a8f03_3.get()
                        value_132 = value_131 == "set"
                        if value_132:
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l1321_25514f801d_0.get()
                                _stmt_stack[-1].append(value_133)
                                if value_133.tag != 6:
                                    raise PortableFault(1, None)
                                value_134 = value_133._read(0)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = local_t2p_l1322_756a391089_1.get()
                                _stmt_stack[-1].append(value_136)
                                value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = local_t2p_l1323_d093f98300_2.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l1325_1b71715160_4.get()
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = unit_73e301235121.fn_t2p_rt_core_ts_defineAccessorKey_29515___1011c05058(state, value_135, value_138, value_140, value_143, value_145)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                                value_147 = local_t2p_l1321_25514f801d_0.get()
                                _stmt_stack[-1].append(value_147)
                                if value_147.tag != 6:
                                    raise PortableFault(1, None)
                                value_148 = value_147._read(0)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = local_t2p_l1322_756a391089_1.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _storage._copy_37f69ecb266d05(value_150, False)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = local_t2p_l1323_d093f98300_2.get()
                                _stmt_stack[-1].append(value_153)
                                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l1325_1b71715160_4.get()
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(True)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell(True)
                                _stmt_stack[-1].append(value_159)
                                value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_27552____09d15ba6b7(state, value_149, value_152, value_155, value_157, value_158, value_159)
                            except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsToString_107032____89a18ad061 = False
def fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, local_t2p_l1382_39d7107cdb_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToString_107032____89a18ad061"
    global _linked_fn_t2p_rt_core_ts_jsToString_107032____89a18ad061, unit_73e301235121, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsToString_107032____89a18ad061:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsToString_107032____89a18ad061 = True
    with state._heap.frame(state, (local_t2p_l1382_39d7107cdb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l1382_39d7107cdb_0.get()
                    value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
                    local_t2p_l1383_af411e62a2_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l1383_af411e62a2_3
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
                            value_7 = local_t2p_l1383_af411e62a2_3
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
                                    value_9 = local_t2p_l1383_af411e62a2_3
                                    value_10 = value_9 == 2
                                    if value_10:
                                        def value_11():
                                            nonlocal local_t2p_l1383_af411e62a2_3
                                            _stmt_stack.append([])
                                            try:
                                                value_12 = local_t2p_l1382_39d7107cdb_0.get()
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
                                            nonlocal local_t2p_l1383_af411e62a2_3
                                            with _roots.heap.statement_context:
                                                value_16 = local_t2p_l1383_af411e62a2_3
                                                value_17 = value_16 == 3
                                                if value_17:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_18 = local_t2p_l1382_39d7107cdb_0.get()
                                                                if value_18.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_19 = value_18._read(0)
                                                                local_t2p_l1384_fdd4fd397e_19 = value_19
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_21 = local_t2p_l1384_fdd4fd397e_19
                                                            value_22 = value_21 == 0.0
                                                            if value_22:
                                                                value_23 = "0"
                                                            else:
                                                                value_24 = local_t2p_l1384_fdd4fd397e_19
                                                                value_25 = _roots.keep(_t2p_float_text(value_24, 64, "Decimal"))
                                                                value_23 = value_25
                                                            value_26 = _roots.keep(value_23)
                                                        value_27 = "" + value_26
                                                        value_28 = value_27 + ""
                                                        raise _Return(value_28)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_29 = local_t2p_l1383_af411e62a2_3
                                                        value_30 = value_29 == 4
                                                        if value_30:
                                                            with _roots.heap.statement_context:
                                                                value_31 = local_t2p_l1382_39d7107cdb_0.get()
                                                                _stmt_stack[-1].append(value_31)
                                                                if value_31.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_32 = value_31._read(0)
                                                                raise _Return(value_32)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_33 = local_t2p_l1383_af411e62a2_3
                                                                value_34 = value_33 == 5
                                                                if value_34:
                                                                    with _roots.heap.statement_context:
                                                                        value_35 = _Cell("Cannot convert a Symbol value to a string")
                                                                        _stmt_stack[-1].append(value_35)
                                                                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_35)
                                                                        _stmt_stack[-1].append(value_36)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return("")
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_37 = local_t2p_l1383_af411e62a2_3
                                                                        value_38 = value_37 == 6
                                                                        if value_38:
                                                                            with _roots.heap.statement_context:
                                                                                value_39 = local_t2p_l1382_39d7107cdb_0.get()
                                                                                _stmt_stack[-1].append(value_39)
                                                                                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                                                                _stmt_stack[-1].append(value_40)
                                                                                value_41 = _Cell(value_40)
                                                                                _stmt_stack[-1].append(value_41)
                                                                                value_42 = _Cell("string")
                                                                                _stmt_stack[-1].append(value_42)
                                                                                value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_41, value_42)
                                                                                _stmt_stack[-1].append(value_43)
                                                                                value_44 = _Cell(value_43)
                                                                                _stmt_stack[-1].append(value_44)
                                                                                value_45 = fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_44)
                                                                                raise _Return(value_45)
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

_linked_fn_t2p_rt_core_ts_stringAt_114630____c8556c1156 = False
def fn_t2p_rt_core_ts_stringAt_114630____c8556c1156(state, local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1):
    "Generated function: fn_t2p_rt_core_ts_stringAt_114630____c8556c1156"
    global _linked_fn_t2p_rt_core_ts_stringAt_114630____c8556c1156, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringAt_114630____c8556c1156:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringAt_114630____c8556c1156 = True
    with state._heap.frame(state, (local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1455_12aa55b642_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("at")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1457_fed9838c88_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1456_c9ca9afa10_1.get()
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
                local_t2p_l1458_85e10000f8_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1458_85e10000f8_14
                value_17 = value_16 >= 0.0
                if value_17:
                    value_19 = local_t2p_l1458_85e10000f8_14
                    value_18 = value_19
                else:
                    value_20 = local_t2p_l1457_fed9838c88_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = local_t2p_l1458_85e10000f8_14
                    value_26 = value_24 + value_25
                    value_18 = value_26
                local_t2p_l1459_5bea5bb229_26 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1459_5bea5bb229_26
                value_29 = value_28 < 0.0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l1459_5bea5bb229_26
                    value_32 = local_t2p_l1457_fed9838c88_7
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = value_31 >= value_36
                    value_30 = value_37
                if value_30:
                    try:
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1457_fed9838c88_7
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l1459_5bea5bb229_26
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1459_5bea5bb229_26
                value_44 = value_43 + 1.0
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_40, value_42, value_45)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b = False
def fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b(state, local_t2p_l1460_7bb92ece33_0, local_t2p_l1461_aebc4dd60f_1):
    "Generated function: fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b"
    global _linked_fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringIndexOf_114917____89f2cf7b2b = True
    with state._heap.frame(state, (local_t2p_l1460_7bb92ece33_0, local_t2p_l1461_aebc4dd60f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1460_7bb92ece33_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("indexOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1462_2b7c72c32e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1462_2b7c72c32e_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1461_aebc4dd60f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_argUnits_110910____2470e3c625(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1463_1d138152f1_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1463_1d138152f1_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1461_aebc4dd60f_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_18)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1462_2b7c72c32e_7
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_20, value_21, value_27)
                local_t2p_l1464_3128207296_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l1462_2b7c72c32e_7
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l1463_1d138152f1_12
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1464_3128207296_28
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_31, value_33, value_35)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_37)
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

_linked_fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15 = False
def fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15(state, local_t2p_l1492_348720cefc_0, local_t2p_l1493_3e03d262cd_1):
    "Generated function: fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15"
    global _linked_fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringSubstring_116986____a748bdfc15 = True
    with state._heap.frame(state, (local_t2p_l1492_348720cefc_0, local_t2p_l1493_3e03d262cd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1492_348720cefc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("substring")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_thisUnits_110790____246ca9039d(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1494_94e871ed7a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1493_3e03d262cd_1.get()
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
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1494_94e871ed7a_7
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_15, value_16, value_22)
                local_t2p_l1495_4f1b626b35_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1493_3e03d262cd_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l1496_8947c97303_28 = value_28
                _roots.scopes[-1].append(local_t2p_l1496_8947c97303_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l1496_8947c97303_28
                value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                value_32 = value_31 == 0
                if value_32:
                    value_34 = local_t2p_l1494_94e871ed7a_7
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = len(value_35.cells)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    value_38 = float(value_37)
                    value_33 = value_38
                else:
                    value_39 = local_t2p_l1496_8947c97303_28
                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_107_e55b48200d(state, value_41)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(0.0)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l1494_94e871ed7a_7
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = len(value_46.cells)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    value_49 = float(value_48)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_clamp_112495____7ff7b69201(state, value_43, value_44, value_50)
                    value_33 = value_51
                local_t2p_l1497_9cb091352b_51 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l1495_4f1b626b35_23
                value_54 = local_t2p_l1497_9cb091352b_51
                value_55 = value_53 < value_54
                if value_55:
                    value_57 = local_t2p_l1494_94e871ed7a_7
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l1495_4f1b626b35_23
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l1497_9cb091352b_51
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_58, value_60, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_56 = value_63
                else:
                    value_64 = local_t2p_l1494_94e871ed7a_7
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1497_9cb091352b_51
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1495_4f1b626b35_23
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_65, value_67, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_56 = value_70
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

_linked_fn_t2p_rt_core_ts_stringConcat_120612____288059c09d = False
def fn_t2p_rt_core_ts_stringConcat_120612____288059c09d(state, local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1):
    "Generated function: fn_t2p_rt_core_ts_stringConcat_120612____288059c09d"
    global _linked_fn_t2p_rt_core_ts_stringConcat_120612____288059c09d, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringConcat_120612____288059c09d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringConcat_120612____288059c09d = True
    with state._heap.frame(state, (local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1549_3e30524fd5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("concat")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_5, value_6)
                local_t2p_l1551_ca47dee3aa_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1552_aea2c7e525_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l1552_aea2c7e525_8
                            value_11 = local_t2p_l1550_3ce6083f5f_1.get()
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
                                value_18 = local_t2p_l1551_ca47dee3aa_7
                                value_19 = local_t2p_l1550_3ce6083f5f_1.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l1552_aea2c7e525_8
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
                                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_26)
                                value_28 = value_18 + value_27
                                local_t2p_l1551_ca47dee3aa_7 = value_28
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_29 = local_t2p_l1552_aea2c7e525_8
                                value_30 = value_29 + 1.0
                                local_t2p_l1552_aea2c7e525_8 = value_30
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
                value_31 = local_t2p_l1551_ca47dee3aa_7
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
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

_linked_fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48 = False
def fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3):
    "Generated function: fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48"
    global _linked_fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_replaceUnits_123463____aea3bf6a48 = True
    with state._heap.frame(state, (local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1586_768e866e13_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1588_00f54d98b5_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_thisString_110544____8ed1d8da1a(state, value_7, value_9)
                local_t2p_l1590_bf43ab69f7_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1587_003c71ccc2_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1591_6a01b3a610_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1591_6a01b3a610_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_17 = local_t2p_l1590_bf43ab69f7_10
                        value_18 = value_17.encode('utf-16-le')
                        def value_19(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_20 = value_19(value_18)
                        local_t2p_l1592_e56ce52d78_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l1592_e56ce52d78_20)
                    value_23 = value_22
                local_t2p_l1593_28a1848bf9_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_25 = local_t2p_l1591_6a01b3a610_15
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_27)
                        value_29 = value_28.encode('utf-16-le')
                        def value_30(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_31 = _roots.keep(value_30(value_29))
                        local_t2p_l1594_3dcc330c67_31 = _roots.bind(_Cell(value_31))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l1594_3dcc330c67_31)
                    value_34 = value_33
                local_t2p_l1595_1da9b876fe_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l1587_003c71ccc2_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(1.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l1596_c4e2ed7e59_39 = value_39
                _roots.scopes[-1].append(local_t2p_l1596_c4e2ed7e59_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1596_c4e2ed7e59_39
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_43)
                local_t2p_l1597_81ec187a82_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = _Vector([], 0)
                        local_t2p_l1598_3960fbc2a8_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l1598_3960fbc2a8_46)
                    value_49 = value_48
                local_t2p_l1599_184872641d_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1597_81ec187a82_44
                value_52 = not (value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l1596_c4e2ed7e59_39
                                value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_55)
                                value_57 = value_56.encode('utf-16-le')
                                def value_58(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_59 = _roots.keep(value_58(value_57))
                                local_t2p_l1600_5e2900c696_59 = _roots.bind(_Cell(value_59))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l1600_5e2900c696_59)
                            value_62 = value_61
                        local_t2p_l1599_184872641d_49.value = value_62
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                        value_63 = _Vector([], 0)
                        local_t2p_l1601_90253dd017_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l1601_90253dd017_63)
                    value_66 = value_65
                local_t2p_l1602_96c3d7e989_66 = value_66
                _roots.scopes[-1].append(local_t2p_l1602_96c3d7e989_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l1595_1da9b876fe_34.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72 > 0.0
                if value_73:
                    value_75 = local_t2p_l1595_1da9b876fe_34.get()
                    _stmt_stack[-1].append(value_75)
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_77 = len(value_76.cells)
                    value_78 = int(value_77) & ((1 << 64) - 1)
                    value_79 = float(value_78)
                    value_74 = value_79
                else:
                    value_74 = 1.0
                local_t2p_l1603_f1dcd035a8_79 = value_74
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l1593_28a1848bf9_23.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l1595_1da9b876fe_34.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(0.0)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_82, value_84, value_85)
                local_t2p_l1604_f70011fe1b_86 = value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_88 = local_t2p_l1604_f70011fe1b_86
                        value_89 = value_88 >= 0.0
                        value_90 = value_89
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_90:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l1602_96c3d7e989_66
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l1604_f70011fe1b_86
                            value_94 = value_92.capacity
                            try:
                                value_92.cells.append(_Cell(value_93))
                                value_95 = len(value_92.cells)
                                value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                if value_92.capacity != value_94:
                                    value_92.owner = object()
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
                            value_96 = local_t2p_l1589_cb5f17c588_3.get()
                            value_97 = not (value_96)
                            if value_97:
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
                            value_98 = local_t2p_l1593_28a1848bf9_23.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l1595_1da9b876fe_34.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l1604_f70011fe1b_86
                            value_103 = local_t2p_l1603_f1dcd035a8_79
                            value_104 = value_102 + value_103
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_232313f05355.fn_t2p_rt_core_ts_unitsIndexOf_112853____798238ba66(state, value_99, value_101, value_105)
                            local_t2p_l1604_f70011fe1b_86 = value_106
                        except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l1602_96c3d7e989_66
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = len(value_108.cells)
                value_110 = int(value_109) & ((1 << 64) - 1)
                value_111 = float(value_110)
                value_112 = value_111 == 0.0
                if value_112:
                    try:
                        value_113 = local_t2p_l1590_bf43ab69f7_10
                        value_114 = value_113
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_114,))
                        _roots.operands[0].append(value_115)
                        return value_115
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
                        value_116 = _Vector([], 0)
                        local_t2p_l1605_60750d9a57_116 = _roots.bind(_Cell(value_116))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_118 = _roots.keep(local_t2p_l1605_60750d9a57_116)
                    value_119 = value_118
                local_t2p_l1606_9baef8b129_119 = _roots.bind(_Cell(value_119))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1607_c66fa577de_120 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l1608_e83a8139ff_121 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_123 = local_t2p_l1608_e83a8139ff_121
                            value_124 = local_t2p_l1602_96c3d7e989_66
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            value_126 = len(value_125.cells)
                            value_127 = int(value_126) & ((1 << 64) - 1)
                            value_128 = float(value_127)
                            value_129 = value_123 < value_128
                            value_130 = value_129
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_130:
                            break
                        try:
                            try:
                                value_131 = local_t2p_l1602_96c3d7e989_66
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                value_133 = local_t2p_l1608_e83a8139ff_121
                                value_134 = value_133
                                if math.isnan(value_134):
                                    value_134 = 0
                                elif math.isinf(value_134):
                                    value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                else:
                                    value_134 = int(value_134)
                                value_135 = int(value_134) & ((1 << 64) - 1)
                                if value_135 < 0 or value_135 >= len(value_132.cells):
                                    raise PortableFault(1, None)
                                value_136 = value_132.cells[value_135].get()
                                local_t2p_l1609_1393d963e2_136 = value_136
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    value_138 = local_t2p_l1607_c66fa577de_120
                                    local_t2p_l1610_c5bb484954_138 = value_138
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_140 = local_t2p_l1610_c5bb484954_138
                                            value_141 = local_t2p_l1609_1393d963e2_136
                                            value_142 = value_140 < value_141
                                            value_143 = value_142
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_143:
                                            break
                                        try:
                                            def value_144():
                                                nonlocal local_t2p_l1590_bf43ab69f7_10, local_t2p_l1597_81ec187a82_44, local_t2p_l1603_f1dcd035a8_79, local_t2p_l1604_f70011fe1b_86, local_t2p_l1607_c66fa577de_120, local_t2p_l1608_e83a8139ff_121, local_t2p_l1609_1393d963e2_136, local_t2p_l1610_c5bb484954_138
                                                with _roots.heap.statement_context:
                                                    value_145 = local_t2p_l1606_9baef8b129_119.get()
                                                    _stmt_stack[-1].append(value_145)
                                                    if value_145 is None:
                                                        raise PortableFault(1, None)
                                                    value_146 = value_145.get()
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = local_t2p_l1593_28a1848bf9_23.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = local_t2p_l1610_c5bb484954_138
                                                    value_150 = value_149
                                                    if math.isnan(value_150):
                                                        value_150 = 0
                                                    elif math.isinf(value_150):
                                                        value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                                    else:
                                                        value_150 = int(value_150)
                                                    value_151 = int(value_150) & ((1 << 64) - 1)
                                                    if value_151 < 0 or value_151 >= len(value_148.cells):
                                                        raise PortableFault(1, None)
                                                    value_152 = value_148.cells[value_151].get()
                                                    value_153 = value_146.capacity
                                                    try:
                                                        value_146.cells.append(_Cell(value_152))
                                                        value_154 = len(value_146.cells)
                                                        value_146.capacity = value_153 if value_154 <= value_153 else max(value_154, max(1, value_153 * 2))
                                                        if value_146.capacity != value_153:
                                                            value_146.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_144()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_155():
                                                nonlocal local_t2p_l1590_bf43ab69f7_10, local_t2p_l1597_81ec187a82_44, local_t2p_l1603_f1dcd035a8_79, local_t2p_l1604_f70011fe1b_86, local_t2p_l1607_c66fa577de_120, local_t2p_l1608_e83a8139ff_121, local_t2p_l1609_1393d963e2_136, local_t2p_l1610_c5bb484954_138
                                                try:
                                                    value_156 = local_t2p_l1610_c5bb484954_138
                                                    value_157 = value_156 + 1.0
                                                    local_t2p_l1610_c5bb484954_138 = value_157
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_155()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_158 = local_t2p_l1597_81ec187a82_44
                                if value_158:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_159 = local_t2p_l1596_c4e2ed7e59_39
                                            value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = _Cell(value_162)
                                            _stmt_stack[-1].append(value_163)
                                            def value_164():
                                                nonlocal local_t2p_l1590_bf43ab69f7_10, local_t2p_l1597_81ec187a82_44, local_t2p_l1603_f1dcd035a8_79, local_t2p_l1604_f70011fe1b_86, local_t2p_l1607_c66fa577de_120, local_t2p_l1608_e83a8139ff_121, local_t2p_l1609_1393d963e2_136
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_165 = local_t2p_l1595_1da9b876fe_34.get()
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = local_t2p_l1595_1da9b876fe_34.get()
                                                        _stmt_stack[-1].append(value_168)
                                                        if value_168 is None:
                                                            raise PortableFault(1, None)
                                                        value_169 = value_168.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = len(value_169.cells)
                                                        value_171 = int(value_170) & ((1 << 64) - 1)
                                                        value_172 = float(value_171)
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_166, value_167, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = local_t2p_l1609_1393d963e2_136
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_num_110405____fbf3510578(state, value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l1590_bf43ab69f7_10
                                                        value_181 = value_180
                                                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_181,))
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _roots.keep(_Vector([value_175, value_179, value_183], 3))
                                                        local_t2p_l1611_a7bad2e2da_184 = _roots.bind(_Cell(value_184))
                                                    value_186 = _roots.keep(local_t2p_l1611_a7bad2e2da_184)
                                                    value_187 = value_186
                                                return value_187
                                            value_188 = _roots.keep(value_164())
                                            value_189 = _Cell(value_188)
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_161, value_163, value_189)
                                            _stmt_stack[-1].append(value_190)
                                            local_t2p_l1612_1332455529_190 = _roots.bind(_Cell(value_190))
                                        with _roots.heap.statement_context:
                                            def value_192():
                                                nonlocal local_t2p_l1590_bf43ab69f7_10, local_t2p_l1597_81ec187a82_44, local_t2p_l1603_f1dcd035a8_79, local_t2p_l1604_f70011fe1b_86, local_t2p_l1607_c66fa577de_120, local_t2p_l1608_e83a8139ff_121, local_t2p_l1609_1393d963e2_136
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_193 = local_t2p_l1612_1332455529_190.get()
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell(value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_195)
                                                        value_197 = value_196.encode('utf-16-le')
                                                        def value_198(raw):
                                                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                        value_199 = _roots.keep(value_198(value_197))
                                                        local_t2p_l1613_74a1aac59d_199 = _roots.bind(_Cell(value_199))
                                                    value_201 = _roots.keep(local_t2p_l1613_74a1aac59d_199)
                                                    value_202 = value_201
                                                return value_202
                                            value_203 = _roots.keep(value_192())
                                            local_t2p_l1614_dc3e676bc8_203 = _roots.bind(_Cell(value_203))
                                        with _roots.heap.statement_context:
                                            def value_205():
                                                nonlocal local_t2p_l1590_bf43ab69f7_10, local_t2p_l1597_81ec187a82_44, local_t2p_l1603_f1dcd035a8_79, local_t2p_l1604_f70011fe1b_86, local_t2p_l1607_c66fa577de_120, local_t2p_l1608_e83a8139ff_121, local_t2p_l1609_1393d963e2_136
                                                try:
                                                    local_t2p_l1615_5019fb7d16_205 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_207 = local_t2p_l1615_5019fb7d16_205
                                                            value_208 = local_t2p_l1614_dc3e676bc8_203.get()
                                                            if value_208 is None:
                                                                raise PortableFault(1, None)
                                                            value_209 = value_208.get()
                                                            value_210 = len(value_209.cells)
                                                            value_211 = int(value_210) & ((1 << 64) - 1)
                                                            value_212 = float(value_211)
                                                            value_213 = value_207 < value_212
                                                            value_214 = value_213
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_214:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_215 = local_t2p_l1606_9baef8b129_119.get()
                                                                _stmt_stack[-1].append(value_215)
                                                                if value_215 is None:
                                                                    raise PortableFault(1, None)
                                                                value_216 = value_215.get()
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = local_t2p_l1614_dc3e676bc8_203.get()
                                                                _stmt_stack[-1].append(value_217)
                                                                if value_217 is None:
                                                                    raise PortableFault(1, None)
                                                                value_218 = value_217.get()
                                                                _stmt_stack[-1].append(value_218)
                                                                value_219 = local_t2p_l1615_5019fb7d16_205
                                                                value_220 = value_219
                                                                if math.isnan(value_220):
                                                                    value_220 = 0
                                                                elif math.isinf(value_220):
                                                                    value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                                                                else:
                                                                    value_220 = int(value_220)
                                                                value_221 = int(value_220) & ((1 << 64) - 1)
                                                                if value_221 < 0 or value_221 >= len(value_218.cells):
                                                                    raise PortableFault(1, None)
                                                                value_222 = value_218.cells[value_221].get()
                                                                value_223 = value_216.capacity
                                                                try:
                                                                    value_216.cells.append(_Cell(value_222))
                                                                    value_224 = len(value_216.cells)
                                                                    value_216.capacity = value_223 if value_224 <= value_223 else max(value_224, max(1, value_223 * 2))
                                                                    if value_216.capacity != value_223:
                                                                        value_216.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_225 = local_t2p_l1615_5019fb7d16_205
                                                                value_226 = value_225 + 1.0
                                                                local_t2p_l1615_5019fb7d16_205 = value_226
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_205()
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_227 = local_t2p_l1595_1da9b876fe_34.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = local_t2p_l1593_28a1848bf9_23.get()
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = local_t2p_l1609_1393d963e2_136
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = local_t2p_l1599_184872641d_49.get()
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = _Cell(value_233)
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = local_t2p_l1606_9baef8b129_119.get()
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = _Cell(value_235)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = unit_232313f05355.fn_t2p_rt_core_ts_substitution_122638____17de6d5121(state, value_228, value_230, value_232, value_234, value_236)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            try:
                                value_238 = local_t2p_l1609_1393d963e2_136
                                value_239 = local_t2p_l1595_1da9b876fe_34.get()
                                if value_239 is None:
                                    raise PortableFault(1, None)
                                value_240 = value_239.get()
                                value_241 = len(value_240.cells)
                                value_242 = int(value_241) & ((1 << 64) - 1)
                                value_243 = float(value_242)
                                value_244 = value_238 + value_243
                                local_t2p_l1607_c66fa577de_120 = value_244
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
                                value_245 = local_t2p_l1608_e83a8139ff_121
                                value_246 = value_245 + 1.0
                                local_t2p_l1608_e83a8139ff_121 = value_246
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
                    value_247 = local_t2p_l1607_c66fa577de_120
                    local_t2p_l1616_53e1bde191_247 = value_247
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_249 = local_t2p_l1616_53e1bde191_247
                            value_250 = local_t2p_l1593_28a1848bf9_23.get()
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250.get()
                            value_252 = len(value_251.cells)
                            value_253 = int(value_252) & ((1 << 64) - 1)
                            value_254 = float(value_253)
                            value_255 = value_249 < value_254
                            value_256 = value_255
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_256:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l1606_9baef8b129_119.get()
                                _stmt_stack[-1].append(value_257)
                                if value_257 is None:
                                    raise PortableFault(1, None)
                                value_258 = value_257.get()
                                _stmt_stack[-1].append(value_258)
                                value_259 = local_t2p_l1593_28a1848bf9_23.get()
                                _stmt_stack[-1].append(value_259)
                                if value_259 is None:
                                    raise PortableFault(1, None)
                                value_260 = value_259.get()
                                _stmt_stack[-1].append(value_260)
                                value_261 = local_t2p_l1616_53e1bde191_247
                                value_262 = value_261
                                if math.isnan(value_262):
                                    value_262 = 0
                                elif math.isinf(value_262):
                                    value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                else:
                                    value_262 = int(value_262)
                                value_263 = int(value_262) & ((1 << 64) - 1)
                                if value_263 < 0 or value_263 >= len(value_260.cells):
                                    raise PortableFault(1, None)
                                value_264 = value_260.cells[value_263].get()
                                value_265 = value_258.capacity
                                try:
                                    value_258.cells.append(_Cell(value_264))
                                    value_266 = len(value_258.cells)
                                    value_258.capacity = value_265 if value_266 <= value_265 else max(value_266, max(1, value_265 * 2))
                                    if value_258.capacity != value_265:
                                        value_258.owner = object()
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
                                value_267 = local_t2p_l1616_53e1bde191_247
                                value_268 = value_267 + 1.0
                                local_t2p_l1616_53e1bde191_247 = value_268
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
                value_269 = local_t2p_l1606_9baef8b129_119.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(0.0)
                _stmt_stack[-1].append(value_271)
                value_272 = local_t2p_l1606_9baef8b129_119.get()
                _stmt_stack[-1].append(value_272)
                if value_272 is None:
                    raise PortableFault(1, None)
                value_273 = value_272.get()
                _stmt_stack[-1].append(value_273)
                value_274 = len(value_273.cells)
                value_275 = int(value_274) & ((1 << 64) - 1)
                value_276 = float(value_275)
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_str_110259____6f5e9691a4(state, value_270, value_271, value_277)
                _stmt_stack[-1].append(value_278)
                _roots.operands[0].append(value_278)
                return value_278
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66 = False
def fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66(state, local_t2p_l1639_87f990c5d2_0, local_t2p_l1640_8725a5edfe_1):
    "Generated function: fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66"
    global _linked_fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringSearch_126253____bdaece4e66 = True
    with state._heap.frame(state, (local_t2p_l1639_87f990c5d2_0, local_t2p_l1640_8725a5edfe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1639_87f990c5d2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_5)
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
                value_7 = local_t2p_l1640_8725a5edfe_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1641_809b853bb8_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1641_809b853bb8_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1641_809b853bb8_10
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("search")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_symbolMethod_96427____e0885a2d7b(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1642_fac0e2f49c_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1642_fac0e2f49c_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1642_fac0e2f49c_16
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 != 0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1642_fac0e2f49c_16
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1641_809b853bb8_10
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l1639_87f990c5d2_0.get()
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_29], 1)
                                local_t2p_l1643_d4ad2a95d2_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l1643_d4ad2a95d2_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_23, value_26, value_34)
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
                value_36 = local_t2p_l1639_87f990c5d2_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_38)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l1644_911c238d9f_41 = value_41
                _roots.scopes[-1].append(local_t2p_l1644_911c238d9f_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = state.global_t2p_rt_core_ts_regExpHooks_111516____7f1c871b39.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                _stmt_stack[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l1641_809b853bb8_10
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        value_49 = _Cell(value_48)
                        value_50 = _Vector([value_49], 1)
                        local_t2p_l1645_351ce8d156_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l1645_351ce8d156_50)
                    value_53 = value_52
                if value_45 is None:
                    raise PortableFault(1, None)
                value_54 = value_45.invoke(value_46, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l1646_078e8ba391_54 = value_54
                _roots.scopes[-1].append(local_t2p_l1646_078e8ba391_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l1646_078e8ba391_54
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("search")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l1646_078e8ba391_54
                value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l1644_911c238d9f_41
                        value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                        value_69 = _Cell(value_68)
                        value_70 = _Vector([value_69], 1)
                        local_t2p_l1647_caa9f391ae_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l1647_caa9f391ae_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_63, value_66, value_74)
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

def fn_t2p_rt_core_ts_caseNotYet_128830____d1927bbe16(state, local_t2p_l1674_9f13339adc_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_caseNotYet_128830____d1927bbe16"
    with state._heap.frame(state, (local_t2p_l1674_9f13339adc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1674_9f13339adc_0.get()
                value_3 = value_2 < 384.0
                if value_3:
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
                value_4 = local_t2p_l1674_9f13339adc_0.get()
                value_5 = value_4 <= 687.0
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
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1674_9f13339adc_0.get()
                value_7 = value_6 == 837.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l1674_9f13339adc_0.get()
                    value_10 = value_9 >= 880.0
                    value_11 = value_10
                    if value_10:
                        value_12 = local_t2p_l1674_9f13339adc_0.get()
                        value_13 = value_12 <= 901.0
                        value_11 = value_13
                    value_14 = value_11
                    if value_11:
                        value_15 = local_t2p_l1674_9f13339adc_0.get()
                        value_16 = value_15 != 885.0
                        value_14 = value_16
                    value_17 = value_14
                    if value_14:
                        value_18 = local_t2p_l1674_9f13339adc_0.get()
                        value_19 = value_18 != 894.0
                        value_17 = value_19
                    value_20 = value_17
                    if value_17:
                        value_21 = local_t2p_l1674_9f13339adc_0.get()
                        value_22 = value_21 != 900.0
                        value_20 = value_22
                    value_23 = value_20
                    if value_20:
                        value_24 = local_t2p_l1674_9f13339adc_0.get()
                        value_25 = value_24 != 901.0
                        value_23 = value_25
                    value_8 = value_23
                if value_8:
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
                value_26 = local_t2p_l1674_9f13339adc_0.get()
                value_27 = value_26 >= 975.0
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l1674_9f13339adc_0.get()
                    value_30 = value_29 <= 1023.0
                    value_28 = value_30
                if value_28:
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
                value_31 = local_t2p_l1674_9f13339adc_0.get()
                value_32 = value_31 >= 1328.0
                value_33 = value_32
                if value_32:
                    value_34 = local_t2p_l1674_9f13339adc_0.get()
                    value_35 = value_34 <= 1423.0
                    value_33 = value_35
                if value_33:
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
                value_36 = local_t2p_l1674_9f13339adc_0.get()
                value_37 = value_36 >= 4256.0
                value_38 = value_37
                if value_37:
                    value_39 = local_t2p_l1674_9f13339adc_0.get()
                    value_40 = value_39 <= 4351.0
                    value_38 = value_40
                if value_38:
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
                value_41 = local_t2p_l1674_9f13339adc_0.get()
                value_42 = value_41 >= 5024.0
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l1674_9f13339adc_0.get()
                    value_45 = value_44 <= 5117.0
                    value_43 = value_45
                if value_43:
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
                value_46 = local_t2p_l1674_9f13339adc_0.get()
                value_47 = value_46 >= 7296.0
                value_48 = value_47
                if value_47:
                    value_49 = local_t2p_l1674_9f13339adc_0.get()
                    value_50 = value_49 <= 7359.0
                    value_48 = value_50
                if value_48:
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
                value_51 = local_t2p_l1674_9f13339adc_0.get()
                value_52 = value_51 >= 7424.0
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l1674_9f13339adc_0.get()
                    value_55 = value_54 <= 8191.0
                    value_53 = value_55
                if value_53:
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
                value_56 = local_t2p_l1674_9f13339adc_0.get()
                value_57 = value_56 >= 8486.0
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l1674_9f13339adc_0.get()
                    value_60 = value_59 <= 8580.0
                    value_58 = value_60
                value_61 = value_58
                if value_58:
                    value_62 = local_t2p_l1674_9f13339adc_0.get()
                    value_63 = value_62 <= 8499.0
                    value_64 = value_63
                    if not value_63:
                        value_65 = local_t2p_l1674_9f13339adc_0.get()
                        value_66 = value_65 == 8526.0
                        value_64 = value_66
                    value_67 = value_64
                    if not value_64:
                        value_68 = local_t2p_l1674_9f13339adc_0.get()
                        value_69 = value_68 >= 8544.0
                        value_67 = value_69
                    value_61 = value_67
                if value_61:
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
                value_70 = local_t2p_l1674_9f13339adc_0.get()
                value_71 = value_70 >= 9398.0
                value_72 = value_71
                if value_71:
                    value_73 = local_t2p_l1674_9f13339adc_0.get()
                    value_74 = value_73 <= 9449.0
                    value_72 = value_74
                if value_72:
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
                value_75 = local_t2p_l1674_9f13339adc_0.get()
                value_76 = value_75 >= 11264.0
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l1674_9f13339adc_0.get()
                    value_79 = value_78 <= 11567.0
                    value_77 = value_79
                if value_77:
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
                value_80 = local_t2p_l1674_9f13339adc_0.get()
                value_81 = value_80 >= 42560.0
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l1674_9f13339adc_0.get()
                    value_84 = value_83 <= 42655.0
                    value_82 = value_84
                if value_82:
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
                value_85 = local_t2p_l1674_9f13339adc_0.get()
                value_86 = value_85 >= 42786.0
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l1674_9f13339adc_0.get()
                    value_89 = value_88 <= 43007.0
                    value_87 = value_89
                if value_87:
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
                value_90 = local_t2p_l1674_9f13339adc_0.get()
                value_91 = value_90 >= 43824.0
                value_92 = value_91
                if value_91:
                    value_93 = local_t2p_l1674_9f13339adc_0.get()
                    value_94 = value_93 <= 43967.0
                    value_92 = value_94
                if value_92:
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
                value_95 = local_t2p_l1674_9f13339adc_0.get()
                value_96 = value_95 >= 64256.0
                value_97 = value_96
                if value_96:
                    value_98 = local_t2p_l1674_9f13339adc_0.get()
                    value_99 = value_98 <= 64279.0
                    value_97 = value_99
                if value_97:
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
                value_100 = local_t2p_l1674_9f13339adc_0.get()
                value_101 = value_100 >= 66560.0
                value_102 = value_101
                if value_101:
                    value_103 = local_t2p_l1674_9f13339adc_0.get()
                    value_104 = value_103 <= 66815.0
                    value_102 = value_104
                if value_102:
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
                value_105 = local_t2p_l1674_9f13339adc_0.get()
                value_106 = value_105 >= 66928.0
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l1674_9f13339adc_0.get()
                    value_109 = value_108 <= 67007.0
                    value_107 = value_109
                if value_107:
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
                value_110 = local_t2p_l1674_9f13339adc_0.get()
                value_111 = value_110 >= 68736.0
                value_112 = value_111
                if value_111:
                    value_113 = local_t2p_l1674_9f13339adc_0.get()
                    value_114 = value_113 <= 68863.0
                    value_112 = value_114
                if value_112:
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
                value_115 = local_t2p_l1674_9f13339adc_0.get()
                value_116 = value_115 >= 71840.0
                value_117 = value_116
                if value_116:
                    value_118 = local_t2p_l1674_9f13339adc_0.get()
                    value_119 = value_118 <= 71903.0
                    value_117 = value_119
                if value_117:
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
                value_120 = local_t2p_l1674_9f13339adc_0.get()
                value_121 = value_120 >= 93760.0
                value_122 = value_121
                if value_121:
                    value_123 = local_t2p_l1674_9f13339adc_0.get()
                    value_124 = value_123 <= 93823.0
                    value_122 = value_124
                if value_122:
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
            try:
                value_125 = local_t2p_l1674_9f13339adc_0.get()
                value_126 = value_125 >= 125184.0
                value_127 = value_126
                if value_126:
                    value_128 = local_t2p_l1674_9f13339adc_0.get()
                    value_129 = value_128 <= 125259.0
                    value_127 = value_129
                return value_127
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

_linked_fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93 = False
def fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93(state, local_t2p_l1882_24408d83c1_0, local_t2p_l1883_7eedaf20ca_1):
    "Generated function: fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93"
    global _linked_fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arraySlice_147854____4b4c6aef93 = True
    with state._heap.frame(state, (local_t2p_l1882_24408d83c1_0, local_t2p_l1883_7eedaf20ca_1,)) as _roots:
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
                        value_5 = local_t2p_l1882_24408d83c1_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l1884_e2935acd67_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1884_e2935acd67_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1885_76ecdb8310_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1885_76ecdb8310_15.get()
                _stmt_stack[-1].append(value_17)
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
                local_t2p_l1886_7ac3c057ab_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1886_7ac3c057ab_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l1886_7ac3c057ab_23 = 0.0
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
                value_27 = local_t2p_l1886_7ac3c057ab_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l1886_7ac3c057ab_23 = 9007199254740991.0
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
                value_29 = local_t2p_l1883_7eedaf20ca_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1886_7ac3c057ab_23
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(0.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_33, value_35, value_36)
                local_t2p_l1887_e8d24eeff2_37 = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1883_7eedaf20ca_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(1.0)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1886_7ac3c057ab_23
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l1886_7ac3c057ab_23
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_relativeIndex_137593____522f99143a(state, value_43, value_45, value_47)
                local_t2p_l1888_4a70e2bfc5_48 = value_48
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l1885_76ecdb8310_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l1888_4a70e2bfc5_48
                value_54 = local_t2p_l1887_e8d24eeff2_37
                value_55 = value_53 > value_54
                if value_55:
                    value_57 = local_t2p_l1888_4a70e2bfc5_48
                    value_58 = local_t2p_l1887_e8d24eeff2_37
                    value_59 = value_57 - value_58
                    value_56 = value_59
                else:
                    value_56 = 0.0
                value_60 = _Cell(value_56)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arraySpeciesCreate_141346_26d3584d76(state, value_52, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l1889_15e4a43fb1_61 = _roots.bind(_Cell(value_61))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l1890_ed09ee3299_62 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_64 = local_t2p_l1887_e8d24eeff2_37
                    local_t2p_l1891_a5f4bf42ff_64 = value_64
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_66 = local_t2p_l1891_a5f4bf42ff_64
                            value_67 = local_t2p_l1888_4a70e2bfc5_48
                            value_68 = value_66 < value_67
                            value_69 = value_68
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_69:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_70 = local_t2p_l1891_a5f4bf42ff_64
                                            local_t2p_l1892_7e834fefd5_70 = value_70
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_72 = local_t2p_l1892_7e834fefd5_70
                                        value_73 = value_72 == 0.0
                                        if value_73:
                                            value_74 = "0"
                                        else:
                                            value_75 = local_t2p_l1892_7e834fefd5_70
                                            value_76 = _roots.keep(_t2p_float_text(value_75, 64, "Decimal"))
                                            value_74 = value_76
                                        value_77 = _roots.keep(value_74)
                                    value_78 = "" + value_77
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    local_t2p_l1893_8b144a1ce0_80 = _roots.bind(_Cell(value_80))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_82 = local_t2p_l1885_76ecdb8310_15.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l1893_8b144a1ce0_80.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsHasPropertyKey_101274___fcda2a3f47(state, value_84, value_87)
                                    if value_88:
                                        def value_89():
                                            nonlocal local_t2p_l1886_7ac3c057ab_23, local_t2p_l1887_e8d24eeff2_37, local_t2p_l1888_4a70e2bfc5_48, local_t2p_l1890_ed09ee3299_62, local_t2p_l1891_a5f4bf42ff_64
                                            with _roots.heap.statement_context:
                                                value_90 = local_t2p_l1889_15e4a43fb1_61.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_93 = local_t2p_l1890_ed09ee3299_62
                                                        local_t2p_l1894_2c10ac8920_93 = value_93
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_95 = local_t2p_l1894_2c10ac8920_93
                                                    value_96 = value_95 == 0.0
                                                    if value_96:
                                                        value_97 = "0"
                                                    else:
                                                        value_98 = local_t2p_l1894_2c10ac8920_93
                                                        value_99 = _roots.keep(_t2p_float_text(value_98, 64, "Decimal"))
                                                        value_97 = value_99
                                                    value_100 = _roots.keep(value_97)
                                                value_101 = "" + value_100
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = local_t2p_l1885_76ecdb8310_15.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = local_t2p_l1893_8b144a1ce0_80.get()
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_107, value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = _Cell(value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDefineKeyValue_98257____d9bf882c19(state, value_92, value_104, value_112)
                                        value_89()
                                    else:
                                        def value_114():
                                            nonlocal local_t2p_l1886_7ac3c057ab_23, local_t2p_l1887_e8d24eeff2_37, local_t2p_l1888_4a70e2bfc5_48, local_t2p_l1890_ed09ee3299_62, local_t2p_l1891_a5f4bf42ff_64
                                            _stmt_stack.append([])
                                            try:
                                                value_115 = local_t2p_l1889_15e4a43fb1_61.get()
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = _Cell(value_116)
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_missingArraySpeciesElemen_7624fe44d1(state, value_117)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_114()
                                try:
                                    value_119 = local_t2p_l1890_ed09ee3299_62
                                    value_120 = value_119 + 1.0
                                    local_t2p_l1890_ed09ee3299_62 = value_120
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
                                value_121 = local_t2p_l1891_a5f4bf42ff_64
                                value_122 = value_121 + 1.0
                                local_t2p_l1891_a5f4bf42ff_64 = value_122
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
                value_123 = local_t2p_l1889_15e4a43fb1_61.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell("length")
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l1890_ed09ee3299_62
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_125, value_126, value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_132 = local_t2p_l1889_15e4a43fb1_61.get()
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[0].append(value_133)
                return value_133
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

_linked_fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e = False
def fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e(state, local_t2p_l2105_801448df85_0, local_t2p_l2106_051697abad_1, local_t2p_l2107_a0cbf44aea_2, local_t2p_l2108_9e66f3446d_3, local_t2p_l2109_5d405c40ec_4) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e"
    global _linked_fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxySetMode_171911____1b8a8d797e = True
    with state._heap.frame(state, (local_t2p_l2105_801448df85_0, local_t2p_l2106_051697abad_1, local_t2p_l2107_a0cbf44aea_2, local_t2p_l2108_9e66f3446d_3, local_t2p_l2109_5d405c40ec_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2105_801448df85_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("set")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_proxyState_169051____531a993d9a(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2110_cc7109ba0f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2110_cc7109ba0f_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l2110_cc7109ba0f_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                local_t2p_l2111_6ade49251f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2111_6ade49251f_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l2110_cc7109ba0f_10
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                local_t2p_l2112_efb6af0976_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2112_efb6af0976_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2112_efb6af0976_20
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("set")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyTrap_169531____68c80fef95(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l2113_72e716c4eb_26 = value_26
                _roots.scopes[-1].append(local_t2p_l2113_72e716c4eb_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2113_72e716c4eb_26
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l2111_6ade49251f_15
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l2106_051697abad_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l2107_a0cbf44aea_2.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l2108_9e66f3446d_3.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l2109_5d405c40ec_4.get()
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setWithReceiverMode_16472_4bff11c0ce(state, value_33, value_36, value_39, value_42, value_44)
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
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l2113_72e716c4eb_26
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2112_efb6af0976_20
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    try:
                        value_52 = local_t2p_l2111_6ade49251f_15
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        value_54 = _Cell(value_53)
                        value_55 = local_t2p_l2106_051697abad_1.get()
                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                        value_57 = _Cell(value_56)
                        value_58 = local_t2p_l2107_a0cbf44aea_2.get()
                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                        value_60 = _Cell(value_59)
                        value_61 = local_t2p_l2108_9e66f3446d_3.get()
                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                        value_63 = _Cell(value_62)
                        value_64 = _Vector([value_54, value_57, value_60, value_63], 4)
                        local_t2p_l2114_3c49b0c4ba_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l2114_3c49b0c4ba_64)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_48, value_51, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_70)
                value_72 = not (value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l2109_5d405c40ec_4.get()
                        if value_73:
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l2106_051697abad_1.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_76)
                                value_78 = "'set' on proxy: trap returned falsish for property '" + value_77
                                value_79 = value_78 + "'"
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_80)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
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
                value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                with _roots.heap.scope_context:
                    try:
                        value_84 = local_t2p_l2111_6ade49251f_15
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l2106_051697abad_1.get()
                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_86, value_89], 2)
                        local_t2p_l2115_20f3613a15_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l2115_20f3613a15_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_40cdd8df70(state, value_83, value_94)
                _stmt_stack[-1].append(value_95)
                local_t2p_l2116_a66c5806b9_95 = value_95
                _roots.scopes[-1].append(local_t2p_l2116_a66c5806b9_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l2116_a66c5806b9_95
                value_98 = _storage._read_tag_37f69ecb266d05(value_97, _roots.operands[-1])
                value_99 = value_98 != 0
                value_100 = value_99
                if value_99:
                    value_101 = local_t2p_l2116_a66c5806b9_95
                    value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                    _stmt_stack[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = _Cell("configurable")
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_103, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_106)
                    value_108 = not (value_107)
                    value_100 = value_108
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l2116_a66c5806b9_95
                        value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("value")
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_111, value_112)
                        value_114 = value_113
                        if value_113:
                            value_115 = local_t2p_l2116_a66c5806b9_95
                            value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("writable")
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_117, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_120)
                            value_122 = not (value_121)
                            value_114 = value_122
                        value_123 = value_114
                        if value_114:
                            value_124 = local_t2p_l2107_a0cbf44aea_2.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = _storage._copy_37f69ecb266d05(value_124, False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l2116_a66c5806b9_95
                            value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell("value")
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_129, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_126, value_132)
                            value_134 = not (value_133)
                            value_123 = value_134
                        if value_123:
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l2106_051697abad_1.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_137)
                                value_139 = "'set' on proxy: trap returned truish for property '" + value_138
                                value_140 = value_139 + "' which exists in the proxy target as a non-configurable and non-writable data property with a different value"
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_141)
                                _stmt_stack[-1].append(value_142)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_143 = local_t2p_l2116_a66c5806b9_95
                        value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("set")
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_145, value_146)
                        value_148 = value_147
                        if value_147:
                            value_149 = local_t2p_l2116_a66c5806b9_95
                            value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell("set")
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_151, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = value_153.tag
                            value_155 = value_154 == 0
                            value_148 = value_155
                        if value_148:
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l2106_051697abad_1.get()
                                _stmt_stack[-1].append(value_156)
                                value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsKeyDisplay_89018____11e1f81578(state, value_158)
                                value_160 = "'set' on proxy: trap returned truish for property '" + value_159
                                value_161 = value_160 + "' which exists in the proxy target as a non-configurable and non-writable accessor property without a setter"
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_162)
                                _stmt_stack[-1].append(value_163)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea = False
def fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186283____2cabddb1ea = True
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
                value_3 = _Cell("charCodeAt")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_stringCharCodeAt_113872___b88ea5d61e), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f = False
def fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_186491____3052140e1f = True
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
                value_3 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringLastIndexOf_115187__167e73d928), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e = False
def fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187273____6065e80a1e = True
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
                value_3 = _Cell("concat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringConcat_120612____288059c09d(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringConcat_120612____288059c09d, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringConcat_120612____288059c09d), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_187689____99852b723d = False
def fn_t2p_rt_core_ts_t2p_top_187689____99852b723d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187689____99852b723d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187689____99852b723d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187689____99852b723d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_187689____99852b723d = True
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
                value_3 = _Cell("normalize")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_stringNormalize_127584____d1d2efbcbf), (state, ))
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

_linked_fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa = False
def fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa(state, local_t2p_l2207_7e6b794f58_0):
    "Generated function: fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa"
    global _linked_fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayIteratorSource_18970_7f368e05aa = True
    with state._heap.frame(state, (local_t2p_l2207_7e6b794f58_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2207_7e6b794f58_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_4)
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
                value_6 = local_t2p_l2207_7e6b794f58_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 == 6
                if value_8:
                    try:
                        value_9 = local_t2p_l2207_7e6b794f58_0.get()
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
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
                value_11 = local_t2p_l2207_7e6b794f58_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 == 5
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l2207_7e6b794f58_0.get()
                                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                                value_18 = _Cell(value_17)
                                value_19 = _Vector([value_18], 1)
                                local_t2p_l2208_2e513eded3_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l2208_2e513eded3_19)
                            value_22 = value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_objectCall_258730____8cf22a614d(state, value_15, value_23)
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
                value_25 = _Cell("t2p: generic array iterator primitive boxing needs its source object protocol")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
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

_linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b = False
def fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b(state, local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1):
    "Generated function: fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b"
    global _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b = True
    with state._heap.frame(state, (local_t2p_l2611_006dd8deff_0, local_t2p_l2612_d68874409b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2612_d68874409b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_requireObjectCoercible_25_b2115fa25c(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2613_c60f8bb757_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2613_c60f8bb757_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2612_d68874409b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l2614_64b6db43fa_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2614_64b6db43fa_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2614_64b6db43fa_13
                value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                value_17 = value_16 != 6
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l2614_64b6db43fa_13
                    value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                    value_21 = value_20 != 1
                    value_18 = value_21
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l2614_64b6db43fa_13
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_prototypeArgumentFault_23_5e2de29fd0(state, value_24)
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
                value_26 = local_t2p_l2613_c60f8bb757_8
                value_27 = _storage._read_tag_37f69ecb266d05(value_26, _roots.operands[-1])
                value_28 = value_27 != 6
                if value_28:
                    try:
                        value_29 = local_t2p_l2613_c60f8bb757_8
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[0].append(value_30)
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
                value_31 = local_t2p_l2613_c60f8bb757_8
                if value_31.tag != 6:
                    raise PortableFault(1, None)
                value_32 = value_31._read(0)
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                _stmt_stack[-1].append(value_34)
                value_36 = _storage._read_tag_798546d244897c(value_34, _stmt_stack[-1])
                value_37 = value_36 == 1
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l2611_006dd8deff_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l2613_c60f8bb757_8
                                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("setPrototypeOf")
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_proxyFallback_170135____c7c4835753(state, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l2614_64b6db43fa_13
                                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _roots.keep(_Vector([value_46, value_49], 2))
                                local_t2p_l2615_2f658c6c21_50 = _roots.bind(_Cell(value_50))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = _roots.keep(local_t2p_l2615_2f658c6c21_50)
                            value_53 = value_52
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = fn_t2p_rt_core_ts_objectSetPrototypeOf_2346_ef5b745e0b(state, value_40, value_54)
                        _stmt_stack[-1].append(value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_56 = local_t2p_l2613_c60f8bb757_8
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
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
                value_58 = local_t2p_l2613_c60f8bb757_8
                if value_58.tag != 6:
                    raise PortableFault(1, None)
                value_59 = value_58._read(0)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l2614_64b6db43fa_13
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_62, value_65)
                if value_66:
                    try:
                        value_67 = local_t2p_l2613_c60f8bb757_8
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
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l2613_c60f8bb757_8
                if value_69.tag != 6:
                    raise PortableFault(1, None)
                value_70 = value_69._read(0)
                _stmt_stack[-1].append(value_70)
                value_71 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _reference_identity(value_70) == _reference_identity(value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("Immutable prototype object 'Object.prototype' cannot have their prototype set")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_73)
                        _stmt_stack[-1].append(value_74)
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
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l2613_c60f8bb757_8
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
                value_81 = value_80 == 33
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = _Cell("Immutable prototype object '#<Window>' cannot have their prototype set")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_82)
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
                value_84 = local_t2p_l2613_c60f8bb757_8
                if value_84.tag != 6:
                    raise PortableFault(1, None)
                value_85 = value_84._read(0)
                _stmt_stack[-1].append(value_85)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[5].get() if value_86._addressed & (1 << 5) else value_86._fields[5])
                _stmt_stack[-1].append(value_87)
                value_89 = _storage._read_tag_798546d244897c(value_87, _stmt_stack[-1])
                value_90 = value_89 == 34
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = _Cell("Immutable prototype object '#<EventTarget>' cannot have their prototype set")
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_91)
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
                value_93 = local_t2p_l2613_c60f8bb757_8
                if value_93.tag != 6:
                    raise PortableFault(1, None)
                value_94 = value_93._read(0)
                _stmt_stack[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                value_96 = (value_95._fields[8].get() if value_95._addressed & (1 << 8) else value_95._fields[8])
                value_97 = not (value_96)
                if value_97:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l2613_c60f8bb757_8
                        if value_98.tag != 6:
                            raise PortableFault(1, None)
                        value_99 = value_98._read(0)
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = (value_100._fields[5].get() if value_100._addressed & (1 << 5) else value_100._fields[5])
                        _stmt_stack[-1].append(value_101)
                        value_103 = _storage._read_tag_798546d244897c(value_101, _stmt_stack[-1])
                        value_104 = value_103 == 30
                        if value_104:
                            value_105 = "[object Module] is not extensible"
                        else:
                            value_105 = "#<Object> is not extensible"
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_106)
                        _stmt_stack[-1].append(value_107)
                        _roots.operands[0].append(value_107)
                        return value_107
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_108 = local_t2p_l2614_64b6db43fa_13
                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                local_t2p_l2616_97124c5666_109 = _roots.bind(_Cell(value_109))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_111 = local_t2p_l2616_97124c5666_109.get()
                        value_112 = _storage._read_tag_37f69ecb266d05(value_111, None)
                        value_113 = value_112 == 6
                        value_114 = value_113
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_114:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_115 = local_t2p_l2616_97124c5666_109.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l2613_c60f8bb757_8
                            value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_117, value_120)
                            if value_121:
                                _stmt_stack.append([])
                                try:
                                    value_122 = _Cell("Cyclic __proto__ value")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_122)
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
                        _stmt_stack.append([])
                        try:
                            value_124 = local_t2p_l2616_97124c5666_109.get()
                            _stmt_stack[-1].append(value_124)
                            if value_124.tag != 6:
                                raise PortableFault(1, None)
                            value_125 = value_124._read(0)
                            _stmt_stack[-1].append(value_125)
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125.get()
                            _stmt_stack[-1].append(value_126)
                            value_127 = (value_126._fields[5].get() if value_126._addressed & (1 << 5) else value_126._fields[5])
                            _stmt_stack[-1].append(value_127)
                            value_129 = _storage._read_tag_798546d244897c(value_127, _stmt_stack[-1])
                            value_130 = value_129 == 1
                            if value_130:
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
                            value_131 = local_t2p_l2616_97124c5666_109.get()
                            _stmt_stack[-1].append(value_131)
                            if value_131.tag != 6:
                                raise PortableFault(1, None)
                            value_132 = value_131._read(0)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectPrototype_15240___12ee63b7d3(state, value_133)
                            _stmt_stack[-1].append(value_134)
                            local_t2p_l2616_97124c5666_109.value = _storage._store_37f69ecb266d05(local_t2p_l2616_97124c5666_109.value, value_134)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_135 = None
                try:
                    value_137 = local_t2p_l2613_c60f8bb757_8
                    if value_137.tag != 6:
                        raise PortableFault(1, None)
                    value_138 = value_137._read(0)
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    value_136 = value_139
                except PortableFault as value_140:
                    value_135 = value_140
                    value_136 = None
                value_141 = local_t2p_l2614_64b6db43fa_13
                value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                if value_135 is not None:
                    raise value_135
                value_136._cell(0).value = _storage._store_37f69ecb266d05(value_136._cell(0).value, value_142)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_143 = local_t2p_l2613_c60f8bb757_8
                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                _roots.operands[0].append(value_144)
                return value_144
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

_linked_fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338 = False
def fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338(state, local_t2p_l2717_54581630c9_0, local_t2p_l2718_f163cd2b53_1):
    "Generated function: fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338"
    global _linked_fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_objectSeal_252004____b8320cb338 = True
    with state._heap.frame(state, (local_t2p_l2717_54581630c9_0, local_t2p_l2718_f163cd2b53_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2718_f163cd2b53_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_setObjectIntegrity_248776_ee1c93cbef(state, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102 = False
def fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, local_t2p_l2780_f94fce7664_0, local_t2p_l2781_9e59dacc4d_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102"
    global _linked_fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102, unit_232313f05355, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102 = True
    with state._heap.frame(state, (local_t2p_l2780_f94fce7664_0, local_t2p_l2781_9e59dacc4d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2780_f94fce7664_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2780_f94fce7664_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2781_9e59dacc4d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_5, value_13)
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

_linked_fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186 = False
def fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, local_t2p_l2828_43e9d7cc39_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186"
    global _linked_fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186 = True
    with state._heap.frame(state, (local_t2p_l2828_43e9d7cc39_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l2828_43e9d7cc39_0.get()
                    value_3 = _storage._read_tag_37f69ecb266d05(value_2, None)
                    local_t2p_l2829_46c3f3d9ea_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l2829_46c3f3d9ea_3
                    value_6 = value_5 == 3
                    if value_6:
                        try:
                            value_7 = local_t2p_l2828_43e9d7cc39_0.get()
                            if value_7.tag != 3:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            return value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_9 = local_t2p_l2829_46c3f3d9ea_3
                            value_10 = value_9 == 2
                            if value_10:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l2828_43e9d7cc39_0.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11.tag != 2:
                                        raise PortableFault(1, None)
                                    value_12 = value_11._read(0)
                                    if value_12:
                                        value_13 = 1.0
                                    else:
                                        value_13 = 0.0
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
                                with _roots.heap.statement_context:
                                    value_14 = local_t2p_l2829_46c3f3d9ea_3
                                    value_15 = value_14 == 1
                                    if value_15:
                                        def value_16():
                                            nonlocal local_t2p_l2829_46c3f3d9ea_3
                                            _stmt_stack.append([])
                                            try:
                                                return (0.0,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_16()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_17():
                                            nonlocal local_t2p_l2829_46c3f3d9ea_3
                                            with _roots.heap.statement_context:
                                                value_18 = local_t2p_l2829_46c3f3d9ea_3
                                                value_19 = value_18 == 0
                                                if value_19:
                                                    with _roots.heap.statement_context:
                                                        if 0.0 == 0.0:
                                                            value_20 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                                        else:
                                                            value_20 = 0.0 / 0.0
                                                        return (value_20,)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_21 = local_t2p_l2829_46c3f3d9ea_3
                                                        value_22 = value_21 == 4
                                                        if value_22:
                                                            with _roots.heap.statement_context:
                                                                value_23 = local_t2p_l2828_43e9d7cc39_0.get()
                                                                _stmt_stack[-1].append(value_23)
                                                                if value_23.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_24 = value_23._read(0)
                                                                value_25 = _Cell(value_24)
                                                                _stmt_stack[-1].append(value_25)
                                                                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsStringToNumber_268413___b99af129dd(state, value_25)
                                                                return (value_26,)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_27 = local_t2p_l2829_46c3f3d9ea_3
                                                                value_28 = value_27 == 5
                                                                if value_28:
                                                                    with _roots.heap.statement_context:
                                                                        value_29 = _Cell("Cannot convert a Symbol value to a number")
                                                                        _stmt_stack[-1].append(value_29)
                                                                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_29)
                                                                        _stmt_stack[-1].append(value_30)
                                                                    with _roots.heap.statement_context:
                                                                        return (0.0,)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_31 = local_t2p_l2829_46c3f3d9ea_3
                                                                        value_32 = value_31 == 6
                                                                        if value_32:
                                                                            with _roots.heap.statement_context:
                                                                                value_33 = local_t2p_l2828_43e9d7cc39_0.get()
                                                                                _stmt_stack[-1].append(value_33)
                                                                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                                                                _stmt_stack[-1].append(value_34)
                                                                                value_35 = _Cell(value_34)
                                                                                _stmt_stack[-1].append(value_35)
                                                                                value_36 = _Cell("number")
                                                                                _stmt_stack[-1].append(value_36)
                                                                                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsToPrimitive_96803____c2a367de56(state, value_35, value_36)
                                                                                _stmt_stack[-1].append(value_37)
                                                                                value_38 = _Cell(value_37)
                                                                                _stmt_stack[-1].append(value_38)
                                                                                value_39 = fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_38)
                                                                                return (value_39,)
                                                                        else:
                                                                            pass
                                        _forwarded = value_17()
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

_linked_fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6 = False
def fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6(state, local_t2p_l2834_9e271826bf_0, local_t2p_l2835_b54cb63013_1):
    "Generated function: fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6"
    global _linked_fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsSubtract_264300____3045842ce6 = True
    with state._heap.frame(state, (local_t2p_l2834_9e271826bf_0, local_t2p_l2835_b54cb63013_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2834_9e271826bf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_5)
                value_7 = local_t2p_l2835_b54cb63013_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_9)
                value_11 = value_6 - value_10
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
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

_linked_fn_t2p_rt_core_ts_jsMultiply_264445____73996eca92 = False
def fn_t2p_rt_core_ts_jsMultiply_264445____73996eca92(state, local_t2p_l2836_8b350e58bf_0, local_t2p_l2837_08f82a80b7_1):
    "Generated function: fn_t2p_rt_core_ts_jsMultiply_264445____73996eca92"
    global _linked_fn_t2p_rt_core_ts_jsMultiply_264445____73996eca92, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsMultiply_264445____73996eca92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsMultiply_264445____73996eca92 = True
    with state._heap.frame(state, (local_t2p_l2836_8b350e58bf_0, local_t2p_l2837_08f82a80b7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2836_8b350e58bf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_5)
                value_7 = local_t2p_l2837_08f82a80b7_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_9)
                value_11 = value_6 * value_10
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_12,))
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

def fn_t2p_rt_core_ts_unitsAre_267626____7fd8f3fdb7(state, local_t2p_l2871_691a6d4acb_0, local_t2p_l2872_70ca752c9f_1, local_t2p_l2873_c16f6eaadb_2, local_t2p_l2874_8fdb0a19c9_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unitsAre_267626____7fd8f3fdb7"
    with state._heap.frame(state, (local_t2p_l2871_691a6d4acb_0, local_t2p_l2872_70ca752c9f_1, local_t2p_l2873_c16f6eaadb_2, local_t2p_l2874_8fdb0a19c9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l2874_8fdb0a19c9_3.get()
                        value_6 = value_5.encode('utf-16-le')
                        def value_7(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_8 = value_7(value_6)
                        local_t2p_l2875_fa6bfcd261_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l2875_fa6bfcd261_8)
                    value_11 = value_10
                local_t2p_l2876_52add3e195_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2876_52add3e195_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2873_c16f6eaadb_2.get()
                value_14 = local_t2p_l2872_70ca752c9f_1.get()
                value_15 = value_13 - value_14
                value_16 = local_t2p_l2876_52add3e195_11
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
                    local_t2p_l2877_b1b7ff14a7_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2877_b1b7ff14a7_21
                            value_24 = local_t2p_l2876_52add3e195_11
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
                                value_31 = local_t2p_l2871_691a6d4acb_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l2872_70ca752c9f_1.get()
                                value_34 = local_t2p_l2877_b1b7ff14a7_21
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
                                value_39 = local_t2p_l2876_52add3e195_11
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l2877_b1b7ff14a7_21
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
                                value_46 = local_t2p_l2877_b1b7ff14a7_21
                                value_47 = value_46 + 1.0
                                local_t2p_l2877_b1b7ff14a7_21 = value_47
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

_linked_fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f = False
def fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f(state, local_t2p_l2915_36d60b393e_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f"
    global _linked_fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_floorNumber_271750____8023a32e7f = True
    with state._heap.frame(state, (local_t2p_l2915_36d60b393e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2915_36d60b393e_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_3)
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

_linked_fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c = False
def fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c"
    global _linked_fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsParseIntFunction_278993_936a98901c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("parseInt")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(2.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_51fda80c043a.fn_t2p_rt_core_ts_parseIntCall_278318____0902336484(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_parseIntCall_278318____0902336484, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_parseIntCall_278318____0902336484), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_10 = state.global_t2p_rt_core_ts_parseIntCache_12608____2dfebeaf42.get()
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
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

_linked_fn_t2p_rt_core_ts_jsIsNaNFunction_279476____1867b72b1b = False
def fn_t2p_rt_core_ts_jsIsNaNFunction_279476____1867b72b1b(state):
    "Generated function: fn_t2p_rt_core_ts_jsIsNaNFunction_279476____1867b72b1b"
    global _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_279476____1867b72b1b, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_279476____1867b72b1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsIsNaNFunction_279476____1867b72b1b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_37f69ecb266d05(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("isNaN")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_978244ecfe9e.fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_isNaNCall_278624____e1897e9dc7), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b.value = _storage._store_37f69ecb266d05(state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_10 = state.global_t2p_rt_core_ts_isNaNCache_12712____c7bae3581b.get()
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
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

_linked_fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f = False
def fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f(state, local_t2p_l3068_29f7341b4e_0, local_t2p_l3069_82e2dd8596_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f"
    global _linked_fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f, unit_73e301235121, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsRegExpCase_288508____8ef971e33f = True
    with state._heap.frame(state, (local_t2p_l3068_29f7341b4e_0, local_t2p_l3069_82e2dd8596_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3069_82e2dd8596_1.get()
                if value_3:
                    value_5 = local_t2p_l3068_29f7341b4e_0.get()
                    value_6 = _Cell(value_5)
                    _stmt_stack[-1].append(value_6)
                    value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_upperOf_130468____6e28e19f23(state, value_6)
                    value_4 = value_7
                else:
                    value_8 = local_t2p_l3068_29f7341b4e_0.get()
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_lowerOf_131965____5adf817f04(state, value_9)
                    value_4 = value_10
                local_t2p_l3070_3c97677913_10 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3070_3c97677913_10
                value_13 = value_12 < 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_14 = local_t2p_l3068_29f7341b4e_0.get()
                                local_t2p_l3071_13aeff033f_14 = value_14
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = local_t2p_l3071_13aeff033f_14
                            value_17 = value_16 == 0.0
                            if value_17:
                                value_18 = "0"
                            else:
                                value_19 = local_t2p_l3071_13aeff033f_14
                                value_20 = _roots.keep(_t2p_float_text(value_19, 64, "Decimal"))
                                value_18 = value_20
                            value_21 = _roots.keep(value_18)
                        value_22 = "t2p: regular expression case mapping of U+" + value_21
                        value_23 = value_22 + " is not translated yet"
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_24)
                        _stmt_stack[-1].append(value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_26 = local_t2p_l3068_29f7341b4e_0.get()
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
                value_27 = local_t2p_l3070_3c97677913_10
                return value_27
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

def fn_t2p_rt_core_ts_emptyRealmHostRun_289263__08d5c6ec20(state, local_t2p_l3072_0e774b8190_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_emptyRealmHostRun_289263__08d5c6ec20"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3072_0e774b8190_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92 = False
def fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92"
    global _linked_fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_293049____342b65ba92 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_22f65eec76.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Number.prototype")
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

_linked_fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e = False
def fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e(state):
    "Generated function: fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e"
    global _linked_fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberGlobalCache_12442___93a3e32d4e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc = False
def fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc(state):
    "Generated function: fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc"
    global _linked_fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringGlobalCache_12497___290da231fc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94 = False
def fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94(state):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_aec3569b94 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed = False
def fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed"
    global _linked_fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_185948_done___ini_2703ec75ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_185948____5c9170cb4f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42 = False
def fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42"
    global _linked_fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_187069_done___ini_b5bc0aea42 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_187069____45cae3894b(state)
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

def fn_t2p_rt_core_ts_realmEntryChecks_288944___85b80fb9a3(state):
    "Generated function: fn_t2p_rt_core_ts_realmEntryChecks_288944___85b80fb9a3"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45806_329a17a279_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45806_329a17a279_1)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_0911b18782 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_asyncFunctionConstructorC_08b298df9d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d6f51443ff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_184074_done___ini_1e9d53af6e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_d0c487b3c9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_186187_done___ini_344353c228(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fc58c98d31 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_186440_done___ini_073df61739(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_eea11a9649 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_187273_done___ini_a4a7123667(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb411315ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_weakMapClassCache_202658__fa1f055bed(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97d8364eed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_293261_done___ini_e8d6f46021(state)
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
